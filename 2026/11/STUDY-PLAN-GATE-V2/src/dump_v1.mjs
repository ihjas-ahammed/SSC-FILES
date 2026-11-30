import {pathToFileURL} from 'url';
const d=process.argv[2];
const imp=async f=>import(pathToFileURL(d+'/'+f+'.js').href);
const s=await imp('subjects'), u=await imp('unit-pages'), p=await imp('pyq-gate');
console.log(JSON.stringify({SUBJECTS:s.SUBJECTS,UNIT_MODULE:s.UNIT_MODULE,HOURS:s.SYLLABUS_HOURS_MAP,UNIT_PAGES:u.UNIT_PAGES,GATE_PYQ:p.GATE_PYQ}));
