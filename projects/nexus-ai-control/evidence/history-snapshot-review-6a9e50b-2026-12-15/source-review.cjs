// Read-only TypeScript AST inspection; no browser,HTTP,write or runtime acceptance.
const fs=require('node:fs'),path=require('node:path'),{createRequire}=require('node:module');
const app=path.resolve(process.argv[2]),requireApp=createRequire(path.join(app,'frontend/package.json')),ts=requireApp('typescript');
function parse(file){const tree=ts.createSourceFile(file,fs.readFileSync(path.join(app,file),'utf8'),ts.ScriptTarget.Latest,true,file.endsWith('.tsx')?ts.ScriptKind.TSX:ts.ScriptKind.TS);if(tree.parseDiagnostics.length)throw Error('Source parse diagnostics');return tree;}
function nodes(root,predicate){const out=[];function walk(n){if(predicate(n))out.push(n);ts.forEachChild(n,walk);}walk(root);return out;}
const call=(n,name)=>ts.isCallExpression(n)&&n.expression.getText()===name;
function fn(tree,name){const found=nodes(tree,n=>ts.isFunctionDeclaration(n)&&n.name?.text===name);if(found.length!==1)throw Error('Expected one '+name);return found[0];}
function assert(value,message){if(!value)throw Error(message);}
const history=parse('frontend/src/ActionHistory.tsx'),main=parse('frontend/src/main.tsx'),apiTree=parse('frontend/src/api.ts');
const request=fn(history,'RequestHistory'),latest=fn(request,'latest'),detail=fn(main,'detail'),api=fn(apiTree,'api');
const compact=n=>n.getText().replace(/\s+/g,'');
const effects=nodes(request,n=>call(n,'useEffect'));const timed=effects.filter(e=>nodes(e.arguments[0],n=>call(n,'setInterval')).length);
assert(timed.length===1,'Expected one history timer effect');const timer=timed[0],guard=timer.arguments[0].body.statements[0];
assert(ts.isIfStatement(guard)&&compact(guard.expression)==='!approvals'&&ts.isReturnStatement(guard.thenStatement),'Approval-only timer guard');
assert(compact(timer.arguments[1])==='[approvals]','Timer dependencies');assert(nodes(timer.arguments[0],n=>call(n,'setInterval'))[0].arguments[1].getText()==='10000','Approval timer interval');
const latestCalls=nodes(latest,n=>ts.isCallExpression(n)).map(compact);assert(latestCalls.includes('setCursor("")')&&latestCalls.includes('setPrevious([])')&&latestCalls.includes('setReload((v)=>v+1)'),'Refresh resets cursor/reloads');assert(!nodes(latest,n=>call(n,'setCriteria')).length,'Refresh retains criteria');
assert(nodes(request,n=>call(n,'api')).length===1&&nodes(request,n=>call(n,'api'))[0].arguments.length===1,'History uses default API method');
assert(api.parameters[1].name.getText()==='method'&&api.parameters[1].initializer.text==='GET','API default GET');
const read=nodes(detail,n=>call(n,'api'));assert(read.length===1&&read[0].arguments.length===1&&compact(read[0].arguments[0])==='"/v1/actions/"+a.id','Fresh action-detail GET at row open');
assert(nodes(detail,n=>call(n,'setModal')).length===1,'Detail saved in modal state');
assert(fs.readFileSync(path.join(app,'frontend/src/ActionHistory.tsx'),'utf8').includes('Refresh to include new or changed'),'Existing refresh hint');
process.stdout.write(JSON.stringify({inspection:'PASSED',typescript_version:ts.version,approval_history_timer_ms:10000,action_history_uses_that_timer:false,latest_resets_cursor_and_previous:true,latest_retains_applied_criteria:true,history_fetch_default_method:'GET',row_open_fresh_detail_method:'GET',detail_saved_to_modal_state:true,existing_refresh_hint:true,scope:'Static AST inspection only;no HTTP/UI execution,polling/focus/latency measurement or qualified accessibility/security acceptance.'})+'\n');
