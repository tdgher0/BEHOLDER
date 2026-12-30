import {test} from 'node:test';
import assert from 'node:assert/strict';
import {shuffle,unseen,recordAnswer,recordSkip,isChallenge,optionsFor} from '../src/game.ts';
const c={schema_version:1,id:'one',status:'approved',question:'Why?',options:[{id:'a',text:'yes'},{id:'b',text:'no'},{id:'c',text:'one'},{id:'d',text:'two'}],correct_option_id:'a',image:{path:'media/'+'e'.repeat(64)+'.webp'},reveal:{story:'story',sources:[]}};
test('shuffle preserves elements without mutating original',()=>{const a=[1,2,3];assert.deepEqual(shuffle(a,()=>0),[2,3,1]);assert.deepEqual(a,[1,2,3])});
test('correct ID survives shuffle',()=>assert.equal(optionsFor(c).find(x=>x.id===c.correct_option_id)?.text,'yes'));
test('counts answer only once',()=>{const p=recordAnswer({seen:[],answered:0,correct:0},c,'a');assert.equal(p.correct,1);assert.deepEqual(recordAnswer(p,c,'b'),p)});
test('filters seen, removed and duplicate IDs',()=>{const m={packs:[{ids:['a','b','c','c','d']}],removed_ids:['b']};assert.deepEqual(unseen(m,new Set(['a']),new Set(['d'])),['c'])});
test('accepts valid records and rejects wrong count',()=>{assert.equal(isChallenge(c),true);assert.equal(isChallenge({...c,options:c.options.slice(1)}),false)});

test('skip remembers image without affecting score or count',()=>{const p=recordSkip({seen:[],answered:3,correct:2},c.id);assert.deepEqual(p,{seen:['one'],answered:3,correct:2});assert.deepEqual(recordSkip(p,c.id),p);assert.deepEqual(recordAnswer(p,c,'a'),p)});
