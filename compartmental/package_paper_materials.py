"""Validate tabular exports and create a portable, dependency-free source archive."""
import csv
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'compartmental'
OUT=BASE/'paper_materials'


def main():
    with (OUT/'data/table02_exact_validation.csv').open(encoding='utf-8-sig',newline='') as handle:
        cases=list(csv.DictReader(handle))
    assert len(cases)==12
    assert all(r['true_branch_recovered']=='True' and r['factor_identity_exact']=='True' for r in cases)
    assert sum(r['complete_candidate_enumeration']=='True' for r in cases)==4
    assert all(r['enumerated_candidates']=='' for r in cases if int(r['n'])>=5)
    with (OUT/'data/fig02_step_response.csv').open(encoding='utf-8-sig',newline='') as handle:
        assert len(list(csv.DictReader(handle)))==401
    with (OUT/'data/fig03_positive_branch_slice.csv').open(encoding='utf-8-sig',newline='') as handle:
        assert len(list(csv.DictReader(handle)))==157**2
    for stem in ['fig01_model_n4','fig02_equal_outputs_hidden_states',
                 'fig03_positive_branch_slice','figS01_validation_coverage']:
        for extension in ['pdf','svg','png']:
            assert (OUT/'figures'/f'{stem}.{extension}').stat().st_size>1000
    for name in ['reconstruction.json','symbolic_four.json','proof_audit.json','screen.json','theorem_coverage.json']:
        assert (OUT/'raw'/name).read_bytes()==(BASE/'results'/name).read_bytes()
    files=sorted(path for path in BASE.rglob('*')
                 if path.is_file() and '__pycache__' not in path.parts
                 and path.suffix not in ['.pyc','.zip'] and path.name!='PACKAGE_MANIFEST.json')
    manifest={str(path.relative_to(ROOT)).replace('\\','/'):
              {'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
              for path in files}
    manifest_path=OUT/'PACKAGE_MANIFEST.json'
    manifest_path.write_text(json.dumps(dict(checked_files=len(files),validation='passed',files=manifest),indent=2),encoding='utf-8')
    archive=ROOT/'compartmental_paper_materials_2026-10-27.zip'
    with ZipFile(archive,'w',ZIP_DEFLATED,compresslevel=9) as target:
        for path in [*files,manifest_path]:
            target.write(path,str(path.relative_to(ROOT)))
    with ZipFile(archive) as target:
        assert target.testzip() is None
    print(json.dumps(dict(archive=str(archive),bytes=archive.stat().st_size,
                          file_count=len(files)+1,validation='passed'),indent=2))


if __name__=='__main__':
    main()
