"""Offline audit of the Zenodo correction payload against reference digests.

Standard library + lxml. A fresh full research-package run is documented
separately and is not replaced by these document checks.
"""
from pathlib import Path,PurePosixPath
from urllib.parse import unquote,urlsplit
import zipfile,json,re,hashlib,unicodedata,argparse,csv
from copy import deepcopy
from lxml import etree as E

ROOT=Path(__file__).resolve().parents[1]
AP=argparse.ArgumentParser(description='Oeffentliche Auslieferungspruefung der deutschen Buchberichtigung.')
AP.add_argument('--book-dir',type=Path,default=ROOT.parent)
ARGS=AP.parse_args();BOOK_DIR=ARGS.book_dir.resolve()
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M='http://schemas.openxmlformats.org/officeDocument/2006/math'
H='http://www.w3.org/1999/xhtml'
MM='http://www.w3.org/1998/Math/MathML'
NS={'w':W,'m':M,'h':H,'mm':MM}
OLD_GUM='[14] JCGM/BIPM. GUM publications: Leitfäden zur Messunsicherheit, darunter JCGM 100:2008, Ergänzung 1:2026, JCGM 101:2008 und GUM-6:2020.'
NEW_GUM='[14] JCGM/BIPM. GUM publications: JCGM 100:2008 mit Änderung 1:2026 (Amd.1), JCGM 101:2008 (Supplement 1) und JCGM GUM-6:2020.'
def txt(x):return ''.join(x.xpath('.//w:t/text() | .//m:t/text()',namespaces=NS))
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFC',s))
def xml(path,part='word/document.xml'):
    with zipfile.ZipFile(path) as z:return E.fromstring(z.read(part))
def main():
    checks=[]
    def check(label,ok,detail):
        assert ok,label
        checks.append({'check':label,'status':'passed','detail':detail})
    with (ROOT/'MANIFEST_SHA256.csv').open(encoding='utf-8-sig',newline='') as handle:
        for row in csv.DictReader(handle):
            path=ROOT/row['path']
            check('Begleitdatei '+row['path'],path.is_file() and path.stat().st_size==int(row['bytes']) and sha(path.read_bytes())==row['sha256'],'Vollstaendige Integritaet des oeffentlichen Begleitpakets.')
    ref=json.loads((ROOT/'nachweise/REFERENZPRUEFSUMMEN.json').read_text())
    for name,expected_sha in ref['payload_sha256'].items():
        check('Uploaddatei '+name,(BOOK_DIR/name).is_file() and sha((BOOK_DIR/name).read_bytes())==expected_sha,'Exakte Bytes des bereitgestellten und geprueften Dateistands.')
    after=BOOK_DIR/ref['payload_names']['docx'];epub=BOOK_DIR/ref['payload_names']['epub']
    c=xml(after);cm=c.xpath('//m:oMath',namespaces=NS)
    check('92 native Word-Formeln',len(cm)==92 and [sha(E.tostring(x,method='c14n')) for x in cm]==ref['word_math_sha256_after_documented_bar_normalization'],'Referenzpruefsummen aus der Buchvorlage; ausschliesslich die dokumentierten Balken in Gleichung3und42 sind als m:bar normalisiert.')
    ct=c.xpath('//w:tbl',namespaces=NS)
    check('52 Tabellen und1027 Zellen',len(ct)==52 and sum(len(t.xpath('./w:tr/w:tc',namespaces=NS)) for t in ct)==1027,'Vollstaendige logische Tabellen einschliesslich Anhang.')
    check('Saemtliche Word-Tabellenzellen referenztreu',[[sha(txt(cell).encode()) for cell in t.xpath('./w:tr/w:tc',namespaces=NS)] for t in ct]==ref['word_table_cell_text_sha256'],'Alle1027 Zelltexte gegen die unveraenderte Buchvorlage.')
    check('Word-Tabellenstruktur referenztreu',[[len(row.findall('./w:tc',NS)) for row in t.findall('./w:tr',NS)] for t in ct]==ref['word_table_row_cell_schema'],'Zeilen- und Spaltenstruktur vollstaendig erhalten.')
    cb=list(c.find('w:body',NS));count=len(ref['word_core_block_text_sha256_after_GUM_correction']);actual=cb[6:6+count]
    check('Vollstaendiger Haupttext und Anhaenge',[sha(txt(x).encode()) for x in actual]==ref['word_core_block_text_sha256_after_GUM_correction'],'Jeder Textblock gegen die Vorlage; einzige neue Quellenpraezisierung ist[14].')
    check('Impressum am Ende',next(i for i,x in enumerate(cb) if txt(x)=='Impressum')>next(i for i,x in enumerate(cb) if txt(x).startswith('Verzeichnisse der Tabellen')),'Reihenfolge der Ebook-Lesefassung.')
    check('Korrekturstand sichtbar','28. November 2026' in txt(c) and 'Buchfassung 1.1' in txt(c),'Buchfassung1.1, Berichtigungsstand28.November2026.')
    with zipfile.ZipFile(after) as zn:
        imgs=[n for n in zn.namelist() if n.startswith('word/media/')]
        check('Elf Abbildungen vollstaendig',set(imgs)==set(ref['word_image_sha256']) and all(sha(zn.read(n))==ref['word_image_sha256'][n] for n in imgs),'Zehn Originaldateien und die dokumentierte Neuzeichnung von Abbildung8.')
        rel=E.fromstring(zn.read('word/_rels/document.xml.rels'));relmap={x.get('Id'):x for x in rel}
        ids=c.xpath('//@r:embed | //@r:id',namespaces={'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'})
        check('Word-Beziehungsziele aufloesbar',all(v in relmap for v in ids),'Beziehungskennungen vorhanden.')
        cp=E.fromstring(zn.read('docProps/core.xml'));r=cp.find('{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}revision')
        check('Numerischer OOXML-Revisionszaehler',r is not None and r.text.isdecimal(),'Gueltiger Revisionszaehler.')
    names=c.xpath('//w:bookmarkStart/@w:name',namespaces=NS);anchors=c.xpath('//w:hyperlink/@w:anchor',namespaces=NS)
    check('Word-Lesezeichen eindeutig und vollständig',len(names)==len(set(names)) and all(v in set(names) for v in anchors),
          f'{len(names)} Lesezeichennamen;{len(anchors)} interne Verweise auflösbar.')
    # Bibliography and scientific in-text citations. Formula intervals are not
    # interpreted as citations: only ordinary Word text and actual bracket forms.
    paras=c.xpath('//w:body/w:p',namespaces=NS);bib=[txt(p) for p in paras if re.match(r'^\[\d+\]',txt(p))]
    bibnos=[int(re.match(r'^\[(\d+)\]',x).group(1)) for x in bib]
    check('85 vollständige Literaturkennungen',bibnos==list(range(1,86)),'Jede Referenznummer1bis85 erscheint genau einmal im Literaturverzeichnis.')
    cited=[]
    for p in c.xpath('//w:body//w:p',namespaces=NS):
        s=txt(p)
        if re.match(r'^\[\d+\]',s):continue
        for m in re.finditer(r'\[([0-9, –-]+)\]',s):
            for token in m.group(1).split(','):
                n=re.split(r'[–-]',token.strip());cited.extend(range(int(n[0]),int(n[-1])+1))
    check('Alle Literaturverweise zugeordnet',set(cited)==set(bibnos),'Keine verwaiste Zitationsnummer; alle85 Literaturpositionen im Text belegt.')
    check('GUM-Korrektur genau einmal',sum(x==NEW_GUM for x in bib)==1 and OLD_GUM not in txt(c),
          'Amendment1:2026 wird von Supplement1:JCGM101:2008 unterschieden.')
    check('Alle85 Bibliografietexte referenztreu',[sha(x.encode()) for x in bib]==ref['bibliography_text_sha256'],'Vollstaendige Bibliografie gegen die Vorlage; nur Quellenpraezisierung[14].')
    # The full private conversion diff is deliberately not redistributed.
    check('Bekannte Bedeutungsfehler entfernt',all(x not in txt(c) for x in ['Analytischer Gehalt an Festigkeit','Harfe Fehlergrenzen','Shayantani']),
          'Die dokumentierten Fehlformulierungen sind im wiederhergestellten Text nicht enthalten.')

    # Native EPUB3 structure and every local reference.
    math_new=[];math_old=[];table_cells=[];epub_tables=[];books={};link_checks=0;image_checks=0
    allowed={'maligngroup','mrow','semantics','malignmark','ms','math','mspace','menclose','msqrt','mfenced','mstyle','mfrac','msub','mi','msubsup','mlabeledtr','msup','mmultiscripts','mtable','mn','mtd','mo','mtext','mover','mtr','mpadded','munder','mphantom','munderover','mroot','annotation'}
    with zipfile.ZipFile(epub) as z:
        members=z.namelist();member_set=set(members)
        check('EPUB-ZIP ohne doppelte Einträge',len(members)==len(member_set),'Alle ZIP-Pfade eindeutig.')
        first=z.infolist()[0]
        check('EPUB-mimetype korrekt',first.filename=='mimetype' and first.compress_type==zipfile.ZIP_STORED and z.read('mimetype')==b'application/epub+zip','Erster Eintrag unkomprimiert und mit exakt passendem Inhalt.')
        container=E.fromstring(z.read('META-INF/container.xml'))
        opf_name=container.find('.//{urn:oasis:names:tc:opendocument:xmlns:container}rootfile').get('full-path');opf=E.fromstring(z.read(opf_name))
        ons={'o':'http://www.idpf.org/2007/opf','dc':'http://purl.org/dc/elements/1.1/'}
        items=opf.findall('.//o:manifest/o:item',ons);imap={x.get('id'):x for x in items};hrefmap={}
        def resolve(base,url):
            parts=urlsplit(url)
            if parts.scheme:return None,parts.fragment
            path=unquote(parts.path)
            if path:target=PurePosixPath(base).parent/PurePosixPath(path)
            else:target=PurePosixPath(base)
            stack=[]
            for part in target.parts:
                if part=='..':
                    assert stack,'Escaping EPUB root';stack.pop()
                elif part not in ['.','']:stack.append(part)
            return '/'.join(stack),unquote(parts.fragment)
        for x in items:
            target,_=resolve(opf_name,x.get('href'));hrefmap[target]=x
        check('EPUB-Manifest vollständig',len(items)==len(imap) and all(n in member_set for n in hrefmap),'Alle Manifestziele vorhanden und IDs eindeutig.')
        check('EPUB-Lesereihenfolge gültig',all(x.get('idref') in imap for x in opf.findall('.//o:spine/o:itemref',ons)),'Jeder Spine-Eintrag verweist auf ein Manifestobjekt.')
        check('EPUB-Datierung aktualisiert',opf.find('.//o:meta[@property="dcterms:modified"]',ons).text=='2026-11-28T00:00:00Z','Technischer Berichtigungsstand28.November2026.')
        title=opf.find('.//dc:title',ons).text
        check('EPUB-Titel stimmt mit wiederhergestelltem Word-Titel',title=='Aussagekraft und Grenzen kinetischer Modelle der enzymatischen Stärkehydrolyse in Getreidesystemen','Rückkehr zur dokumentierten Titelfassung von Buch und EPUB; Live-Shop-Titel bleibt separat unbestätigt.')
        for name in members:
            if name.endswith(('.xhtml','.opf','.xml')):books[name]=E.fromstring(z.read(name))
        for name,x in books.items():
            if not name.endswith('.xhtml'):continue
            ids=x.xpath('//@id');check('EPUB-IDs eindeutig in '+name,len(ids)==len(set(ids)),'Eindeutigkeit innerhalb jeder XHTML-Datei.')
            math=x.findall('.//mm:math',NS);math_new.extend(math)
            if math:check('MathML-Manifestkennzeichnung '+name,'mathml' in hrefmap[name].get('properties','').split(),'Das Kapitel mit nativer Mathematik ist entsprechend deklariert.')
            if name!='EPUB/nav.xhtml':
                for table in x.findall('.//h:table',NS):
                    epub_tables.append(table)
                    table_cells.extend(''.join(c.itertext()) for c in table.xpath('.//h:th | .//h:td',namespaces=NS))
            for img in x.findall('.//h:img',NS):
                check('Bildbeschreibung '+name,bool((img.get('alt') or '').strip()),'Nichtleerer Alternativtext.');image_checks+=1
            for e in x.iter():
                for attr in ['href','src']:
                    if e.get(attr) is None:continue
                    target,fragment=resolve(name,e.get(attr))
                    if target is None:continue
                    check('Lokales EPUB-Ziel',target in member_set,'Vorhandenes lokales Verweisziel.');link_checks+=1
                    if fragment:
                        check('Lokaler EPUB-Anker',target in books and fragment in books[target].xpath('//@id'),'Vorhandenes internes Fragmentziel.');link_checks+=1
        check('EPUB-Mathematik unverändert',len(math_new)==92 and [sha(E.tostring(x,method='c14n')) for x in math_new]==ref['epub_math_sha256'],
              'Alle92 MathML-Bäume stimmen mit dem bereits korrekten vorliegenden EPUB überein.')
        check('Nur dokumentiert unterstützte MathML-Tags',all(E.QName(e).localname in allowed for m in math_new for e in m.iter()),
              'Tagliste gegen die primäre KDP-Dokumentation zum verbesserten Schriftsatz geprüft; keine Garantie für jede Gerätekonfiguration.')
        reftex=json.loads((ROOT/'nachweise/Referenzformeln_TeX.json').read_text())
        tex=[''.join(a.itertext()) for m in math_new for a in m.findall('.//mm:annotation',NS)]
        check('EPUB-Formelquelle gegen Word unabhängig extrahiert',len(tex)==len(reftex)==92 and all(norm(a)==norm(b) for a,b in zip(tex,reftex)),
              'Die92 ursprünglichen TeX-Annotationen stimmen mit der separaten Pandoc-Auslesung der unveränderten Buchformeln überein.')
        # Wide logical tables are deliberately split into two-column EPUB panels.
        # Their explicit source table, row and column indices allow exact
        # reconstruction without confusing100 display tables with52 datasets.
        expected_cells={}
        headers={}
        for ti,table in enumerate(ct,1):
            for ri,row in enumerate(table.findall('./w:tr',NS)):
                for ci,cell in enumerate(row.findall('./w:tc',NS)):
                    expected_cells[ti,ri,ci]=txt(cell)
                    if ri==0:headers[ti,ci]=txt(cell)
        recovered={}
        def put(key,value):
            if key in recovered:assert norm(recovered[key])==norm(value),('Panel duplicate mismatch',key)
            recovered[key]=value
        for table in epub_tables:
            ti=int(table.get('data-table-index'))
            if 'panel' in table.get('class','').split():
                bodyrows=table.findall('./h:tbody/h:tr',NS);assert bodyrows
                keycols=sorted({int(e.get('data-column')) for e in bodyrows[0].xpath('./h:th//*[@data-column]',namespaces=NS)})
                hdr=table.findall('./h:thead/h:tr/h:th',NS);assert len(hdr)==2
                assert norm(''.join(hdr[0].itertext()))==norm(' / '.join(headers[ti,k] for k in keycols))
                for col in keycols:put((ti,0,col),headers[ti,col])
                datacols=set()
                for row in bodyrows:
                    ri=int(row.get('data-row'))+1
                    for cell in row.xpath('./h:td[@data-column] | ./h:th//*[@data-column]',namespaces=NS):
                        ci=int(cell.get('data-column'));put((ti,ri,ci),''.join(cell.itertext()))
                        if E.QName(cell).localname=='td':datacols.add(ci)
                assert len(datacols)==1
                ci=next(iter(datacols));put((ti,0,ci),''.join(hdr[1].itertext()))
            else:
                for ri,row in enumerate(table.xpath('./h:thead/h:tr | ./h:tbody/h:tr | ./h:tr',namespaces=NS)):
                    for ci,cell in enumerate(row.xpath('./h:th | ./h:td',namespaces=NS)):put((ti,ri,ci),''.join(cell.itertext()))
        check('EPUB-Tabellen vollständig und textgleich',set(recovered)==set(expected_cells) and all(norm(recovered[k])==norm(v) for k,v in expected_cells.items()),
              'Alle1027 Quellzellen rekonstruiert:52 logische Tabellen in100 lesefreundlichen EPUB-Teiltabellen; Umbruchleerraum ignoriert.')
        check('Berichtigte Grafik in beiden Formaten gleich',z.read('EPUB/images/image13.png')==(ROOT/'abbildungen/Abbildung_8_Quantile.png').read_bytes(),'EPUB und Word verwenden dieselbe vollständig beschriftete eigene Grafik.')
        chart=json.loads((ROOT/'nachweise/Abbildung_8_Werte.json').read_text())
        t23=ct[22]; qrows=t23.findall('./w:tr',NS)[1:]
        check('Alle sechs Grafikwerte gegen unveränderte Tabelle23',len(qrows)==2 and all([float(txt(c).replace(",",".")) for c in row.findall('./w:tc',NS)[1:]]==[d['q025'],d['median'],d['q975']] for row,d in zip(qrows,chart['rows'])),'Vollständiger Abgleich der gezeichneten gerundeten Quantile; keine neuen Mess- oder Simulationswerte.')
        alltext=' '.join(''.join(x.itertext()) for name,x in books.items() if name.endswith('.xhtml') and name!='EPUB/nav.xhtml')
        check('EPUB-Quellenkorrektur und Datierung',' '.join(NEW_GUM.split()) in ' '.join(alltext.split()) and '28. November 2026' in alltext,
              'Beide Ebook-Formate enthalten denselben verifizierten Quellenhinweis und denselben Berichtigungsstand.')
    result={'status':'passed','check_count':len(checks),'checks':checks,'math_expressions':92,'tables':52,'table_cells':1027,
            'bibliography_entries':85,'epub_physical_tables':len(epub_tables),'epub_local_references_checked':link_checks,'epub_images_with_alt_checked':image_checks,
            'publication_file_at_Amazon_verified':False,'existing_Zenodo_record_retrieved':False,'external_publication_performed':False,'source_scope':'Complete file comparison and reference-number integrity; not a fresh full-text review of every cited publication.'}
    (ROOT/'qa/AUSLIEFERUNGSPRUEFUNG_ZENODO.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='checks'},ensure_ascii=False,indent=2))
    return result
if __name__=='__main__':main()
