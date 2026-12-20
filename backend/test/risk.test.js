import test from 'node:test';import assert from 'node:assert/strict';
test('project package scripts are defined',async()=>{const p=await import('../package.json',{with:{type:'json'}});assert.equal(p.default.scripts.start,'node src/server.js');});
