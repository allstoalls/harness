# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_top_17699____b001dd9610 = False
def fn_resource_0_mjs_t2p_top_17699____b001dd9610(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_17699____b001dd9610"
    global _linked_fn_resource_0_mjs_t2p_top_17699____b001dd9610, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_90b9f8d6eb1a, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_top_17699____b001dd9610:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_99 as unit_90b9f8d6eb1a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_top_17699____b001dd9610 = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "__ModuleLoader__", True)
        local_t2p_l6_67104717c4_2 = value_2
        value_4 = local_t2p_l6_67104717c4_2
        value_5 = "load"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l7_cf2c831fd4_7 = value_7
        value_9 = local_t2p_l6_67104717c4_2
        value_10 = local_t2p_l7_cf2c831fd4_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l8_73d7c64049_11 = value_11
        value_13 = local_t2p_l8_73d7c64049_11
        value_14 = local_t2p_l6_67104717c4_2
        value_15 = local_t2p_l7_cf2c831fd4_7
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l9_48b1474cb7_16 = value_16
        value_18 = local_t2p_l9_48b1474cb7_16
        value_19 = "@deepseek-ai/dsh-api-gateway"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "id", value_20, True)
        value_22 = local_t2p_l9_48b1474cb7_16
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_90b9f8d6eb1a.fn_resource_0_mjs_t2p_call_17771____ec8b23f523(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                value_28 = _Cell(value_27)
                return value_25(value_28)
            return _Function(unit_90b9f8d6eb1a.fn_resource_0_mjs_t2p_call_17771____ec8b23f523, invoke, clone, state._function_code(unit_90b9f8d6eb1a.fn_resource_0_mjs_t2p_call_17771____ec8b23f523), (state, capture0,))
        value_29 = value_25(value_24)
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "factory", 1.0, "require=>{var module={exports:{}};var exports=module.exports;Object.defineProperty(exports,Symbol.toStringTag,{value:`Module`});let _deepseek_ai_cordis=require(\"@deepseek-ai/cordis\");var HarnessError=class extends Error{code;constructor(message,code,options){super(message,options);this.code=code;this.name=new.target.name}};const SIMPLE_ESCAPES={'\"':`\"`,\"\\\\\":`\\\\`,\"/\":`/`,b:`\\b`,f:`\\f`,n:`\n`,r:`\\r`,t:`\t`};const CONTENT_ESCAPE=/[\\\\\\u0000-\\u001f]/u;function isWhitespace(c){return c===` `||c===`\n`||c===`\\r`||c===`\t`}function isHex(c){return c>=`0`&&c<=`9`||c>=`a`&&c<=`f`||c>=`A`&&c<=`F`}var PartialArguments=class PartialArguments{static EMPTY=PartialArguments.fromObject({});static fromText(text){const view=new PartialArguments;view.append(text);view.sealed=true;return view}static fromObject(value){const view=new PartialArguments;view.object=typeof value===`object`&&value!==null&&!Array.isArray(value)?value:{};view.sealed=true;return view}chunks=[];object;sealed=false;#ends=[];#size=0;#consumed=0;#mode=`root`;#escape=false;#keyStart=0;#keyEscaped=false;#key=``;#current=null;#nestedEnds=[];#nestedInString=false;#invalidAt;#invalidValue=false;#entries=new Map;#order=[];#reads=new Map;get isSealed(){return this.sealed}get invalid(){this.scan();return this.#mode===`invalid`||this.#invalidValue}append(fragment){if(this.sealed)throw new Error(`PartialArguments: cannot append to a sealed view`);if(fragment.length===0)return;this.chunks.push(fragment);this.#size+=fragment.length;this.#ends.push(this.#size)}settle(text){if(this.object!==void 0||text.length!==this.#size)return PartialArguments.fromText(text);let offset=0;for(const chunk of this.chunks){if(!text.startsWith(chunk,offset))return PartialArguments.fromText(text);offset+=chunk.length}this.chunks=text.length===0?[]:[text];this.#ends=text.length===0?[]:[text.length];this.sealed=true;return this}refresh(){if(this.#reads.size===0)return false;this.scan();let changed=false;let completions=false;for(const read of this.#reads.values()){if(read.completion){completions=true;continue}changed=this.refreshRead(read)||changed}if(completions){for(const read of this.#reads.values())if(read.completion)changed=this.refreshRead(read)||changed}if(this.sealed)this.#reads.clear();return changed}refreshRead(read){const now=read.answer();if(Object.is(now,read.last))return false;read.last=now;return true}closed(){return this.remember(`closed`,``,()=>this.closedNow())}keys(){return this.remember(`keys`,``,()=>this.keysNow(),keys=>keys.length)}has(key){return this.remember(`has`,key,()=>this.hasNow(key))}complete(key){return this.remember(`complete`,key,()=>this.completeNow(key))}stringLength(key,options){const step=Math.max(1,Math.floor(options?.step??1));const offset=options?.offset??0;return this.remember(`length:${step}:${offset}`,key,()=>this.lengthNow(key),length=>length===void 0?void 0:Math.ceil((length+offset)/step))}stringExceeds(key,maxLength){const limit=Math.max(0,Math.floor(maxLength));return this.remember(`exceeds:${limit}`,key,()=>(this.lengthNow(key,limit+1)??0)>limit)}text(key){return this.remember(`text`,key,()=>this.textNow(key))}textPrefix(key,maxLength){const limit=Math.max(1,Math.floor(maxLength));return this.remember(`prefix:${limit}`,key,()=>this.textPrefixNow(key,limit))}value(key){return this.remember(`value`,key,()=>this.valueNow(key))}remember(kind,key,read,comparison){this.scan();const result=read();if(!this.sealed){const id=`${kind}/${key}`;if(!this.#reads.has(id))this.#reads.set(id,{completion:kind===`complete`,answer:comparison===void 0?read:()=>comparison(read()),last:comparison===void 0?result:comparison(result)})}return result}closedNow(){return this.sealed||this.#mode===`closed`||this.#mode===`invalid`}keysNow(){return this.object===void 0?this.#order:Object.keys(this.object)}hasNow(key){return this.object===void 0?this.#entries.has(key):Object.hasOwn(this.object,key)}completeNow(key){if(this.object!==void 0)return Object.hasOwn(this.object,key);const entry=this.#entries.get(key);return entry!==void 0&&entry.end>=0&&(entry.kind===`string`?entry.invalidAt===void 0:!entry.invalid)}lengthNow(key,limit=Number.POSITIVE_INFINITY){if(this.object!==void 0){const field=Object.hasOwn(this.object,key)?this.object[key]:void 0;return typeof field===`string`?field.length:void 0}const entry=this.#entries.get(key);if(entry?.kind!==`string`)return void 0;if(entry.text!==void 0&&entry.text.at===entry.end)return entry.text.length;const read=entry.length??={at:entry.start,length:0,text:``};this.readString(entry,read,limit,false);return read.length}textNow(key){if(this.object!==void 0){const field=Object.hasOwn(this.object,key)?this.object[key]:void 0;return typeof field===`string`?field:void 0}const entry=this.#entries.get(key);if(entry?.kind!==`string`)return void 0;if(entry.text===void 0&&entry.end>=0&&entry.needsDecoding&&entry.invalidAt===void 0){let text;try{text=JSON.parse(`\"${this.slice(entry.start,entry.end)}\"`)}catch(_error){}if(text!==void 0)entry.text={at:entry.end,length:text.length,text}}const read=entry.text??={at:entry.start,length:0,text:``};this.readString(entry,read,Number.POSITIVE_INFINITY,true);return read.text}textPrefixNow(key,maxLength){if(this.object!==void 0){const field=Object.hasOwn(this.object,key)?this.object[key]:void 0;return typeof field===`string`?field.slice(0,maxLength):void 0}const entry=this.#entries.get(key);if(entry?.kind!==`string`)return void 0;const prefixes=entry.prefixes??=new Map;let read=prefixes.get(maxLength);if(read===void 0){read={at:entry.start,length:0,text:``};prefixes.set(maxLength,read)}this.readString(entry,read,maxLength,true);return read.text}valueNow(key){if(this.object!==void 0){if(!Object.hasOwn(this.object,key))return void 0;const field=this.object[key];return typeof field===`string`?void 0:field}const entry=this.#entries.get(key);if(entry?.kind!==`value`||entry.end<0||entry.invalid)return void 0;if(entry.parsed===void 0)try{entry.parsed=JSON.parse(this.slice(entry.start,entry.end))}catch(_error){entry.invalid=true;this.#invalidValue=true}return entry.parsed}chunkAt(at){let low=0;let high=this.#ends.length;while(low<high){const mid=low+high>>>1;if(this.#ends[mid]<=at)low=mid+1;else high=mid}return low}slice(start,end){if(start>=end)return``;const first=this.chunkAt(start);const last=this.chunkAt(end-1);const base=first===0?0:this.#ends[first-1];if(first===last)return this.chunks[first].slice(start-base,end-base);const parts=[this.chunks[first].slice(start-base)];for(let i=first+1;i<last;i++)parts.push(this.chunks[i]);parts.push(this.chunks[last].slice(0,end-this.#ends[last-1]));return parts.join(``)}readString(entry,read,limit,materialize){const end=Math.min(entry.end<0?this.#consumed:entry.end,entry.invalidAt??Number.POSITIVE_INFINITY,this.#invalidAt??Number.POSITIVE_INFINITY);if(!entry.needsDecoding){const length=Math.min(end-read.at,limit-read.length);if(length<=0)return;if(materialize)read.text+=this.slice(read.at,read.at+length);read.at+=length;read.length+=length;return}let chunkIndex=this.chunkAt(read.at);while(read.at<end&&read.length<limit){const base=chunkIndex===0?0:this.#ends[chunkIndex-1];const chunk=this.chunks[chunkIndex];const remaining=chunk.slice(read.at-base,Math.min(chunk.length,end-base));const boundary=remaining.search(CONTENT_ESCAPE);const length=Math.min(boundary<0?remaining.length:boundary,limit-read.length);if(length>0){if(materialize)read.text+=remaining.slice(0,length);read.at+=length;read.length+=length;if(read.at===base+chunk.length)chunkIndex++;continue}const type=remaining.length>1?remaining[1]:read.at+1<end?this.chunks[chunkIndex+1][0]:void 0;let decoded;let width=2;if(remaining[0]===`\\\\`&&type===void 0&&entry.end<0)return;if(remaining[0]===`\\\\`&&type===`u`){const hex=this.slice(read.at+2,Math.min(end,read.at+6));let valid=true;for(let i=0;i<hex.length;i++)if(!isHex(hex[i]))valid=false;if(valid){if(hex.length<4&&entry.end<0)return;if(hex.length===4)decoded=String.fromCharCode(Number.parseInt(hex,16))}width=6}else if(remaining[0]===`\\\\`&&type!==void 0)decoded=SIMPLE_ESCAPES[type];if(decoded===void 0){entry.invalidAt=read.at;this.#invalidValue=true;return}if(materialize)read.text+=decoded;read.length++;read.at+=width;while(chunkIndex<this.chunks.length&&read.at>=this.#ends[chunkIndex])chunkIndex++}}scan(){if(this.object!==void 0||this.#consumed===this.#size)return;for(let i=this.chunkAt(this.#consumed);i<this.chunks.length&&this.#invalidAt===void 0;i++){const pending=this.chunks[i];const base=i===0?0:this.#ends[i-1];for(let index=this.#consumed-base;index<pending.length&&this.#mode!==`invalid`;index++){if(this.#mode===`string`||this.#mode===`nested`&&this.#nestedInString){const end=this.stringBoundary(pending,index);this.#consumed+=end-index;index=end;if(index===pending.length)break}this.step(pending[index],this.#consumed);this.#consumed++}}}stringBoundary(fragment,start){let at=start;while(true){const quote=fragment.indexOf(`\"`,at);const end=quote<0?fragment.length:quote;if(this.#mode===`string`){const entry=this.#current;if(!entry.needsDecoding&&CONTENT_ESCAPE.test(fragment.slice(at,end)))entry.needsDecoding=true}let slashStart=end;while(slashStart>at&&fragment[slashStart-1]===`\\\\`)slashStart--;const escaped=(end-slashStart)%2===1!==(slashStart===at&&this.#escape);this.#escape=quote<0&&escaped;if(quote<0||!escaped)return end;at=quote+1}}step(c,at){switch(this.#mode){case`root`:if(isWhitespace(c))return;if(c===`{`){this.#mode=`key-or-end`;return}this.fail();return;case`key-or-end`:if(isWhitespace(c))return;if(c===`}`){this.#mode=`closed`;return}if(c===`\"`){this.beginKey(at);return}this.fail();return;case`key-only`:if(isWhitespace(c))return;if(c===`\"`){this.beginKey(at);return}this.fail();return;case`key`:this.stepKey(c,at);return;case`colon`:if(isWhitespace(c))return;if(c===`:`){this.#mode=`value`;return}this.fail();return;case`value`:this.beginValue(c,at);return;case`string`:{const entry=this.#current;entry.end=at;this.#current=null;this.#mode=`comma-or-end`;return}case`scalar`:this.stepScalar(c,at);return;case`nested`:this.stepNested(c,at);return;case`comma-or-end`:if(isWhitespace(c))return;if(c===`,`){this.#mode=`key-only`;return}if(c===`}`){this.#mode=`closed`;return}this.fail();return;case`closed`:if(isWhitespace(c))return;this.fail();return;case`invalid`:return;default:assertNever(this.#mode)}}fail(){this.#invalidAt=this.#consumed;this.#mode=`invalid`;this.#current=null}beginKey(at){this.#mode=`key`;this.#keyStart=at+1;this.#keyEscaped=false;this.#escape=false}stepKey(c,at){if(c<` `){this.fail();return}if(this.#escape){this.#escape=false;return}if(c===`\\\\`){this.#escape=true;this.#keyEscaped=true;return}if(c!==`\"`)return;const raw=this.slice(this.#keyStart,at);if(this.#keyEscaped)try{this.#key=JSON.parse(`\"${raw}\"`)}catch(_error){this.fail();return}else this.#key=raw;this.#mode=`colon`}open(entry){if(!this.#entries.has(this.#key))this.#order.push(this.#key);this.#entries.set(this.#key,entry);this.#current=entry}beginValue(c,at){if(isWhitespace(c))return;if(c===`\"`){this.open({kind:`string`,start:at+1,end:-1,needsDecoding:false,invalidAt:void 0,length:void 0,text:void 0,prefixes:void 0});this.#escape=false;this.#mode=`string`;return}if(c===`}`||c===`,`||c===`:`||c===`]`){this.fail();return}this.open({kind:`value`,start:at,end:-1,parsed:void 0,invalid:false});if(c===`{`||c===`[`){this.#mode=`nested`;this.#nestedEnds=[c===`{`?`}`:`]`];this.#nestedInString=false;this.#escape=false;return}this.#mode=`scalar`}stepScalar(c,at){if(c!==`,`&&c!==`}`&&!isWhitespace(c))return;this.closeValue(at);this.#mode=c===`,`?`key-only`:c===`}`?`closed`:`comma-or-end`}stepNested(c,at){if(this.#nestedInString){this.#nestedInString=false;return}if(c===`\"`){this.#nestedInString=true;return}if(c===`{`||c===`[`){this.#nestedEnds.push(c===`{`?`}`:`]`);return}if(c===`}`||c===`]`){if(this.#nestedEnds.pop()!==c){this.fail();return}if(this.#nestedEnds.length===0){this.closeValue(at+1);this.#mode=`comma-or-end`}}}closeValue(end){const entry=this.#current;entry.end=end;this.#current=null}};function assertNever(value,context){const rendered=JSON.stringify(value)??String(value);throw new Error(`unreachable variant${context?` in ${context}`:``}: ${rendered}`)}function hasIntrinsicConstructor(prototype,name){const constructor=Object.getOwnPropertyDescriptor(prototype,`constructor`)?.value;if(typeof constructor!==`function`)return false;try{return constructor.name===name&&constructor.prototype===prototype&&Function.prototype.toString.call(constructor)===Function.prototype.toString.call(name===`Array`?Array:Object)}catch{return false}}function isIntrinsicObjectPrototype(value){return value===Object.prototype||Object.getPrototypeOf(value)===null&&hasIntrinsicConstructor(value,`Object`)}function hasPlainArrayPrototype(value){const prototype=Object.getPrototypeOf(value);if(prototype===Array.prototype)return true;if(!Array.isArray(prototype)||!hasIntrinsicConstructor(prototype,`Array`))return false;const objectPrototype=Object.getPrototypeOf(prototype);return typeof objectPrototype===`object`&&objectPrototype!==null&&isIntrinsicObjectPrototype(objectPrototype)}function hasPlainObjectPrototype(value){const prototype=Object.getPrototypeOf(value);return prototype===null||typeof prototype===`object`&&isIntrinsicObjectPrototype(prototype)}function hasPlainPrototype(value){if(typeof value!==`object`||value===null)return false;return Array.isArray(value)?hasPlainArrayPrototype(value):hasPlainObjectPrototype(value)}var RemoteError=class extends HarnessError{code;details;isDSHRemoteError=true;constructor(code,message,details,options){super(message,code,options);this.code=code;this.details=details;this.name=`RemoteError`}};function remoteErrorOf(value){if(typeof value===`object`&&value!==null&&value.isDSHRemoteError===true&&typeof value.code===`string`)return value}const TYPERT_OWNED_VALUE=Symbol.for(`dsh.typert.owned-value`);function isTypertOwnedValue(value){return typeof value===`object`&&value!==null&&TYPERT_OWNED_VALUE in value&&value[TYPERT_OWNED_VALUE]===true}function isRemoteJsonValue(value){return visitJsonValue(value,new Set)}function isRemoteUplinkItem(value){return value===void 0||isRemoteJsonValue(value)}function visitJsonValue(value,ancestors){if(value===null||typeof value===`string`||typeof value===`boolean`)return true;if(typeof value===`number`)return Number.isFinite(value)&&!Object.is(value,-0);if(typeof value!==`object`)return false;if(ancestors.has(value)||!hasPlainPrototype(value))return false;ancestors.add(value);try{if(Array.isArray(value)){if(Reflect.ownKeys(value).length!==value.length+1)return false;for(let index=0;index<value.length;index++)if(!Object.hasOwn(value,index)||!visitJsonValue(value[index],ancestors))return false;return true}for(const key of Reflect.ownKeys(value)){if(typeof key!==`string`)return false;if(Object.getOwnPropertyDescriptor(value,key)?.enumerable!==true||!visitJsonValue(Reflect.get(value,key),ancestors))return false}return true}finally{ancestors.delete(value)}}const REMOTE_STREAM_MUX_PATH=`/api/remote.mux`;const REMOTE_EVENT_STREAM_ENDPOINT=`$events`;const REMOTE_EVENT_RESULT_ENDPOINT=`$events/result`;const REMOTE_EVENT_STREAM_PAYLOAD={args:{}};function projectRemoteEventRejection(reason){const record=typeof reason===`object`&&reason!==null?reason:void 0;const name=stringProperty(record,`name`)??`Error`;const message=stringProperty(record,`message`)??String(reason);const code=stringProperty(record,`code`);const details=record===void 0?void 0:Reflect.get(record,`details`);return{name,message,...code===void 0?{}:{code},...details===void 0||!isRemoteJsonValue(details)?{}:{details}}}function isRemoteEventId(value){return typeof value===`string`&&value.length>0}function isRemoteEventClientId(value){return typeof value===`string`&&value.length>0}function isRemoteEventAgentId(value){return typeof value===`string`&&value.length>0}function parseRemoteStreamServerMessage(text){return parseMessage(text,value=>{if(value.type===`item`&&(exactKeys(value,[`type`,`streamId`])||exactKeys(value,[`type`,`streamId`,`value`]))&&validId(value.streamId))return value;if(value.type===`end`&&exactKeys(value,[`type`,`streamId`])&&validId(value.streamId))return value;if(value.type===`error`&&exactKeys(value,[`type`,`streamId`,`error`])&&validId(value.streamId)&&isRecord(value.error)&&exactKeys(value.error,[`code`,`message`,`details`])&&typeof value.error.code===`string`&&typeof value.error.message===`string`&&isRecord(value.error.details))return value;throw new Error(`api gateway: invalid Remote stream server message`)})}function parseMessage(text,validate){let decoded;try{decoded=JSON.parse(text)}catch(cause){throw new Error(`api gateway: Remote stream message is not JSON`,{cause})}if(!isRecord(decoded))throw new Error(`api gateway: Remote stream message must be an object`);return validate(decoded)}function isRecord(value){return typeof value===`object`&&value!==null&&!Array.isArray(value)}function exactKeys(value,expected){return Reflect.ownKeys(value).length===expected.length&&expected.every(key=>Object.hasOwn(value,key))}function validId(value){return typeof value===`string`&&value.length>0}function stringProperty(value,key){if(value===void 0)return void 0;const candidate=Reflect.get(value,key);return typeof candidate===`string`?candidate:void 0}const MIN_CAPACITY=16;var Deque=class{buffer=new Array(MIN_CAPACITY);head=0;count=0;get size(){return this.count}pushBack(value){this.ensureCapacity();const tail=this.head+this.count;this.buffer[tail<this.buffer.length?tail:tail-this.buffer.length]=value;this.count+=1}pushFront(value){this.ensureCapacity();this.head=this.head===0?this.buffer.length-1:this.head-1;this.buffer[this.head]=value;this.count+=1}popFront(){if(this.count===0)return void 0;const value=this.buffer[this.head];this.buffer[this.head]=void 0;this.head+=1;if(this.head===this.buffer.length)this.head=0;this.count-=1;this.compact();return value}clear(){this.buffer=new Array(MIN_CAPACITY);this.head=0;this.count=0}ensureCapacity(){if(this.count<this.buffer.length)return;this.resize(this.buffer.length*2)}compact(){if(this.count===0){this.head=0;return}if(this.buffer.length>MIN_CAPACITY&&this.count<=this.buffer.length/4)this.resize(Math.max(MIN_CAPACITY,this.buffer.length/2))}resize(capacity){const next=new Array(capacity);let source=this.head;for(let index=0;index<this.count;index+=1){next[index]=this.buffer[source];source+=1;if(source===this.buffer.length)source=0}this.buffer=next;this.head=0}};function randomUUID(){const bytes=globalThis.crypto.getRandomValues(new Uint8Array(16));const hex=Array.from(bytes,(byte,index)=>{return(index===6?byte&15|64:index===8?byte&63|128:byte).toString(16).padStart(2,`0`)}).join(``);return`${hex.slice(0,8)}-${hex.slice(8,12)}-${hex.slice(12,16)}-${hex.slice(16,20)}-${hex.slice(20)}`}const REMOTE_STREAM_CARRIER_CODE=`gateway/carrier-lost`;var RemoteStreamCarrierError=class extends Error{code=REMOTE_STREAM_CARRIER_CODE;constructor(message,options){super(message,options);this.name=`RemoteStreamCarrierError`}};var RemoteStreamSocketLostError=class extends RemoteStreamCarrierError{lostGeneration;constructor(message,lostGeneration,options){super(message,options);this.lostGeneration=lostGeneration}};function isRemoteStreamCarrierFailure(error){return error instanceof Error&&remoteErrorOf(error)===void 0&&`code`in error&&error.code===REMOTE_STREAM_CARRIER_CODE}const UPLINK_DONE={value:void 0,done:true};var RemoteStreamMuxClient=class{openSocket;waitForReconnect;generation;socket;cancelCandidate;keepAlive;revision=0;streams=new Map;waiters=new Set;socketClosures=new Set;running=false;disposed=false;failure;constructor(openSocket=()=>new WebSocket(remoteStreamUrl()),waitForReconnect=false,generation=()=>void 0){this.openSocket=openSocket;this.waitForReconnect=waitForReconnect;this.generation=generation}start(){if(this.disposed)return;this.running=true;if(this.socket?.readyState===1)return;const pending=this.keepAlive;if(pending===void 0)this.maintain();else pending.then(()=>{this.maintain()})}reconnect(){if(!this.running||this.disposed)return;const failure=this.socketLost(`api gateway: Remote stream reconnect requested`);const pending=this.keepAlive;this.revision++;this.failure=void 0;this.cancelCandidate?.(failure);const socket=this.socket;if(socket!==void 0){this.socket=void 0;this.failAll(failure);socket.close(4e3,`reconnect requested`)}if(pending===void 0)this.maintain();else pending.then(()=>{this.maintain()})}async*open(endpoint,payload,signal,uplink){signal.throwIfAborted();const streamId=randomUUID();const inbox=new StreamInbox;const stream={inbox,pump:void 0};let carrier;let opened=false;let terminal=false;const abort=()=>{inbox.fail(signal.reason)};signal.addEventListener(`abort`,abort,{once:true});try{const socket=await this.waitForSocket(signal);signal.throwIfAborted();carrier=socket;this.streams.set(streamId,stream);this.send(socket,{type:`open`,streamId,endpoint,payload});opened=true;if(uplink!==void 0)stream.pump=this.pumpUplink(socket,streamId,uplink,signal,inbox);while(true){const frame=await inbox.next();signal.throwIfAborted();if(frame.type===`item`){yield frame.value;continue}terminal=true;if(frame.type===`error`)throw new RemoteError(frame.error.code,frame.error.message,frame.error.details);return}}finally{signal.removeEventListener(`abort`,abort);this.streams.delete(streamId);stream.pump?.stop();if(opened&&!terminal&&carrier?.readyState===1)this.send(carrier,{type:`cancel`,streamId});if(stream.pump!==void 0)await stream.pump.done}}pumpUplink(socket,streamId,uplink,signal,inbox){let stopped;const interruption={value:void 0,done:true};const uplinkIterator=uplink[Symbol.asyncIterator]();const state={stopping:false,exhausted:false,released:false};const release=()=>{if(state.released||state.exhausted)return;state.released=true;if(uplink instanceof ClientUplinkQueue)uplink.close();Promise.resolve().then(()=>uplinkIterator.return?.()).catch(()=>void 0)};return{done:(async()=>{try{while(true){if(state.stopping)return;stopped=Promise.withResolvers();const next=await Promise.race([uplinkIterator.next(),stopped.promise]);stopped=void 0;if(state.stopping||next===interruption||signal.aborted||this.socket!==socket)return;if(next.done===true){state.exhausted=true;break}this.send(socket,{type:`item`,streamId,value:next.value})}this.send(socket,{type:`end`,streamId})}catch(error){inbox.fail(error)}finally{stopped=void 0;release()}})(),stop:()=>{if(state.stopping)return;state.stopping=true;stopped?.resolve(interruption);release()}}}async close(){if(!this.disposed){this.disposed=true;this.running=false;const error=new Error(`api gateway: Remote stream client disposed`);this.failAll(error);for(const waiter of[...this.waiters])waiter.reject(error);this.cancelCandidate?.(error);const socket=this.socket;this.socket=void 0;socket?.close(1e3,`disposed`)}await this.keepAlive;await Promise.all(this.socketClosures)}async connect(){const socket=this.openSocket(REMOTE_STREAM_MUX_PATH);const closed=new Promise(resolve=>{socket.addEventListener(`close`,()=>{resolve()},{once:true})});this.socketClosures.add(closed);closed.then(()=>{this.socketClosures.delete(closed)});return new Promise((resolve,reject)=>{let settled=false;const rejectCandidate=error=>{settled=true;socket.removeEventListener(`open`,opened);socket.removeEventListener(`message`,received);this.cancelCandidate=void 0;if(socket.readyState<2)socket.close();reject(error)};const opened=()=>{settled=true;this.cancelCandidate=void 0;this.socket=socket;for(const waiter of[...this.waiters])waiter.resolve(socket);resolve(socket)};const failed=()=>{if(!settled){rejectCandidate(this.socketLost(`api gateway: Remote stream WebSocket failed to open`));return}const error=this.socketLost(`api gateway: Remote stream WebSocket failed`);this.lost(socket,error);if(socket.readyState<2)socket.close()};const closed=()=>{socket.removeEventListener(`open`,opened);socket.removeEventListener(`error`,failed);socket.removeEventListener(`message`,received);if(!settled){rejectCandidate(this.socketLost(`api gateway: Remote stream WebSocket closed before opening`));return}this.lost(socket)};const received=event=>{this.receive(socket,event.data)};this.cancelCandidate=rejectCandidate;socket.addEventListener(`open`,opened,{once:true});socket.addEventListener(`error`,failed);socket.addEventListener(`message`,received);socket.addEventListener(`close`,closed,{once:true})})}waitForSocket(signal){signal.throwIfAborted();if(this.socket?.readyState===1)return Promise.resolve(this.socket);if(this.disposed)return Promise.reject(new Error(`api gateway: Remote stream client disposed`));if(!this.running)return Promise.reject(new Error(`api gateway: Remote stream client not started`));if(this.failure!==void 0)return Promise.reject(this.failure);return new Promise((resolve,reject)=>{const aborted=()=>{waiter.reject(signal.reason)};const cleanup=()=>{this.waiters.delete(waiter);signal.removeEventListener(`abort`,aborted)};const waiter={revision:this.revision,resolve:socket=>{cleanup();resolve(socket)},reject:error=>{cleanup();reject(error)}};this.waiters.add(waiter);signal.addEventListener(`abort`,aborted,{once:true})})}receive(socket,data){if(socket!==this.socket)return;try{if(typeof data!==`string`)throw new Error(`api gateway: Remote stream WebSocket requires text messages`);const frame=parseRemoteStreamServerMessage(data);const stream=this.streams.get(frame.streamId);if(stream===void 0)return;stream.inbox.push(frame);if(frame.type!==`item`)stream.pump?.stop()}catch(error){const failure=this.socketLost(`api gateway: invalid Remote stream frame`,{cause:error});this.failAll(failure);this.lost(socket,failure);socket.close(4002,`invalid Remote stream frame`)}}socketLost(message,options){return new RemoteStreamSocketLostError(message,this.generation(),options)}lost(socket,error=this.socketLost(`api gateway: Remote stream WebSocket closed`)){if(this.socket!==socket)return;this.socket=void 0;if(!this.waitForReconnect)this.failure=error;this.failAll(error);if(!this.waitForReconnect)for(const waiter of[...this.waiters])waiter.reject(error)}maintain(){if(!this.running||this.disposed)return;if(this.socket?.readyState===1||this.keepAlive!==void 0)return;const revision=this.revision;this.failure=void 0;const task=this.connect().then(()=>void 0,error=>{if(!this.running)return;const failure=isRemoteStreamCarrierFailure(error)?error:this.socketLost(`api gateway: Remote stream WebSocket failed to open`,{cause:error});if(this.revision===revision)this.failure=failure;for(const waiter of[...this.waiters])if(waiter.revision<=revision)waiter.reject(failure)});this.keepAlive=task;task.then(()=>{this.keepAlive=void 0})}failAll(error){for(const stream of this.streams.values()){stream.inbox.fail(error);stream.pump?.stop()}}send(socket,message){socket.send(JSON.stringify(message))}};var StreamInbox=class{frames=new Deque;wake;failure;push(frame){if(this.failure!==void 0)return;this.frames.pushBack(frame);this.wake?.();this.wake=void 0}fail(error){if(this.failure!==void 0)return;this.failure=error instanceof Error?error:new Error(String(error),{cause:error});this.frames.clear();this.wake?.();this.wake=void 0}async next(){while(this.frames.size===0){if(this.failure!==void 0)throw this.failure;await new Promise(resolve=>{this.wake=resolve})}return this.frames.popFront()}};var ClientUplinkQueue=class{endpoint;items=new Deque;ended=false;closed=false;wake;constructor(endpoint){this.endpoint=endpoint}push(item){if(this.closed)throw new Error(`client api: ${this.endpoint} stream has terminated`);if(this.ended)throw new Error(`client api: ${this.endpoint} uplink was ended`);this.items.pushBack(item);this.signal()}end(){if(this.ended||this.closed)return;this.ended=true;this.signal()}close(){if(this.closed)return;this.closed=true;this.items.clear();this.signal()}[Symbol.asyncIterator](){return this}async next(){while(true){if(this.closed)return UPLINK_DONE;if(this.items.size>0)return{value:this.items.popFront(),done:false};if(this.ended)return UPLINK_DONE;if(this.wake!==void 0)throw new Error(`client api: ${this.endpoint} uplink has one pending read`);await new Promise(resolve=>{this.wake=resolve})}}return(){this.close();return Promise.resolve(UPLINK_DONE)}signal(){const wake=this.wake;this.wake=void 0;wake?.()}};function remoteStreamUrl(){const globals=globalThis;const url=new URL(REMOTE_STREAM_MUX_PATH.slice(1),globals.__DSH_TRANSPORT__?.streamBaseUrl??document.baseURI);url.protocol=url.protocol===`https:`?`wss:`:`ws:`;return url.href}const REMOTE_EVENT_NEXT=Symbol(`api-gateway.remote-event.next`);var ClientRemoteEvents=class{ownerCtx;connection;openStream;eventPrefix=`internal/api-gateway/remote-event/${randomUUID()}/`;unregisterGeneration;activeGeneration;constructor(ownerCtx,connection,openStream){this.ownerCtx=ownerCtx;this.connection=connection;this.openStream=openStream;this.unregisterGeneration=connection.registerGenerationSource(this.runGeneration)}subscribe(callerCtx,event,listener){const dispose=privateEvents(callerCtx).on(this.eventKey(event),listener);return()=>{dispose()}}async dispose(){this.unregisterGeneration();await Promise.allSettled([this.activeGeneration])}runGeneration=(signal,ready)=>{const tracked=this.pumpEvents(signal,ready).finally(()=>{if(this.activeGeneration===tracked)this.activeGeneration=void 0});this.activeGeneration=tracked;return tracked};deliver(frame){privateEvents(this.ownerCtx).parallel(this.eventKey(frame.event),...frame.args).catch(error=>{this.reportError(frame.event,error)})}async pumpEvents(signal,ready){let clientId;const failed=new AbortController;const generationSignal=AbortSignal.any([signal,failed.signal]);const active=new Map;const tasks=new Set;const source=this.openStream(REMOTE_EVENT_STREAM_ENDPOINT,REMOTE_EVENT_STREAM_PAYLOAD,generationSignal);let streamFailed=false;let streamError;try{for await(const value of source){if(clientId===void 0){const opening=parseRemoteEventReady(value);clientId=opening.clientId;ready(opening.host);continue}const frame=parseRemoteEventFrame(value);if(frame.type===`cancel`){active.get(frame.eventId)?.abort(new Error(`client api: Remote event was cancelled by the Host`));continue}if(frame.type===`emit`){this.deliver(frame);continue}const controller=new AbortController;active.set(frame.eventId,controller);const deliverySignal=AbortSignal.any([generationSignal,controller.signal]);const task=this.answer(frame,clientId,deliverySignal).catch(error=>{if(!deliverySignal.aborted)failed.abort(error)}).finally(()=>{active.delete(frame.eventId);tasks.delete(task)});tasks.add(task)}}catch(error){streamFailed=true;streamError=error}finally{for(const controller of active.values())controller.abort(new Error(`client api: Remote event generation ended`));await Promise.allSettled(tasks)}if(failed.signal.aborted)throw toError(failed.signal.reason,`client api: Remote event result delivery failed`);if(signal.aborted)return;if(streamFailed)throw streamError;throw new Error(`client api: forwarded Remote event stream ended unexpectedly`)}async answer(frame,clientId,signal){const adapter=this.ownerCtx.typert.contexts.getClient(`agent`);let resolved;try{resolved=adapter?.resolve(frame.agentId)}catch(error){this.reportError(frame.event,error)}const owned=isTypertOwnedValue(resolved)?resolved:void 0;try{const target=isTypertOwnedValue(resolved)?resolved.value:resolved;let outcome={kind:`next`};if(target!==void 0)try{outcome=await this.dispatchWaterfall(target,frame,signal)}catch(error){if(signal.aborted)return;outcome={kind:`rejected`,error:projectRemoteEventRejection(error)}}if(signal.aborted)return;const result={clientId,eventId:frame.eventId,outcome:outcome.kind===`result`&&outcome.value===void 0?{kind:`result`}:outcome};const response=await this.connection.rpc.call(`/api`,REMOTE_EVENT_RESULT_ENDPOINT,{args:result},signal);if(!response.ok)throw new Error(response.error.message)}finally{owned?.[Symbol.dispose]()}}async dispatchWaterfall(target,frame,signal){const request={...frame.request,agent:target,signal};const value=await privateEvents(target).waterfall(target,this.eventKey(frame.event),request,()=>Promise.resolve(REMOTE_EVENT_NEXT));if(value!==REMOTE_EVENT_NEXT&&value!==void 0&&!isRemoteJsonValue(value))throw new TypeError(`Remote event listener result is not lossless JSON data`);return value===REMOTE_EVENT_NEXT?{kind:`next`}:{kind:`result`,value}}eventKey(event){return`${this.eventPrefix}${event}`}reportError(event,error){console.error(`client api: Remote event ${JSON.stringify(event)} listener threw:`,error)}};function parseRemoteEventReady(value){if(!isRemoteEventRecord(value)||!hasExactRemoteEventKeys(value,[`type`,`clientId`,`host`])||value.type!==`ready`||!isRemoteEventClientId(value.clientId)||!isRemoteEventRecord(value.host)||!hasExactRemoteEventKeys(value.host,[`home`])||typeof value.host.home!==`string`)throw new TypeError(`client api: forwarded Remote event stream did not begin with ready`);return{clientId:value.clientId,host:{home:value.host.home}}}function parseRemoteEventFrame(value){if(!isRemoteEventRecord(value))invalidRemoteEventFrame();if(value.type===`cancel`&&hasExactRemoteEventKeys(value,[`type`,`eventId`])&&isRemoteEventId(value.eventId))return{type:`cancel`,eventId:value.eventId};if(value.type===`emit`&&hasExactRemoteEventKeys(value,[`type`,`event`,`args`])&&validRemoteEventName(value.event)&&Array.isArray(value.args)&&isRemoteJsonValue(value.args))return{type:`emit`,event:value.event,args:value.args};if(value.type===`waterfall`&&hasExactRemoteEventKeys(value,[`type`,`event`,`eventId`,`agentId`,`request`])&&validRemoteEventName(value.event)&&isRemoteEventId(value.eventId)&&isRemoteEventAgentId(value.agentId)&&isRemoteEventRecord(value.request)&&!Object.hasOwn(value.request,`agent`)&&!Object.hasOwn(value.request,`signal`)&&isRemoteJsonValue(value.request))return{type:`waterfall`,event:value.event,eventId:value.eventId,agentId:value.agentId,request:value.request};invalidRemoteEventFrame()}function isRemoteEventRecord(value){return hasPlainPrototype(value)&&!Array.isArray(value)}function hasExactRemoteEventKeys(value,keys){return Reflect.ownKeys(value).length===keys.length&&keys.every(key=>Object.hasOwn(value,key))}function validRemoteEventName(value){return typeof value===`string`&&value.length>0}function invalidRemoteEventFrame(){throw new TypeError(`client api: invalid forwarded Remote event frame`)}function privateEvents(ctx){return ctx.events}function toError(reason,message){return reason instanceof Error?reason:new Error(message,{cause:reason})}var RemoteStream=class{connection;options;lifetime=new AbortController;generationAbort;iterator;closing;revision=0;taken=false;constructor(connection,options){this.connection=connection;this.options=options}get signal(){return this.lifetime.signal}restart(){if(this.lifetime.signal.aborted)return;this.revision++;this.generationAbort?.abort(new Error(`${this.options.name} generation restarted`))}dispose(){if(this.closing!==void 0)return this.closing;if(!this.lifetime.signal.aborted){const reason=new Error(`${this.options.name} disposed`);this.lifetime.abort(reason);this.generationAbort?.abort(reason)}const iterator=this.iterator;if(iterator===void 0)return Promise.resolve();const closing=closeRemoteStreamIterator(iterator);this.closing=closing;return closing}[Symbol.asyncIterator](){if(this.taken)throw new Error(`${this.options.name} already has a consumer`);this.taken=true;const iterator=this.read();this.iterator=iterator;return iterator}async*read(){let attempt=0;let generation=0;let observedRevision=this.revision;try{while(!isAborted(this.lifetime.signal)){if(observedRevision!==this.revision){observedRevision=this.revision;attempt=0}const revision=this.revision;const generationAbort=new AbortController;this.generationAbort=generationAbort;const signal=AbortSignal.any([this.lifetime.signal,generationAbort.signal]);const generationId=++generation;let accepted=false;try{for await(const value of this.options.open(signal)){if(isAborted(this.lifetime.signal))return;if(revision!==this.revision)break;yield{generation:generationId,value,signal,accept:()=>{if(this.generationAbort!==generationAbort||revision!==this.revision)return;accepted=true;attempt=0}}}if(isAborted(this.lifetime.signal))return;if(revision!==this.revision)continue;throw this.options.ended(accepted)}catch(error){if(isAborted(this.lifetime.signal))return;if(revision!==this.revision)continue;if(!isRemoteStreamCarrierFailure(error))throw terminalStreamFailure(error);this.options.carrierFailed?.(error);if(revision!==this.revision)continue;if(!(error instanceof RemoteStreamSocketLostError))attempt++;generationAbort.abort(new Error(`${this.options.name} generation ended`));const retryAbort=new AbortController;this.generationAbort=retryAbort;try{await waitForRemoteStreamRetry(this.connection,error,attempt,AbortSignal.any([this.lifetime.signal,retryAbort.signal]))}catch(retryError){if(isAborted(this.lifetime.signal))return;if(revision!==this.revision)continue;throw terminalStreamFailure(retryError)}}finally{this.generationAbort=void 0;if(!generationAbort.signal.aborted)generationAbort.abort(new Error(`${this.options.name} generation ended`))}}}finally{if(!this.lifetime.signal.aborted)this.lifetime.abort(new Error(`${this.options.name} consumer closed`));this.generationAbort?.abort(this.lifetime.signal.reason);this.generationAbort=void 0}}};async function waitForRemoteStreamRetry(connection,error,attempt,signal){signal.throwIfAborted();const socketLoss=error instanceof RemoteStreamSocketLostError;const stale=socketLoss?error.lostGeneration:void 0;const current=connection.generation.getSnapshot();if(current!==void 0&&current!==stale){if(socketLoss||attempt===1)return;throw error}await new Promise((resolve,reject)=>{const subscription={finished:false};const finish=failure=>{if(subscription.finished)return;subscription.finished=true;subscription.dispose?.();signal.removeEventListener(`abort`,aborted);if(failure===void 0)resolve();else reject(failure)};const inspect=()=>{const generation=connection.generation.getSnapshot();if(generation!==void 0&&generation!==stale)finish()};const aborted=()=>{finish(new Error(`Remote stream retry aborted`,{cause:signal.reason}))};const dispose=connection.generation.subscribe(inspect);subscription.dispose=dispose;if(subscription.finished)dispose();signal.addEventListener(`abort`,aborted,{once:true});if(signal.aborted)aborted();else inspect()})}function terminalStreamFailure(error){return remoteErrorOf(error)??new RemoteError(`gateway/internal`,error instanceof Error?error.message:String(error),{},{cause:error})}function isAborted(signal){return signal.aborted}async function closeRemoteStreamIterator(iterator){try{await iterator.return?.()}catch(_iteratorReturnFailed){}}function protocolViolation$1(message){return new RemoteError(`gateway/internal`,message,{})}var RemoteJournalStream=class{options;stream;initialRequest;resumeCursor;hasResumeCursor=false;generation=0;firstCursor;lastCursor;started=false;opened=false;disposed=false;done;closing;pendingNext;constructor(remote,options){this.options=options;this.stream=remote.$stream({name:options.name,open:signal=>this.follow(this.initialRequest,signal),ended:accepted=>accepted?new RemoteStreamCarrierError(`${options.name} ended without a terminal result`):protocolViolation$1(`${this.hasResumeCursor?`resumed `:``}${options.name} ended before its opening cursor`),...options.carrierFailed===void 0?{}:{carrierFailed:options.carrierFailed}})}get signal(){return this.stream.signal}async open(request){if(this.started)throw new Error(`${this.options.name} already opened`);this.started=true;this.initialRequest=request;const iterator=this.stream[Symbol.asyncIterator]();try{const first=await this.takeNext(iterator);if(first.done)throw protocolViolation$1(`${this.options.name} ended before its opening cursor`);this.replaceGeneration(first.value,false);this.opened=true;this.done=this.consume(iterator)}catch(error){await this.stream.dispose();throw error}}async prepend(request){if(!this.opened||this.disposed)throw new Error(`${this.options.name} is not open`);const page=await this.readPage(request,this.currentCursor(),this.stream.signal);this.stream.signal.throwIfAborted();const entries=this.options.entries(page);this.assertPage(entries);const before=this.firstCursor;const accepted=before===void 0?[...entries]:entries.filter(entry=>this.options.compare(this.options.first(entry),before)<0);const tail=accepted.at(-1);if(tail!==void 0&&before!==void 0&&!this.options.follows(this.options.last(tail),before)){this.options.publish({type:`prepend`,page,entries:[],hasMore:false});throw protocolViolation$1(`${this.options.name} history page is discontinuous`)}const first=accepted[0];if(first!==void 0)this.firstCursor=this.options.first(first);this.options.publish({type:`prepend`,page,entries:accepted,hasMore:this.options.hasMore(page)})}releaseBefore(cursor){this.firstCursor=cursor}restart(){this.stream.restart()}dispose(){if(this.closing!==void 0)return this.closing;this.disposed=true;const done=this.done;const closing=(async()=>{await this.stream.dispose();await done})();this.closing=closing;return closing}async consume(iterator){try{while(true){const next=await this.takeNext(iterator);if(next.done)return;const item=next.value;if(item.generation!==this.generation){this.replaceGeneration(item,true);continue}if(item.value.type===`opened`)throw protocolViolation$1(`${this.options.name} emitted more than one opening cursor`);if(item.value.type===`notification`){this.publishNotification(item.value.notification);continue}await this.acceptEntry(item.value.entry,item,iterator)}}catch(error){if(!this.disposed)this.options.failed(error)}}replaceGeneration(initial,resumed){const opening=this.opening(initial,resumed);this.replaceFromOpening(opening.page,opening.cursor)}opening(item,resumed){if(item.value.type!==`opened`)throw protocolViolation$1(`${resumed?`resumed `:``}${this.options.name} emitted an entry before its opening cursor`);const cursor=item.value.cursor;if(resumed&&this.lastCursor!==void 0&&this.options.compare(cursor,this.lastCursor)<0)throw protocolViolation$1(`${this.options.name} resumed at a cursor behind the last applied entry`);this.generation=item.generation;item.accept();return{cursor,page:item.value.page}}replaceFromOpening(page,cursor){this.assertPageThrough(page,cursor);const entries=[...this.options.entries(page)];this.assertPage(entries);const first=entries[0];this.firstCursor=first===void 0?void 0:this.options.first(first);this.lastCursor=cursor;this.setResumeCursor(cursor);this.options.publish({type:`replace`,page,entries,hasMore:this.options.hasMore(page)})}async acceptEntry(entry,item,iterator){const{first,last:cursor}=this.entryRange(entry);const last=this.lastCursor;if(this.options.compare(cursor,last)<=0)return;if(this.options.compare(first,last)<=0)throw protocolViolation$1(`${this.options.name} emitted a partially overlapping entry`);if(!this.options.follows(last,first)){const request=this.repairPageRequest();const superseded=await this.replaceThrough(request,cursor,item.generation,item.signal,iterator,[entry],[]);if(superseded!==void 0)this.replaceGeneration(superseded,true);return}if(this.firstCursor===void 0)this.firstCursor=first;this.lastCursor=cursor;this.setResumeCursor(cursor);this.options.publish({type:`append`,entry})}async replaceThrough(request,requiredCursor,generation,signal,iterator,queued,notifications){let read=await this.readPageWhileFollowing(request,requiredCursor,generation,signal,iterator,queued,notifications);if(read.type===`superseded`)return read.item;let page=read.page;this.assertPageThrough(page,requiredCursor);let entries=this.mergeReplacement(page,queued);let target=this.maxCursor(requiredCursor,queued);if(entries===void 0||this.options.compare(this.tailCursor(entries),target)<0){read=await this.readPageWhileFollowing(this.repairPageRequest(),target,generation,signal,iterator,queued,notifications);if(read.type===`superseded`)return read.item;page=read.page;this.assertPageThrough(page,target);entries=this.mergeReplacement(page,queued);target=this.maxCursor(requiredCursor,queued)}if(entries===void 0||this.options.compare(this.tailCursor(entries),target)<0)throw protocolViolation$1(`${this.options.name} page did not reach its opening cursor`);const first=entries[0];this.firstCursor=first===void 0?void 0:this.options.first(first);this.lastCursor=this.tailCursor(entries);this.setResumeCursor(this.lastCursor);this.options.publish({type:`replace`,page,entries,hasMore:this.options.hasMore(page)});for(const notification of notifications)this.publishNotification(notification)}async readPageWhileFollowing(request,through,generation,signal,iterator,queued,notifications){const page=this.readPage(request,through,signal).then(value=>({type:`page`,value}),error=>({type:`page-error`,error}));while(true){const pending=this.nextResult(iterator);const next=pending.then(value=>({type:`next`,value}),error=>({type:`next-error`,error}));const result=await Promise.race([page,next]);if(result.type===`page`){signal.throwIfAborted();return{type:`page`,page:result.value}}if(result.type===`page-error`){if(!signal.aborted||this.stream.signal.aborted)throw result.error;return this.awaitReplacementGeneration(generation,iterator,pending)}this.releaseNext();if(result.type===`next-error`)throw result.error;if(result.value.done){signal.throwIfAborted();throw protocolViolation$1(`${this.options.name} ended while reading its replacement page`)}const item=result.value.value;if(item.generation!==generation)return{type:`superseded`,item};if(item.value.type===`opened`)throw protocolViolation$1(`${this.options.name} emitted more than one opening cursor`);if(item.value.type===`notification`){notifications.push(item.value.notification);continue}queued.push(item.value.entry)}}async awaitReplacementGeneration(generation,iterator,initial){let pending=initial;while(true){let next;try{next=await pending}finally{this.releaseNext()}if(next.done){this.stream.signal.throwIfAborted();throw protocolViolation$1(`${this.options.name} ended while replacing an aborted page generation`)}const item=next.value;if(item.generation!==generation)return{type:`superseded`,item};if(item.value.type===`opened`)throw protocolViolation$1(`${this.options.name} emitted more than one opening cursor`);pending=this.nextResult(iterator)}}mergeReplacement(page,queued){const entries=[...this.options.entries(page)];this.assertPage(entries);for(const entry of queued)this.entryRange(entry);const sorted=[...queued].sort((left,right)=>this.options.compare(this.options.first(left),this.options.first(right)));let tail=this.tailCursor(entries);for(const entry of sorted){const first=this.options.first(entry);const last=this.options.last(entry);if(this.options.compare(last,tail)<=0)continue;if(this.options.compare(first,tail)<=0)throw protocolViolation$1(`${this.options.name} replacement contains a partially overlapping entry`);if(!this.options.follows(tail,first))return void 0;entries.push(entry);tail=last}return entries}maxCursor(cursor,entries){let result=cursor;for(const entry of entries){const candidate=this.options.last(entry);if(this.options.compare(candidate,result)>0)result=candidate}return result}nextResult(iterator){this.pendingNext??=iterator.next();return this.pendingNext}async takeNext(iterator){const pending=this.nextResult(iterator);try{return await pending}finally{this.releaseNext()}}releaseNext(){this.pendingNext=void 0}publishNotification(notification){this.options.publish({type:`notification`,notification})}repairPageRequest(){return this.repairRequest(this.initialRequest)}setResumeCursor(cursor){this.resumeCursor=cursor;this.hasResumeCursor=true}currentCursor(){return this.resumeCursor}tailCursor(entries){const tail=entries.at(-1);return tail===void 0?this.options.emptyCursor:this.options.last(tail)}assertPage(entries){const iterator=entries[Symbol.iterator]();const first=iterator.next();if(first.done)return;let previousRange=this.entryRange(first.value);for(const entry of iterator){const range=this.entryRange(entry);if(!this.options.follows(previousRange.last,range.first))throw protocolViolation$1(`${this.options.name} page contains discontinuous entries`);previousRange=range}}entryRange(entry){const first=this.options.first(entry);const last=this.options.last(entry);if(this.options.compare(first,last)>0)throw protocolViolation$1(`${this.options.name} entry has an inverted cursor range`);return{first,last}}assertPageThrough(page,through){const tail=this.tailCursor(this.options.entries(page));if(this.options.compare(tail,through)!==0)throw protocolViolation$1(`${this.options.name} page did not end at its requested cursor`)}};function protocolViolation(message){return new RemoteError(`gateway/internal`,message,{})}var RemoteSnapshotStream=class{stream;options;started=false;disposed=false;done;constructor(stream,options){this.stream=stream;this.options=options}start(){if(this.started)return;this.started=true;this.done=this.consume()}restart(){this.stream.restart()}async dispose(){this.disposed=true;await this.stream.dispose();await this.done}async consume(){let generation=0;let snapshotSeen=false;try{for await(const item of this.stream){if(item.generation!==generation){generation=item.generation;snapshotSeen=false}if(this.options.isSnapshot(item.value)){if(snapshotSeen)throw protocolViolation(`${this.options.name} emitted more than one opening snapshot`);this.options.replace(item.value);snapshotSeen=true;item.accept();continue}if(!snapshotSeen)throw protocolViolation(`${this.options.name} emitted an update before its opening snapshot`);this.options.update(item.value)}}catch(error){if(!this.disposed)this.options.failed(error)}}};const inject=[`typert`,`connection`];function apply(ctx){new ClientRemoteService(ctx)}var ClientRemoteService=class extends _deepseek_ai_cordis.Service{ownerCtx;connection;namespaces=new Map;hostFacts;streams;events;mutations=Promise.resolve();constructor(ctx){super(ctx,`remote`);this.ownerCtx=ctx;const connection=ctx.get(`connection`);this.connection=connection;this.streams=new RemoteStreamMuxClient(path=>connection.openWebSocket(path),connection.interactions===`answer`,()=>connection.generation.getSnapshot());if(connection.interactions===`answer`)this.events=new ClientRemoteEvents(ctx,connection,(endpoint,payload,signal)=>this.openRemoteStream(endpoint,payload,signal));if(connection.rpc.open===void 0)this.streams.start();let disposed=false;let loop;const start=()=>{if(disposed||connection.interactions===`none`)return;if(connection.rpc.open===void 0)this.streams.start();loop=connection.start({onConnected:()=>{this.ownerCtx.emit(`connection/reset`)},onReconnectRequested:()=>{if(connection.rpc.open===void 0)this.streams.reconnect()}})};const loader=ctx.get(`loader`);if(loader===void 0)start();else loader.await().then(start,()=>{});ctx.effect(()=>async()=>{disposed=true;loop?.stop();await this.events?.dispose();await this.streams.close()},`api-gateway.client.transport`)}$stream(options){if(this.connection.interactions===`none`)throw new Error(`client api: $stream requires interactions=answer; use a generated stream method`);return new RemoteStream(this.connection,options)}get $host(){const home=this.connection.generation.getSnapshot()?.host.home;if(this.hostFacts===void 0||this.hostFacts.home!==home)this.hostFacts={home,isLoopback:this.connection.isLoopback};return this.hostFacts}async $mount(contribution){const callerCtx=this.ctx;const owned=callerCtx.effect(async()=>{const dispose=await this.enqueue(()=>this.mountContribution(callerCtx,contribution));return()=>this.enqueue(dispose)},`api-gateway.client.$mount(${JSON.stringify(contribution.package)})`);await owned;return async()=>{await owned()}}$on(event,listener){if(this.events===void 0)throw new Error(`client api: forwarded events require interactions=answer`);return this.events.subscribe(this.ctx,event,listener)}openRemoteStream(endpoint,payload,signal,uplink,noConnection=`client api: ${endpoint} has no active Connection`){const connection=this.ownerCtx.get(`connection`);if(connection===void 0)throw new Error(noConnection);const local=connection.rpc.open?.(`/api`,endpoint,payload,signal,uplink);return local===void 0?this.streams.open(endpoint,payload,signal,uplink):normalizeConnectionStream(local)}enqueue(operation){const result=this.mutations.then(operation,operation);this.mutations=result.then(()=>void 0,()=>void 0);return result}async mountContribution(callerCtx,contribution){this.validateContribution(contribution);const disposeRemote=callerCtx.typert.remotes.register(contribution);const groups=new Map;for(const descriptor of contribution.descriptors){const group=groups.get(descriptor.namespace);if(group===void 0)groups.set(descriptor.namespace,[descriptor]);else group.push(descriptor)}const installed=[];try{for(const[namespace,descriptors]of groups)installed.push(await this.installNamespace(namespace,descriptors))}catch(error){for(const dispose of installed.reverse())await dispose();await disposeRemote();throw error}return async()=>{for(const dispose of installed.reverse())await dispose();await disposeRemote()}}validateContribution(contribution){const direct=new Map;const scoped=new Map;const add=(table,descriptor,kind)=>{const methods=table.get(descriptor.namespace)??new Set;if(methods.has(descriptor.method))throw new Error(`client api: contribution repeats ${kind} method ${endpointOf(descriptor)}`);methods.add(descriptor.method);table.set(descriptor.namespace,methods);if((this.namespaces.get(descriptor.namespace)?.service)?.has(kind,descriptor.method)===true)throw new Error(`client api: ${kind} method ${endpointOf(descriptor)} is already mounted`)};for(const descriptor of contribution.descriptors){requireStrictInputs(descriptor);if(descriptor.invocation.kind===`direct`)add(direct,descriptor,`direct`);if(scopedProjection(descriptor)!==void 0)add(scoped,descriptor,`scoped`)}const namespaces=new Set([...direct.keys(),...scoped.keys()]);for(const namespace of namespaces){const service=this.namespaces.get(namespace)?.service;if(service===void 0){if(namespace in this)throw new Error(`client api: namespace ${JSON.stringify(namespace)} conflicts with the Remote service`);const serviceKey=remoteServiceKey(namespace);if(this.ownerCtx.reflect.props[serviceKey]?.type===`accessor`||this.ownerCtx.get(serviceKey)!==void 0)throw new Error(`client api: namespace ${JSON.stringify(namespace)} conflicts with an existing Remote namespace`)}for(const method of new Set([...direct.get(namespace)??[],...scoped.get(namespace)??[]]))if(service===void 0)RemoteNamespaceService.assertMethodAvailable(namespace,method);else service.assertMethodAvailable(method)}}async installNamespace(name,descriptors){let namespace=this.namespaces.get(name);let installed;if(namespace===void 0)({namespace,installed}=await this.createNamespace(name,descriptors));else installed=installMethods(namespace.service,descriptors);const handle=namespace;return async()=>{for(const method of[...installed].reverse()){if(!method.token.active)continue;method.token.active=false;method.token.abort.abort();if(method.scoped)handle.service.remove(`scoped`,method.descriptor.method,method.token);if(method.direct)handle.service.remove(`direct`,method.descriptor.method,method.token)}await this.disposeNamespace(name,handle)}}async createNamespace(name,descriptors){let service;let installed;const fiber=this.ownerCtx.use({name:remoteServiceKey(name),apply:ctx=>{service=new RemoteNamespaceService(ctx,name,(direct,scoped,caller,args)=>this.invokeMethod(direct,scoped,caller,args));installed=installMethods(service,descriptors)}});try{await fiber}catch(error){await fiber.dispose();throw error}if(service===void 0||installed===void 0)throw new Error(`client api: namespace ${JSON.stringify(name)} did not start`);const namespace={service,dispose:fiber.dispose};this.namespaces.set(name,namespace);return{namespace,installed}}async disposeNamespace(name,namespace){if(!namespace.service.empty||this.namespaces.get(name)!==namespace)return;this.namespaces.delete(name);await namespace.dispose()}invokeMethod(direct,scoped,callerCtx,values){if(scoped!==void 0){const identity=this.ownerCtx.typert.contexts.getClient(scoped.projection.context)?.identity(callerCtx);if(identity!==void 0)return this.invokeSelected(scoped.descriptor,scoped.projection,scoped.token,callerCtx,values,{value:identity})}if(direct!==void 0)return this.invokeSelected(direct.descriptor,void 0,direct.token,callerCtx,values);if(scoped!==void 0)return this.invokeSelected(scoped.descriptor,scoped.projection,scoped.token,callerCtx,values);throw new Error(`client api: Remote method is no longer mounted`)}invokeSelected(descriptor,projection,token,callerCtx,values,boundIdentity){if(descriptor.mode!==void 0)return this.invokeStream(descriptor,projection,token,callerCtx,values,boundIdentity);return this.invoke(descriptor,projection,token,callerCtx,values,boundIdentity)}async invoke(descriptor,projection,token,callerCtx,values,boundIdentity){const endpoint=endpointOf(descriptor);if(!token.active)return withdrawn(endpoint);const prepared=this.prepareInvocation(descriptor,projection,token,callerCtx,values,boundIdentity);const connection=this.ownerCtx.get(`connection`);if(connection===void 0)throw new Error(`client api: ${endpoint} has no active Connection`);try{const result=await connection.rpc.call(`/api`,endpoint,{args:prepared.args},prepared.signal);if(!mountActive(token))return withdrawn(endpoint);prepared.signal.throwIfAborted();if(!result.ok)return{ok:false,error:rebuiltFailure(result.error)};return{ok:true,value:descriptor.result.mode===`strict`&&descriptor.result.decode!==void 0?descriptor.result.decode(result.value):result.value}}catch(error){if(prepared.signal.aborted)return cancelledFailure(endpoint,error);return carrierFailure(endpoint,error)}}invokeStream(descriptor,projection,token,callerCtx,values,boundIdentity){const endpoint=endpointOf(descriptor);if(!token.active)throw new Error(withdrawn(endpoint).error.message);const prepared=this.prepareInvocation(descriptor,projection,token,callerCtx,values,boundIdentity);const generation=new AbortController;const uplink=new ClientUplinkQueue(endpoint);return new ClientStreamHandle(endpoint,this.openRemoteStream(endpoint,{args:prepared.args},AbortSignal.any([prepared.signal,generation.signal]),uplink),uplink,generation,token)}prepareInvocation(descriptor,projection,token,callerCtx,values,boundIdentity){const endpoint=endpointOf(descriptor);const expected=descriptor.parameters.length-(projection?.parameterIndex===void 0?0:1);const hasCallerSignal=descriptor.cancellation!==void 0&&values.length===expected+1;if(values.length!==expected&&!hasCallerSignal){const contract=descriptor.cancellation===void 0?`${String(expected)} argument(s)`:`${String(expected)} business argument(s) plus an optional AbortSignal`;throw new Error(`client api: ${endpoint} expected ${contract}, got ${String(values.length)}`)}const args=Object.create(null);if(projection!==void 0){const adapter=boundIdentity===void 0?this.ownerCtx.typert.contexts.getClient(projection.context):void 0;if(boundIdentity===void 0&&adapter===void 0)throw new Error(`client api: ${endpoint} has no Client Context adapter for ${JSON.stringify(projection.context)}`);const identity=boundIdentity===void 0?adapter?.identity(callerCtx):boundIdentity.value;if(identity===void 0)throw new Error(`client api: ${endpoint} requires a ${JSON.stringify(projection.context)} Context`);args[projection.wire]=identity}let valueIndex=0;descriptor.parameters.forEach((parameter,parameterIndex)=>{if(parameterIndex===projection?.parameterIndex)return;const value=values[valueIndex];if(value!==void 0)args[parameter.wire]=value;valueIndex+=1});const callerSignal=hasCallerSignal?values[expected]:void 0;return{endpoint,args,signal:callerSignal===void 0?token.abort.signal:AbortSignal.any([token.abort.signal,callerSignal])}}};var ClientStreamHandle=class{endpoint;uplink;generation;token;downlink;primed;consumed=false;disposed=false;constructor(endpoint,downlink,uplink,generation,token){this.endpoint=endpoint;this.uplink=uplink;this.generation=generation;this.token=token;this.downlink=downlink[Symbol.asyncIterator]();this.primed=this.downlink.next();this.primed.catch(()=>{this.uplink.close()})}send(item){if(!isRemoteUplinkItem(item))throw new Error(`client api: ${this.endpoint} uplink item is not a lossless JSON value`);this.uplink.push(item)}end(){this.uplink.end()}dispose(){if(this.disposed)return;this.disposed=true;this.uplink.close();this.generation.abort(new Error(`client api: ${this.endpoint} stream disposed`));Promise.resolve(this.downlink.return?.()).catch(()=>void 0)}[Symbol.asyncIterator](){if(this.consumed)throw new Error(`client api: ${this.endpoint} stream has one consumer`);this.consumed=true;const iteration=this.iterate();return{next:()=>iteration.next(),return:value=>{this.dispose();return iteration.return(value)}}}async*iterate(){try{while(true){const next=await(this.primed??this.downlink.next());this.primed=void 0;if(this.disposed||next.done===true)return;if(!mountActive(this.token))throw new Error(withdrawn(this.endpoint).error.message);yield next.value}}catch(error){if(this.disposed)return;throw error}finally{this.dispose();await this.downlink.return?.()}}};var RemoteNamespaceService=class RemoteNamespaceService extends _deepseek_ai_cordis.Service{invokeRemote;methods=new Map;namespace;static assertMethodAvailable(namespace,method){if(REMOTE_NAMESPACE_FIELDS.has(method)||method in RemoteNamespaceService.prototype)throw new Error(`client api: method ${JSON.stringify(`${namespace}/${method}`)} conflicts with its namespace service`)}constructor(ctx,name,invokeRemote){super(ctx,remoteServiceKey(name));this.invokeRemote=invokeRemote;this.namespace=name}assertMethodAvailable(method){RemoteNamespaceService.assertMethodAvailable(this.namespace,method);if(method in this&&!this.methods.has(method))throw new Error(`client api: method ${JSON.stringify(`${this.namespace}/${method}`)} conflicts with its namespace service`)}get empty(){return this.methods.size===0}has(kind,method){return this.methods.get(method)?.[kind]!==void 0}installDirect(descriptor,token){this.install(descriptor.method,`direct`,{descriptor,token})}installScoped(descriptor,projection,token){this.install(descriptor.method,`scoped`,{descriptor,projection,token})}install(method,kind,value){this.assertMethodAvailable(method);let record=this.methods.get(method);const fresh=record===void 0;record??={};if(fresh){Object.defineProperty(this,method,{configurable:true,enumerable:true,get:function(){const callerCtx=this.ctx;const current=this.methods.get(method);const direct=current?.direct;const scoped=current?.scoped;return(...args)=>{return this.invokeRemote(direct,scoped,callerCtx,args)}}});this.methods.set(method,record)}if(kind===`direct`)record.direct=value;else record.scoped=value}remove(kind,method,token){const record=this.methods.get(method);const current=record?.[kind];if(record===void 0||current?.token!==token)return;if(kind===`direct`)delete record.direct;else delete record.scoped;if(record.direct!==void 0||record.scoped!==void 0)return;this.methods.delete(method);Reflect.deleteProperty(this,method)}};function installMethods(service,descriptors){const installed=[];try{for(const descriptor of descriptors){const method={descriptor,token:{active:true,abort:new AbortController},direct:false,scoped:false};installed.push(method);if(descriptor.invocation.kind===`direct`){service.installDirect(descriptor,method.token);method.direct=true}const projection=scopedProjection(descriptor);if(projection!==void 0){service.installScoped(descriptor,projection,method.token);method.scoped=true}}}catch(error){for(const method of[...installed].reverse()){method.token.active=false;method.token.abort.abort();if(method.scoped)service.remove(`scoped`,method.descriptor.method,method.token);if(method.direct)service.remove(`direct`,method.descriptor.method,method.token)}throw error}return installed}const REMOTE_NAMESPACE_FIELDS=new Set([`ctx`,`empty`,`invokeRemote`,`methods`,`name`,`namespace`]);function remoteServiceKey(namespace){return`remote:${namespace}`}function endpointOf(descriptor){return`${descriptor.namespace}/${descriptor.method}`}function mountActive(token){return token.active}function scopedProjection(descriptor){if(descriptor.invocation.kind===`context`)return{context:descriptor.invocation.context,wire:descriptor.invocation.wire};if(descriptor.scope===void 0)return void 0;const lookupParameters=descriptor.parameters.map((parameter,index)=>({parameter,index})).filter(candidate=>candidate.parameter.source===`lookup`);const selected=lookupParameters.length===1?lookupParameters[0]:void 0;if(selected===void 0||selected.parameter.wire!==descriptor.scope.wire||selected.parameter.lookup!==descriptor.scope.context)throw new Error(`client api: generated Remote ${endpointOf(descriptor)} scope must select its only lookup parameter`);return{context:descriptor.scope.context,wire:descriptor.scope.wire,parameterIndex:selected.index}}function requireStrictInputs(descriptor){const endpoint=endpointOf(descriptor);for(const parameter of descriptor.parameters)requireStrictCodec(parameter.codec,endpoint,parameter.wire);if(descriptor.uplink!==void 0)requireStrictCodec(descriptor.uplink.codec,endpoint,`uplink`);if(descriptor.invocation.kind===`context`)requireStrictCodec(descriptor.invocation.codec,endpoint,descriptor.invocation.wire)}function requireStrictCodec(codec,endpoint,field){if(codec.mode!==`strict`)throw new Error(`client api: generated Remote ${endpoint} field ${JSON.stringify(field)} has no strict codec`)}function withdrawn(endpoint){return internalFailure(`client api: Remote method ${endpoint} is no longer mounted`)}function carrierFailure(endpoint,error){return internalFailure(`client api: ${endpoint} failed: ${error instanceof Error?error.message:String(error)}`)}function cancelledFailure(endpoint,cause){return{ok:false,error:new RemoteError(`gateway/cancelled`,`client api: Remote invocation \"${endpoint}\" was aborted`,{},{cause})}}function internalFailure(message){return{ok:false,error:new RemoteError(`gateway/internal`,message,{})}}function isRemoteFailure(error){return remoteErrorOf(error)!==void 0}function rebuiltFailure(error){return new RemoteError(error.code,error.message,error.details)}async function*normalizeConnectionStream(source){try{yield*source}catch(error){if(!(error instanceof Error))throw error;const marker=error.dshRemoteStreamFailure;if(marker?.kind===`remote`)throw new RemoteError(marker.code,error.message,marker.details);if(marker?.kind===`carrier`)throw new RemoteStreamCarrierError(error.message,{cause:error});throw error}}exports.RemoteJournalStream=RemoteJournalStream;exports.RemoteSnapshotStream=RemoteSnapshotStream;exports.RemoteStream=RemoteStream;exports.RemoteStreamCarrierError=RemoteStreamCarrierError;exports.apply=apply;exports.cancelledFailure=cancelledFailure;exports.carrierFailure=carrierFailure;exports.inject=inject;exports.isRemoteFailure=isRemoteFailure;exports.isRemoteStreamCarrierFailure=isRemoteStreamCarrierFailure;return module.exports}", False, True, value_29, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "factory", value_30, True)
        value_32 = local_t2p_l9_48b1474cb7_16
        value_33 = value_32
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l10_bfb1783f2d_35 = _Cell(value_35)
        value_37 = local_t2p_l10_bfb1783f2d_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_38, True)
        value_40 = value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_top_3742493____82dfb6c192 = False
def fn_resource_0_mjs_t2p_top_3742493____82dfb6c192(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_3742493____82dfb6c192"
    global _linked_fn_resource_0_mjs_t2p_top_3742493____82dfb6c192, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fb502d354c2e
    if not _linked_fn_resource_0_mjs_t2p_top_3742493____82dfb6c192:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4f as unit_fb502d354c2e
        _linked_fn_resource_0_mjs_t2p_top_3742493____82dfb6c192 = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "__ModuleLoader__", True)
        local_t2p_l124_90f030d837_2 = value_2
        value_4 = local_t2p_l124_90f030d837_2
        value_5 = "load"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l125_dfc203f750_7 = value_7
        value_9 = local_t2p_l124_90f030d837_2
        value_10 = local_t2p_l125_dfc203f750_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l126_a538c967b7_11 = value_11
        value_13 = local_t2p_l126_a538c967b7_11
        value_14 = local_t2p_l124_90f030d837_2
        value_15 = local_t2p_l125_dfc203f750_7
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l127_ca7e0756c7_16 = value_16
        value_18 = local_t2p_l127_ca7e0756c7_16
        value_19 = "@deepseek-ai/dsh-client-ui-renderer"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "id", value_20, True)
        value_22 = local_t2p_l127_ca7e0756c7_16
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_fb502d354c2e.fn_resource_0_mjs_t2p_call_3742572____9c40b3d570(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                value_28 = _Cell(value_27)
                return value_25(value_28)
            return _Function(unit_fb502d354c2e.fn_resource_0_mjs_t2p_call_3742572____9c40b3d570, invoke, clone, state._function_code(unit_fb502d354c2e.fn_resource_0_mjs_t2p_call_3742572____9c40b3d570), (state, capture0,))
        value_29 = value_25(value_24)
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "factory", 1.0, "require=>{var module={exports:{}};var exports=module.exports;Object.defineProperty(exports,Symbol.toStringTag,{value:`Module`});var __commonJSMin=(cb,mod)=>()=>(mod||(cb((mod={exports:{}}).exports,mod),cb=null),mod.exports);let react_jsx_runtime=require(\"react/jsx-runtime\");let react=require(\"react\");let _deepseek_ai_dsh_client_ui_slots_client=require(\"@deepseek-ai/dsh-client-ui-slots/client\");let _deepseek_ai_cordis=require(\"@deepseek-ai/cordis\");let react_dom=require(\"react-dom\");let react_dom_client=require(\"react-dom/client\");\n/**\n* @license React\n* use-sync-external-store-shim.production.js\n*\n* Copyright (c) Meta Platforms, Inc. and affiliates.\n*\n* This source code is licensed under the MIT license found in the\n* LICENSE file in the root directory of this source tree.\n*/\nvar require_use_sync_external_store_shim_production=__commonJSMin((exports=>{var React$1=require(\"react\");function is(x,y){return x===y&&(0!==x||1/x===1/y)||x!==x&&y!==y}var objectIs=`function`===typeof Object.is?Object.is:is,useState=React$1.useState,useEffect=React$1.useEffect,useLayoutEffect=React$1.useLayoutEffect,useDebugValue=React$1.useDebugValue;function useSyncExternalStore$2(subscribe,getSnapshot){var value=getSnapshot(),_useState=useState({inst:{value,getSnapshot}}),inst=_useState[0].inst,forceUpdate=_useState[1];useLayoutEffect(function(){inst.value=value;inst.getSnapshot=getSnapshot;checkIfSnapshotChanged(inst)&&forceUpdate({inst})},[subscribe,value,getSnapshot]);useEffect(function(){checkIfSnapshotChanged(inst)&&forceUpdate({inst});return subscribe(function(){checkIfSnapshotChanged(inst)&&forceUpdate({inst})})},[subscribe]);useDebugValue(value);return value}function checkIfSnapshotChanged(inst){var latestGetSnapshot=inst.getSnapshot;inst=inst.value;try{var nextValue=latestGetSnapshot();return!objectIs(inst,nextValue)}catch(error){return!0}}function useSyncExternalStore$1(subscribe,getSnapshot){return getSnapshot()}var shim=`undefined`===typeof window||`undefined`===typeof window.document||`undefined`===typeof window.document.createElement?useSyncExternalStore$1:useSyncExternalStore$2;exports.useSyncExternalStore=void 0!==React$1.useSyncExternalStore?React$1.useSyncExternalStore:shim}));var require_shim=__commonJSMin(((exports,module)=>{module.exports=require_use_sync_external_store_shim_production()}));\n/**\n* @license React\n* use-sync-external-store-shim/with-selector.production.js\n*\n* Copyright (c) Meta Platforms, Inc. and affiliates.\n*\n* This source code is licensed under the MIT license found in the\n* LICENSE file in the root directory of this source tree.\n*/\nvar require_with_selector_production=__commonJSMin((exports=>{var React=require(\"react\"),shim=require_shim();function is(x,y){return x===y&&(0!==x||1/x===1/y)||x!==x&&y!==y}var objectIs=`function`===typeof Object.is?Object.is:is,useSyncExternalStore=shim.useSyncExternalStore,useRef=React.useRef,useEffect=React.useEffect,useMemo=React.useMemo,useDebugValue=React.useDebugValue;exports.useSyncExternalStoreWithSelector=function(subscribe,getSnapshot,getServerSnapshot,selector,isEqual){var instRef=useRef(null);if(null===instRef.current){var inst={hasValue:!1,value:null};instRef.current=inst}else inst=instRef.current;instRef=useMemo(function(){function memoizedSelector(nextSnapshot){if(!hasMemo){hasMemo=!0;memoizedSnapshot=nextSnapshot;nextSnapshot=selector(nextSnapshot);if(void 0!==isEqual&&inst.hasValue){var currentSelection=inst.value;if(isEqual(currentSelection,nextSnapshot))return memoizedSelection=currentSelection}return memoizedSelection=nextSnapshot}currentSelection=memoizedSelection;if(objectIs(memoizedSnapshot,nextSnapshot))return currentSelection;var nextSelection=selector(nextSnapshot);if(void 0!==isEqual&&isEqual(currentSelection,nextSelection))return memoizedSnapshot=nextSnapshot,currentSelection;memoizedSnapshot=nextSnapshot;return memoizedSelection=nextSelection}var hasMemo=!1,memoizedSnapshot,memoizedSelection,maybeGetServerSnapshot=void 0===getServerSnapshot?null:getServerSnapshot;return[function(){return memoizedSelector(getSnapshot())},null===maybeGetServerSnapshot?void 0:function(){return memoizedSelector(maybeGetServerSnapshot())}]},[getSnapshot,getServerSnapshot,selector,isEqual]);var value=useSyncExternalStore(subscribe,instRef[0],instRef[1]);useEffect(function(){inst.hasValue=!0;inst.value=value},[value]);useDebugValue(value);return value}}));var require_with_selector=__commonJSMin(((exports,module)=>{module.exports=require_with_selector_production()}));var import_with_selector=require_with_selector();function bindSnapshotSelector(w){const subscribe=fn=>w.subscribe(fn);const getSnapshot=()=>w.getSnapshot();return function useSelector(sel,eq){return(0,import_with_selector.useSyncExternalStoreWithSelector)(subscribe,getSnapshot,void 0,sel,eq)}}var SlotAssemblyError=class extends Error{};const HostContext=(0,react.createContext)(null);function useHost(){const host=(0,react.useContext)(HostContext);if(host===null)throw new SlotAssemblyError(`slot machinery rendered outside the installed renderer tree`);return host}const RootBindingContext=(0,react.createContext)(null);const ScopeBindingContext=(0,react.createContext)(null);function useRootBinding(){const binding=(0,react.useContext)(RootBindingContext);if(binding===null)throw new SlotAssemblyError(`slot rendered outside the root standard-source provider`);return binding}function useScopeBinding(){const binding=(0,react.useContext)(ScopeBindingContext);if(binding===null)throw new SlotAssemblyError(`scoped slot rendered outside its scope provider`);return binding}function ScopeBindingProvider({binding,children}){return(0,react_jsx_runtime.jsx)(ScopeBindingContext.Provider,{value:binding,children})}function observableHook(source){let hook=hookCache.get(source);if(hook===void 0){hook=bindSnapshotSelector(source);hookCache.set(source,hook)}return hook}const hookCache=new WeakMap;const absentSource={getSnapshot:()=>void 0,subscribe:()=>()=>{}};function maybeObservableHook(source){if(source!==void 0)return observableHook(source);return useAbsentSnapshot}function useAbsentSnapshot(_selector,_equal){observableHook(absentSource)(()=>void 0)}function keyedHookCall(defaultKey,keyOrSelector,second,equal){if(typeof keyOrSelector!==`string`)return{key:defaultKey,member:void 0,selector:keyOrSelector,equal:second};if(typeof second===`string`)return{key:keyOrSelector,member:second,selector:void 0,equal:void 0};return{key:keyOrSelector,member:void 0,selector:second,equal}}function keyedObservableHook(source,defaultKey){if(source===void 0)return absentKeyedHook;let hooks=keyedHookCache.get(source);if(hooks===void 0){hooks=new Map;keyedHookCache.set(source,hooks)}const cacheKey=defaultKey??NO_DEFAULT_KEY;let hook=hooks.get(cacheKey);if(hook===void 0){hook=(keyOrSelector,second,equal)=>{const call=keyedHookCall(defaultKey,keyOrSelector,second,equal);return observableHook((call.key===void 0?void 0:call.member===void 0?source(call.key):source(call.key,call.member))??absentSource)(call.selector??identity,call.equal)};hooks.set(cacheKey,hook)}return hook}const NO_DEFAULT_KEY=Symbol(`no default key`);const keyedHookCache=new WeakMap;const identity=value=>value;const absentKeyedHook=(keyOrSelector,second,equal)=>{const call=keyedHookCall(void 0,keyOrSelector,second,equal);return observableHook(absentSource)(call.selector??identity,call.equal)};function RootStandardProvider({children}){const binding=observableHook(useHost().root)(value=>value);return(0,react_jsx_runtime.jsx)(RootBindingContext.Provider,{value:binding,children})}function ScopeProvider({scope,children}){const host=useHost();observableHook(host.scopeRevision)(value=>value);const adapter=host.scope(scope);if(adapter===void 0)throw new SlotAssemblyError(`scope '${scope}' rendered without an installed adapter`);const binding=observableHook(adapter.current)(value=>value);return(0,react_jsx_runtime.jsx)(ScopeBindingContext.Provider,{value:binding,children})}const factoryRenderCache=new WeakMap;function boundRenderFactorySlot(caller){let render=factoryRenderCache.get(caller);if(render!==void 0)return render;render=((name,props,options)=>(0,react_jsx_runtime.jsx)(FactoryOutlet,{name,inputProps:props,slots:options?.slots,fallback:options?.fallback,caller}));factoryRenderCache.set(caller,render);return render}const renderSlotCache=new WeakMap;function boundRenderSlot(host,entry){let binding=renderSlotCache.get(entry);if(!binding){binding=(key,owner,opts)=>{if(!host.isLive(entry))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`renderSlot('${key}') from a disposed registration`);const declared=entry.children?.[key];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is not declared by this entry's children`);if(declared.kind===`chain`)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is declared 'chain' — use renderSlotChain`);return(0,react_jsx_runtime.jsx)(SlotOutlet,{slotKey:key,ownerProps:owner,opts,declaredInline:declared.inline===true,moduleName:entry.module??``})};renderSlotCache.set(entry,binding)}return binding}const renderSlotChainCache=new WeakMap;function boundRenderSlotChain(host,entry){let binding=renderSlotChainCache.get(entry);if(!binding){binding=(key,owner,opts)=>{if(!host.isLive(entry))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`renderSlotChain('${key}') from a disposed registration`);const declared=entry.children?.[key];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is not declared by this entry's children`);if(declared.kind!==`chain`)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is declared '${declared.kind}', not 'chain' — use renderSlot`);return(0,react_jsx_runtime.jsx)(SlotOutlet,{slotKey:key,ownerProps:owner,opts,declaredInline:declared.inline===true,moduleName:entry.module??``})};renderSlotChainCache.set(entry,binding)}return binding}const factoryChildKits=new WeakMap;function factoryChildKit(host,definition,supplier){const children=definition.children;if(children===void 0)return void 0;let cached=factoryChildKits.get(definition);if(cached===void 0){cached={chain:Object.values(children).some(spec=>spec.kind===`chain`),bySupplier:new WeakMap};factoryChildKits.set(definition,cached)}let kit=cached.bySupplier.get(supplier);if(kit!==void 0)return kit;const moduleName=supplier.module??``;kit={renderSlot:(key,owner,opts)=>{if(!host.isFactoryLive(definition))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`renderSlot('${key}') from a disposed Factory`);const declared=children[key];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is not declared by this Factory`);if(declared.kind===`chain`)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is declared 'chain' — use renderSlotChain`);return(0,react_jsx_runtime.jsx)(SlotOutlet,{slotKey:key,ownerProps:owner,opts,declaredInline:declared.inline===true,moduleName})}};if(cached.chain)kit.renderSlotChain=(key,owner,opts)=>{if(!host.isFactoryLive(definition))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`renderSlotChain('${key}') from a disposed Factory`);const declared=children[key];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is not declared by this Factory`);if(declared.kind!==`chain`)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is declared '${declared.kind}', not 'chain' — use renderSlot`);return(0,react_jsx_runtime.jsx)(SlotOutlet,{slotKey:key,ownerProps:owner,opts,declaredInline:declared.inline===true,moduleName})};cached.bySupplier.set(supplier,kit);return kit}const rootInjectCache=new WeakMap;const sessionInjectCache=new WeakMap;const sessionMaybeInjectCache=new WeakMap;const EMPTY_INJECTED_PROPS={};function runInject(entry,binding,actions){const inject=entry.inject;if(!inject)return EMPTY_INJECTED_PROPS;const args=[];if(binding!==void 0)args.push(binding.key);if(actions!==void 0)args.push(actions);return bindInjectSources(inject(...args))}function bindInjectSources(face){const sources=face[`hooks`];const keyedSources=face[`keyedHooks`];if(sources===void 0&&keyedSources===void 0)return face;const{hooks:_hooks,keyedHooks:_keyedHooks,...rest}=face;const bound=rest;for(const[name,source]of Object.entries(sources??{})){const hookName=(0,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName)(name);bound[hookName]=observableHook(source)}for(const[name,source]of Object.entries(keyedSources??{})){const hookName=(0,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName)(name);bound[hookName]=keyedObservableHook(source)}return bound}const slotInjectCache=new WeakMap;const EMPTY_SLOT_INJECT={props:EMPTY_INJECTED_PROPS};function cachedSlotInject(face){if(face===void 0)return EMPTY_SLOT_INJECT;let bound=slotInjectCache.get(face);if(bound!==void 0)return bound;const definitions=face[`hooks`];if(definitions===void 0){bound={props:face};slotInjectCache.set(face,bound);return bound}const{hooks:_hooks,...rest}=face;const props=rest;let factories;for(const[name,definition]of Object.entries(definitions)){const hookName=(0,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName)(name);if(typeof definition===`function`){factories??={};factories[name]=definition}else props[hookName]=observableHook(definition)}bound=factories===void 0?{props}:{props,slotHookFactories:factories};slotInjectCache.set(face,bound);return bound}function bindSlotHookFactories(factories,standard,hookContext){const hooks={};for(const[name,factory]of Object.entries(factories)){const hookName=(0,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName)(name);hooks[hookName]=factory(standard,hookContext)}return hooks}function cachedRootInject(entry,actions){let props=rootInjectCache.get(entry);if(!props){props=runInject(entry,void 0,actions);rootInjectCache.set(entry,props)}return props}function cachedSessionInject(entry,binding,actions){let perBinding=sessionInjectCache.get(entry);if(!perBinding){perBinding=new WeakMap;sessionInjectCache.set(entry,perBinding)}let props=perBinding.get(binding);if(!props){props=runInject(entry,binding,actions);perBinding.set(binding,props)}return props}function cachedSessionMaybeInject(entry,binding,actions){let perBinding=sessionMaybeInjectCache.get(entry);if(!perBinding){perBinding=new WeakMap;sessionMaybeInjectCache.set(entry,perBinding)}let props=perBinding.get(binding);if(!props){props=runInject(entry,binding,actions);perBinding.set(binding,props)}return props}const localeSeatCache=new WeakMap;function localeSeat(face,ns){let perNs=localeSeatCache.get(face);if(!perNs){perNs=new Map;localeSeatCache.set(face,perNs)}const revision=face.getSnapshot().revision;const cached=perNs.get(ns);if(cached&&cached.revision===revision)return cached.t;const bound=face.bind(ns);const t=(key,params)=>bound(key,params);perNs.set(ns,{revision,t});return t}const noopSubscribe=()=>()=>{};const zeroRevision=()=>0;const localeSubscriptionCache=new WeakMap;function localeSubscription(face){let cached=localeSubscriptionCache.get(face);if(!cached){cached={subscribe:fn=>face.subscribe(fn),getRevision:()=>face.getSnapshot().revision};localeSubscriptionCache.set(face,cached)}return cached}function useLocaleRevision(face){const subscription=face!==void 0?localeSubscription(face):void 0;return(0,react.useSyncExternalStore)(subscription?.subscribe??noopSubscribe,subscription?.getRevision??zeroRevision)}let nextEntryKey=0;const entryKeys=new WeakMap;function entryKeyOf(entry){let key=entryKeys.get(entry);if(key===void 0){key=nextEntryKey++;entryKeys.set(entry,key)}return key}let nextSessionGenerationKey=0;const sessionGenerationKeys=new WeakMap;function sessionGenerationKeyOf(binding){let key=sessionGenerationKeys.get(binding.ctx);if(key===void 0){key=nextSessionGenerationKey++;sessionGenerationKeys.set(binding.ctx,key)}return key}var HocContentError=class extends Error{original;constructor(original){super(`hoc slot content failed`,{cause:original});this.original=original}};var HocContentBoundary=class extends react.Component{static getDerivedStateFromError(error){throw error instanceof HocContentError?error:new HocContentError(error)}render(){return this.props.children}};var HocOutletBoundary=class extends react.Component{static getDerivedStateFromError(error){throw error instanceof HocContentError?error.original:error}render(){return this.props.children}};var SlotErrorBoundary=class extends react.Component{state={failed:false};static getDerivedStateFromError(error){if(error instanceof SlotAssemblyError||error instanceof HocContentError)throw error;return{failed:true}}componentDidCatch(error){console.error(`slot entry crashed in '${this.props.slotKey}':`,error);this.props.onEntryError(error)}render(){const Anchor=this.props.anchor??`div`;if(this.state.failed)return this.props.crashed===void 0?(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":``,\"data-slot-error\":this.props.slotKey}):this.props.crashed;return this.props.children}};var FactoryErrorBoundary=class extends react.Component{state={failed:false};static getDerivedStateFromError(error){if(error instanceof SlotAssemblyError)throw error;return{failed:true}}componentDidCatch(error){console.error(`slot factory occurrence crashed in '${this.props.name}':`,error);this.props.onEntryError(error)}render(){const{anchor:Anchor,name,children}=this.props;return this.state.failed?(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":``,\"data-factory-error\":name}):children}};const rootStandardCache=new WeakMap;const sessionStandardCache=new WeakMap;const sessionMaybeStandardCache=new WeakMap;function materializeStandardBinding(binding,optional,defaultKey){const standard={...binding.props};for(const[name,source]of Object.entries(binding.hooks)){if(source===void 0&&!optional)throw new SlotAssemblyError(`strict standard hook '${name}' has no source`);standard[(0,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName)(name)]=optional?maybeObservableHook(source):observableHook(source)}for(const[name,source]of Object.entries(binding.keyedHooks)){if(source===void 0&&!optional)throw new SlotAssemblyError(`strict keyed standard hook '${name}' has no source resolver`);standard[(0,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName)(name)]=keyedObservableHook(source,defaultKey)}return standard}function standardProps(scope,rootBinding,scopeBinding){let root=rootStandardCache.get(rootBinding);if(root===void 0){root=materializeStandardBinding(rootBinding,false);rootStandardCache.set(rootBinding,root)}if(scope===`root`)return root;if(scopeBinding===void 0)throw new SlotAssemblyError(`scope '${scope}' rendered without a standard-source binding`);const cache=scope===`session`?sessionStandardCache:sessionMaybeStandardCache;let perScope=cache.get(rootBinding);if(perScope===void 0){perScope=new WeakMap;cache.set(rootBinding,perScope)}let standard=perScope.get(scopeBinding);if(standard!==void 0)return standard;standard={...materializeStandardBinding(rootBinding,false,scopeBinding.key),...materializeStandardBinding(scopeBinding,scope===`session-maybe`)};perScope.set(scopeBinding,standard);return standard}const scopeAreaCache=new WeakMap;function scopeAreaProvider(adapter){let Provider=scopeAreaCache.get(adapter);if(Provider!==void 0)return Provider;if(adapter.renderArea===void 0)throw new SlotAssemblyError(`scope 'session' adapter does not provide its area renderer`);const renderArea=adapter.renderArea.bind(adapter);Provider=function ScopeAreaProvider(props){const inherited=useScopeBinding();const explicit=Object.hasOwn(props,`session`);const source=adapter.bindingSource(props.session);const resolved=(0,react.useSyncExternalStore)(listener=>source.subscribe(listener),()=>source.getSnapshot(),()=>source.getSnapshot());const binding=explicit?resolved:inherited;return(0,react_jsx_runtime.jsx)(ScopeBindingProvider,{binding,children:renderArea(binding,props)})};scopeAreaCache.set(adapter,Provider);return Provider}function standardKit(host,entry,scope,rootBinding,scopeBinding){const standard=standardProps(scope,rootBinding,scopeBinding);const kit={...standard,renderFactorySlot:boundRenderFactorySlot(entry)};if(entry.locale!==void 0){const face=host.locale;if(face===void 0)throw new SlotAssemblyError(`entry declares locale namespace '${entry.locale}' but no locale face is installed (locale plugin missing from the composition?)`);kit[`t`]=localeSeat(face,entry.locale)}const scopedStoreBinding=scopeBinding?.key===void 0?void 0:scopeBinding;const store=host.storeOf(entry,scopedStoreBinding);if(store!==void 0){kit[`useStore`]=observableHook(store);kit[`actions`]=store.actions}if(entry.children!==void 0){kit[`renderSlot`]=boundRenderSlot(host,entry);if(Object.values(entry.children).some(spec=>spec.kind===`chain`))kit[`renderSlotChain`]=boundRenderSlotChain(host,entry);if(Object.values(entry.children).some(spec=>spec.scope!==`root`)){const adapter=host.scope(`session`);if(adapter===void 0)throw new SlotAssemblyError(`entry declares a session child without an installed 'session' scope adapter`);kit[`SessionProvider`]=scopeAreaProvider(adapter)}}return{kit,standard,actions:store?.actions}}function ContextualEntry({slotKey,Comp,kit,standard,injected,slotInjected,ownerProps,hookContext,hasHookContext,children}){const contextual=(0,react.useMemo)(()=>{if(!hasHookContext)throw new SlotAssemblyError(`slot '${slotKey}' has contextual injected Hooks but no hookContext`);return bindSlotHookFactories(slotInjected.slotHookFactories,standard,hookContext)},[hasHookContext,hookContext,slotInjected.slotHookFactories,slotKey,standard]);return(0,react_jsx_runtime.jsx)(Comp,{...kit,...injected,...slotInjected.props,...contextual,...ownerProps,children})}function renderEntry(slotKey,Comp,kit,standard,injected,slotInjected,ownerProps,hookContext,hasHookContext,children){if(slotInjected.slotHookFactories===void 0)return(0,react_jsx_runtime.jsx)(Comp,{...kit,...injected,...slotInjected.props,...ownerProps,children});return(0,react_jsx_runtime.jsx)(ContextualEntry,{slotKey,Comp,kit,standard,injected,slotInjected,ownerProps,hookContext,hasHookContext,children})}function SessionEntry({entry,ownerProps,binding,slotKey,slotInjected,hookContext,hasHookContext,children}){const host=useHost();const rootBinding=useRootBinding();const Comp=entry.component;const{kit,standard,actions}=standardKit(host,entry,`session`,rootBinding,binding);return renderEntry(slotKey,Comp,kit,standard,cachedSessionInject(entry,binding,actions),slotInjected,ownerProps,hookContext,hasHookContext,children)}function SessionMaybeEntryBody({entry,ownerProps,binding,slotKey,slotInjected,hookContext,hasHookContext,children}){const host=useHost();const rootBinding=useRootBinding();const Comp=entry.component;const{kit,standard,actions}=standardKit(host,entry,`session-maybe`,rootBinding,binding);return renderEntry(slotKey,Comp,kit,standard,cachedSessionMaybeInject(entry,binding,actions),slotInjected,ownerProps,hookContext,hasHookContext,children)}function SessionMaybeEntry({entry,ownerProps,slotKey,slotInjected,hookContext,hasHookContext,children}){const binding=useScopeBinding();const epoch=useMaybeIncarnation(binding);return(0,react_jsx_runtime.jsx)(SessionMaybeEntryBody,{entry,ownerProps,binding,slotKey,slotInjected,hookContext,hasHookContext,children},epoch)}const FIRST_INCARNATION={adopted:void 0,epoch:0};function useMaybeIncarnation(binding){const identity=binding.key===void 0?void 0:binding.ctx;const[state,setState]=(0,react.useState)(FIRST_INCARNATION);let{adopted,epoch}=state;if(identity!==void 0&&adopted===void 0){adopted=identity;setState({adopted,epoch})}else if(adopted!==void 0&&identity!==void 0&&identity!==adopted){adopted=identity;epoch+=1;setState({adopted,epoch})}else if(adopted!==void 0&&identity===void 0){adopted=void 0;epoch+=1;setState({adopted,epoch})}return epoch}function RootEntry({entry,ownerProps,slotKey,slotInjected,hookContext,hasHookContext,children}){const host=useHost();const rootBinding=useRootBinding();const Comp=entry.component;const{kit,standard,actions}=standardKit(host,entry,`root`,rootBinding,void 0);return renderEntry(slotKey,Comp,kit,standard,cachedRootInject(entry,actions),slotInjected,ownerProps,hookContext,hasHookContext,children)}const FactoryOccurrenceContext=(0,react.createContext)(null);const FactoryAncestryContext=(0,react.createContext)(new Set);const EMPTY_FACTORY_SELECTION={};function useFactorySlotRuntime(name,fallback){const occurrence=(0,react.useContext)(FactoryOccurrenceContext);if(occurrence===null)throw new SlotAssemblyError(`useFactorySlot() called outside a Factory occurrence`);if(!occurrence.host.isFactoryLive(occurrence.definition))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`useFactorySlot('${name}') from a disposed Factory`);const declared=occurrence.definition.slots?.[name];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`local slot '${name}' is not declared by factory '${occurrence.definition.name}'`);const selected=occurrence.selected[name];const Selected=selected??fallback;const usesFallback=selected===void 0;const{definition,host}=occurrence;const Anchor=declared.inline?`span`:`div`;return(0,react.useMemo)(function bindFactoryLocalComponent(){const localSlotKey=`${definition.name}:${name}`;return function BoundFactoryLocalComponent(localProps){const current=(0,react.useContext)(FactoryOccurrenceContext);const localScopeBinding=useScopeBinding();const localMaybeEpoch=useMaybeIncarnation(localScopeBinding);if(!host.isFactoryLive(definition))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`local slot '${name}' from a disposed Factory`);if(current===null||current.definition!==definition)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`local slot '${name}' rendered outside factory '${definition.name}'`);if(declared.scope===`session`&&localScopeBinding.key===void 0)throw new SlotAssemblyError(`strict session local slot '${name}' from factory '${definition.name}' rendered without a scope binding`);const localOwner=usesFallback?definition:current.caller;const localScopeIdentity=declared.scope===`root`?`root`:declared.scope===`session`?`session:${sessionGenerationKeyOf(localScopeBinding)}`:`session-maybe:${localMaybeEpoch}`;const localStandard=standardProps(declared.scope,current.rootBinding,localScopeBinding);const localRegistrationKit={...current.registrationKit,...factoryChildKit(host,definition,localOwner),renderFactorySlot:boundRenderFactorySlot(localOwner)};assertNoPropOverlap(`factory '${definition.name}' local slot '${name}'`,localRegistrationKit,localStandard);const provided={...localRegistrationKit,...localStandard};assertNoPropOverlap(`factory '${definition.name}' local slot '${name}'`,provided,localProps);const content=(0,react_jsx_runtime.jsx)(FactoryErrorBoundary,{name:localSlotKey,anchor:Anchor,onEntryError:(0,react.useCallback)(error=>{host.reportFactoryError(definition.name,localOwner,error)},[definition.name,host,localOwner]),children:(0,react_jsx_runtime.jsx)(Selected,{...provided,...localProps})},`${localSlotKey}:${localScopeIdentity}`);if(usesFallback)return content;return(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":localOwner.module??``,\"data-slot-factory-children\":localSlotKey,style:ANCHOR_STYLE,children:content})}},[Anchor,Selected,declared.scope,definition,host,name,usesFallback])}function assertNoPropOverlap(owner,provided,received){for(const name of Object.keys(received))if(Object.hasOwn(provided,name))throw new SlotAssemblyError(`${owner} received duplicate prop '${name}'`)}function factoryKit(host,definition,rootBinding,scopeBinding,occurrence){const standard=standardProps(definition.scope,rootBinding,scopeBinding);const registrationKit={renderFactorySlot:boundRenderFactorySlot(definition)};if(definition.locale!==void 0){const face=host.locale;if(face===void 0)throw new SlotAssemblyError(`factory declares locale namespace '${definition.locale}' but no locale face is installed`);registrationKit[`t`]=localeSeat(face,definition.locale)}const scoped=scopeBinding?.key===void 0?void 0:scopeBinding;const store=host.factoryStoreOf(definition,scoped,occurrence);if(store!==void 0){registrationKit[`useStore`]=observableHook(store);registrationKit[`actions`]=store.actions}const childKit=factoryChildKit(host,definition,definition);if(childKit!==void 0){registrationKit[`renderSlot`]=childKit.renderSlot;if(childKit.renderSlotChain!==void 0)registrationKit[`renderSlotChain`]=childKit.renderSlotChain}if(definition.children!==void 0){if(Object.values(definition.children).some(spec=>spec.scope!==`root`)){const sessionAdapter=host.scope(`session`);if(sessionAdapter===void 0)throw new SlotAssemblyError(`factory declares a session child without an installed 'session' scope adapter`);registrationKit[`SessionProvider`]=scopeAreaProvider(sessionAdapter)}}return{kit:{...standard,...registrationKit},registrationKit,actions:store?.actions}}function FactoryOccurrence({definition,inputProps,selected,caller,binding,maybeEpoch}){if(definition.scope===`root`)return(0,react_jsx_runtime.jsx)(FactoryOccurrenceBody,{definition,inputProps,selected,caller});if(definition.scope===`session`){if(binding.key===void 0)throw new SlotAssemblyError(`strict session factory '${definition.name}' rendered without a scope binding`);return(0,react_jsx_runtime.jsx)(FactoryOccurrenceBody,{definition,inputProps,selected,caller,scopeBinding:binding},sessionGenerationKeyOf(binding))}return(0,react_jsx_runtime.jsx)(FactoryOccurrenceBody,{definition,inputProps,selected,caller,scopeBinding:binding},maybeEpoch)}function FactoryOccurrenceBody({definition,inputProps,selected,caller,scopeBinding}){const host=useHost();const rootBinding=useRootBinding();const occurrence=(0,react.useRef)({}).current;const localeRevision=useLocaleRevision(host.locale);(0,react.useEffect)(()=>host.retainFactoryOccurrence(definition,occurrence),[definition,host,occurrence]);const{kit,registrationKit,actions}=(0,react.useMemo)(()=>factoryKit(host,definition,rootBinding,scopeBinding,occurrence),[definition,host,localeRevision,occurrence,rootBinding,scopeBinding]);const injected=(0,react.useMemo)(()=>runInject(definition,scopeBinding,actions),[actions,definition,scopeBinding]);assertNoPropOverlap(`factory '${definition.name}' inject`,kit,injected);const provided={...kit,...injected,useFactorySlot:useFactorySlotRuntime};assertNoPropOverlap(`factory '${definition.name}' occurrence`,provided,inputProps);const context=(0,react.useMemo)(()=>({host,definition,selected,registrationKit:{...registrationKit,...injected},rootBinding,caller}),[caller,definition,host,injected,registrationKit,rootBinding,selected]);const Comp=definition.component;return(0,react_jsx_runtime.jsx)(FactoryOccurrenceContext.Provider,{value:context,children:(0,react_jsx_runtime.jsx)(Comp,{...provided,...inputProps})})}function FactoryOutlet({name,inputProps,slots:selected=EMPTY_FACTORY_SELECTION,fallback,caller}){const host=useHost();const ancestors=(0,react.useContext)(FactoryAncestryContext);const binding=useScopeBinding();const maybeEpoch=useMaybeIncarnation(binding);const version=(0,react.useSyncExternalStore)(listener=>host.subscribeFactory(name,listener),()=>host.getFactoryVersion(name));const definition=host.factoryOf(name);const nextAncestors=(0,react.useMemo)(()=>new Set(ancestors).add(name),[ancestors,name]);if(definition===void 0)return(0,react_jsx_runtime.jsx)(react_jsx_runtime.Fragment,{children:fallback??null});if(ancestors.has(name))throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`recursive render of factory '${name}'`);for(const localName of Object.keys(selected))if(definition.slots?.[localName]===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`local slot '${localName}' is not declared by factory '${name}'`);const scopeIdentity=definition.scope===`root`?`root`:definition.scope===`session`?binding.key===void 0?`session:absent`:`session:${sessionGenerationKeyOf(binding)}`:`session-maybe:${maybeEpoch}`;const Anchor=definition.inline?`span`:`div`;return(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":definition.module??``,\"data-slot-factory\":name,style:ANCHOR_STYLE,children:(0,react_jsx_runtime.jsx)(FactoryOutletBody,{name,definition,inputProps,selected,caller,binding,maybeEpoch,nextAncestors,anchor:Anchor},`${name}:${version}:${scopeIdentity}`)})}function FactoryOutletBody({name,definition,inputProps,selected,caller,binding,maybeEpoch,nextAncestors,anchor}){const host=useHost();return(0,react_jsx_runtime.jsx)(FactoryErrorBoundary,{name,anchor,onEntryError:(0,react.useCallback)(error=>{host.reportFactoryError(name,definition,error)},[definition,host,name]),children:(0,react_jsx_runtime.jsx)(FactoryAncestryContext.Provider,{value:nextAncestors,children:(0,react_jsx_runtime.jsx)(FactoryOccurrence,{definition,inputProps,selected,caller,binding,maybeEpoch})})})}function StrictSessionEntry({slotKey,anchor,crashed,entry,ownerProps,slotInjected,hookContext,hasHookContext,onEntryError,children}){const binding=useScopeBinding();if(binding.key===void 0)throw new SlotAssemblyError(`strict session slot '${slotKey}' rendered without a scope binding`);const scopedBinding=binding;return(0,react_jsx_runtime.jsx)(SlotErrorBoundary,{slotKey,anchor,crashed,onEntryError,children:(0,react_jsx_runtime.jsx)(SessionEntry,{entry,ownerProps,binding:scopedBinding,slotKey,slotInjected,hookContext,hasHookContext,children})},sessionGenerationKeyOf(scopedBinding))}const renderHocContent=(_owner,children)=>children;function useHocEntryError(host,slotKey,entry){return(0,react.useCallback)(error=>{host.reportEntryError(slotKey,entry,error,{abdicate:false})},[entry,host,slotKey])}function hocLayer(host,slotKey,spec,entry,renderInner){const Anchor=spec.inline===true?`span`:`div`;const slotInjected=cachedSlotInject(spec.inject);const forwardChildren=(owner,children)=>(0,react_jsx_runtime.jsx)(HocContentBoundary,{children:renderInner(owner,children)});let Layer;switch(spec.scope){case`session`:Layer=({owner,children})=>{const inner=forwardChildren(owner,children);return(0,react_jsx_runtime.jsx)(StrictSessionEntry,{slotKey,anchor:Anchor,crashed:inner,onEntryError:useHocEntryError(host,slotKey,entry),entry,ownerProps:owner,slotInjected,hookContext:void 0,hasHookContext:false,children:inner})};break;case`session-maybe`:Layer=({owner,children})=>{const inner=forwardChildren(owner,children);return(0,react_jsx_runtime.jsx)(SlotErrorBoundary,{slotKey,anchor:Anchor,crashed:inner,onEntryError:useHocEntryError(host,slotKey,entry),children:(0,react_jsx_runtime.jsx)(SessionMaybeEntry,{entry,ownerProps:owner,slotKey,slotInjected,hookContext:void 0,hasHookContext:false,children:inner})})};break;case`root`:Layer=({owner,children})=>{const inner=forwardChildren(owner,children);return(0,react_jsx_runtime.jsx)(SlotErrorBoundary,{slotKey,anchor:Anchor,crashed:inner,onEntryError:useHocEntryError(host,slotKey,entry),children:(0,react_jsx_runtime.jsx)(RootEntry,{entry,ownerProps:owner,slotKey,slotInjected,hookContext:void 0,hasHookContext:false,children:inner})})};break}return Layer}function hocLayersFor(winners,entryKey){const exactIds=new Set;if(entryKey!==void 0){for(const entry of winners)if(entry.options.key===entryKey)exactIds.add(entry.options.id)}return winners.filter(entry=>entry.options.key===void 0?!exactIds.has(entry.options.id):entry.options.key===entryKey).sort((a,b)=>(a.options.order??0)-(b.options.order??0))}function composeHocLayers(host,slotKey,spec,layers){const Anchor=spec.inline?`span`:`div`;return layers.reduceRight((renderInner,entry,index)=>{const Layer=hocLayer(host,slotKey,spec,entry,renderInner);return(owner,children)=>{const body=(0,react_jsx_runtime.jsx)(Layer,{owner,children});return index===0?body:(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":entry.module??``,\"data-slot-children\":slotKey,style:ANCHOR_STYLE,children:body})}},renderHocContent)}const hocChains=new WeakMap;function sameLayers(a,b){return a.length===b.length&&a.every((entry,index)=>entry===b[index])}function hocChainFor(host,slotKey,spec,entryKey){let bySpec=hocChains.get(host);if(bySpec===void 0){bySpec=new WeakMap;hocChains.set(host,bySpec)}let bySlot=bySpec.get(spec);if(bySlot===void 0){bySlot=new Map;bySpec.set(spec,bySlot)}let chains=bySlot.get(slotKey);if(chains===void 0){chains=new Map;bySlot.set(slotKey,chains)}const version=host.getVersion(slotKey);const cached=chains.get(entryKey);if(cached!==void 0&&cached.version===version)return cached;const layers=hocLayersFor(host.entriesOfSlot(slotKey),entryKey);if(cached!==void 0&&sameLayers(cached.layers,layers)){cached.version=version;return cached}const chain={version,layers,render:layers.length===0?renderHocContent:composeHocLayers(host,slotKey,spec,layers)};chains.set(entryKey,chain);return chain}function HocOutlet({ownerProps,renderLayers,children}){if(renderLayers===renderHocContent)return children;return(0,react_jsx_runtime.jsx)(HocOutletBoundary,{children:renderLayers(ownerProps,children)})}const ANCHOR_STYLE={display:`contents`};function SlotOutlet({slotKey,ownerProps,opts,declaredInline,moduleName}){const host=useHost();(0,react.useSyncExternalStore)(fn=>host.subscribe(slotKey,fn),()=>host.getVersion(slotKey));useLocaleRevision(host.locale);const scopeBinding=useScopeBinding();const spec=host.specOf(slotKey);if(spec===void 0)return(0,react_jsx_runtime.jsx)(declaredInline?`span`:`div`,{\"data-slot\":slotKey,style:ANCHOR_STYLE});return renderOutletContent(host,slotKey,ownerProps,opts,scopeBinding,spec,moduleName)}function renderOutletContent(host,slotKey,ownerProps,opts,scopeBinding,spec,moduleName){const Anchor=spec.inline===true?`span`:`div`;const outlet=(content,rootModule)=>(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":rootModule,\"data-slot\":slotKey,style:ANCHOR_STYLE,children:content});if(spec.kind===`chain`&&opts?.fallbackOnly===true)return outlet(renderChainResult(slotKey,null,opts,Anchor,moduleName),moduleName);if(spec.scope===`session`&&scopeBinding.key===void 0)throw new SlotAssemblyError(`strict session slot '${slotKey}' rendered without a scope binding`);if(spec.kind===`hoc`){const{render,layers}=hocChainFor(host,slotKey,spec,opts?.entryKey);const outer=layers[0];return outlet((0,react_jsx_runtime.jsx)(HocOutlet,{ownerProps,renderLayers:render,children:outer===void 0?opts?.children:(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":moduleName,\"data-slot-children\":slotKey,style:ANCHOR_STYLE,children:opts?.children})}),outer===void 0?moduleName:outer.module??``)}const entries=host.entriesOf(slotKey);const slotInjected=cachedSlotInject(spec.inject);const guarded=(entry,key,owner=ownerProps)=>(0,react_jsx_runtime.jsx)(GuardedEntry,{slotKey,anchor:Anchor,entry,owner,slotInjected,hasHookContext:opts!==void 0&&Object.hasOwn(opts,`hookContext`),hookContext:opts?.hookContext,abdicate:spec.kind!==`chain`,scope:spec.scope},key);const deadCell=()=>outlet((0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":``,\"data-slot-error\":slotKey}));if(spec.kind===`single`){const entry=host.entriesOfSlot(slotKey)[0];if(!entry)return entries.length>0?deadCell():outlet(opts?.fallback,moduleName);return outlet(guarded(entry,entryKeyOf(entry)),entry.module??``)}if(spec.kind===`keyed`){const entry=host.entriesOfSlot(slotKey).find(e=>e.options.key===opts?.entryKey);if(!entry)return entries.some(e=>e.options.key===opts?.entryKey)?deadCell():outlet(opts?.fallback,moduleName);return outlet(guarded(entry,entryKeyOf(entry)),entry.module??``)}if(spec.kind===`chain`){let elected=null;let electedModule=moduleName;for(const entry of entries){let matched;try{matched=entry.select(ownerProps)}catch(error){console.error(`chain selector crashed in '${slotKey}' (${entry.registrant??`unknown registrant`}), treating as declined:`,error);continue}if(matched!==null){electedModule=entry.module??``;elected=guarded(entry,entryKeyOf(entry),{...ownerProps,matched});break}}return outlet(renderChainResult(slotKey,elected,opts,Anchor,moduleName),electedModule)}const rows=host.entriesOfSlot(slotKey).map(entry=>({entry,id:entry.options.id,order:entry.options.order??0}));const rowIds=new Set(rows.map(row=>row.id));for(const entry of entries){if(rowIds.has(entry.options.id))continue;rowIds.add(entry.options.id);rows.push({entry:void 0,id:entry.options.id,order:entry.options.order??0})}let list=[...rows].sort((a,b)=>a.order-b.order);if(opts?.only!==void 0)list=list.filter(item=>item.id===opts.only);if(list.length===0)return outlet(opts?.fallback,moduleName);return outlet((0,react_jsx_runtime.jsx)(react_jsx_runtime.Fragment,{children:list.map((item,i)=>item.entry!==void 0?(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":item.entry.module??``,\"data-slot-item\":``,style:ANCHOR_STYLE,children:guarded(item.entry)},`e${entryKeyOf(item.entry)}`):(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":``,\"data-slot-error\":slotKey},`x${item.id??i}`))}))}function GuardedEntry({slotKey,anchor,entry,owner,slotInjected,hookContext,hasHookContext,abdicate,scope}){const host=useHost();const onEntryError=(0,react.useCallback)(error=>{host.reportEntryError(slotKey,entry,error,{abdicate})},[abdicate,entry,host,slotKey]);if(scope===`session`)return(0,react_jsx_runtime.jsx)(StrictSessionEntry,{slotKey,anchor,entry,ownerProps:owner,slotInjected,hookContext,hasHookContext,onEntryError});return(0,react_jsx_runtime.jsx)(SlotErrorBoundary,{slotKey,anchor,onEntryError,children:scope===`session-maybe`?(0,react_jsx_runtime.jsx)(SessionMaybeEntry,{entry,ownerProps:owner,slotKey,slotInjected,hookContext,hasHookContext}):(0,react_jsx_runtime.jsx)(RootEntry,{entry,ownerProps:owner,slotKey,slotInjected,hookContext,hasHookContext})})}function renderChainResult(slotKey,elected,opts,Anchor,moduleName){if(!opts?.overlay)return elected??(0,react_jsx_runtime.jsx)(react_jsx_runtime.Fragment,{children:opts?.fallback??null});return(0,react_jsx_runtime.jsxs)(react_jsx_runtime.Fragment,{children:[(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":moduleName,\"data-chain-overlay-fallback\":slotKey,style:{display:elected===null?`contents`:`none`},children:opts.fallback??null}),elected]})}function RootOutlet({ownerProps}){const host=useHost();(0,react.useSyncExternalStore)(fn=>host.subscribe(`root`,fn),()=>host.getVersion(`root`));useLocaleRevision(host.locale);const entry=host.entriesOfSlot(`root`)[0];if(!entry){if(host.entriesOf(`root`).length>0)return(0,react_jsx_runtime.jsx)(`div`,{\"data-plugin\":``,\"data-slot-error\":`root`});throw new SlotAssemblyError(`renderSlot('root') before any 'root' registration (boot order)`)}return(0,react_jsx_runtime.jsx)(`div`,{\"data-plugin\":entry.module??``,\"data-slot\":`root`,style:ANCHOR_STYLE,children:(0,react_jsx_runtime.jsx)(RootEntryOutlet,{entry,ownerProps},entryKeyOf(entry))})}function RootEntryOutlet({entry,ownerProps}){const host=useHost();return(0,react_jsx_runtime.jsx)(SlotErrorBoundary,{slotKey:`root`,onEntryError:(0,react.useCallback)(error=>{host.reportEntryError(`root`,entry,error,{abdicate:true})},[entry,host]),children:(0,react_jsx_runtime.jsx)(RootEntry,{entry,ownerProps,slotKey:`root`,slotInjected:EMPTY_SLOT_INJECT,hookContext:void 0,hasHookContext:false})})}function createSlotRenderer(){return{renderRoot(host,ownerProps){return(0,react_jsx_runtime.jsx)(HostContext.Provider,{value:host,children:(0,react_jsx_runtime.jsx)(RootStandardProvider,{children:(0,react_jsx_runtime.jsx)(ScopeProvider,{scope:`session-maybe`,children:(0,react_jsx_runtime.jsx)(RootOutlet,{ownerProps})})})})}}}const ROOT_INSTANCE_KEY=`root`;function entryName(ctx){let fiber=ctx.fiber;for(;;){if(fiber.entry!==void 0)return fiber.entry.options.name.replace(/^((?:@[^/]+\\/)?[^@/]+)\\/client$/,`$1`);const parent=fiber.parent.fiber;if(parent===fiber)return void 0;fiber=parent}}var SlotRegistry=class extends _deepseek_ai_cordis.Service{_core=new _deepseek_ai_dsh_client_ui_slots_client.SlotCore;_stores=new Map;_factoryStores=new Map;_storeScopeOwners=new Map;_renderer;_locale;_host;_rootContributions=[];_rootListeners=new Set;_rootBinding={key:void 0,hooks:{},keyedHooks:{},props:{}};_rootSource={getSnapshot:()=>this._rootBinding,subscribe:listener=>{this._rootListeners.add(listener);return()=>{this._rootListeners.delete(listener)}}};_scopes=new Map;_scopeRevision=0;_scopeListeners=new Set;_scopeRevisionSource={getSnapshot:()=>this._scopeRevision,subscribe:listener=>{this._scopeListeners.add(listener);return()=>{this._scopeListeners.delete(listener)}}};constructor(ctx){super(ctx,`slots`);this._core.onMutate(key=>{ctx.emit(`slots/changed`,key)})}inject(key,callback){const ctx=this.ctx;const disposeController=ctx.effect(()=>{let active;let activeEpoch;let stopped=false;let unsubscribe=()=>{};const stop=()=>{if(stopped)return;stopped=true;unsubscribe();const dispose=active;active=void 0;activeEpoch=void 0;dispose?.()};const reconcile=()=>{if(stopped)return;const spec=this._core.specDynamic(key);const epoch=this._core.declarationEpoch(key);if(active!==void 0&&activeEpoch===epoch)return;const dispose=active;active=void 0;activeEpoch=void 0;dispose?.();if(spec===void 0)return;const disposeEffect=ctx.effect(callback,`slots.inject(${JSON.stringify(key)}): declaration`);active=()=>{disposeEffect()};activeEpoch=epoch};const changed=()=>{try{reconcile()}catch(error){if(_deepseek_ai_cordis.FiberError.is(error))switch(error.code){case`NOT_LIVE`:case`DISPOSED`:stop();return}stop();const failure=error instanceof Error?error:new Error(String(error));queueMicrotask(()=>{throw failure})}};unsubscribe=this._core.subscribeDeclaration(key,changed);try{reconcile()}catch(error){stop();throw error}return stop},`slots.inject(${JSON.stringify(key)})`);return()=>{disposeController()}}install(renderer){if(this._renderer!==void 0)throw new Error(`slot renderer already installed (install() is boot-once)`);this.ctx.effect(()=>{this._renderer=renderer;return()=>{if(this._renderer===renderer)this._renderer=void 0}},`slots.install()`)}installLocale(face){if(this._locale!==void 0)throw new Error(`locale face already installed (installLocale() is boot-once)`);this.ctx.effect(()=>{this._locale=face;return()=>{if(this._locale===face)this._locale=void 0}},`slots.installLocale()`)}provideRoot(contribution){const dispose=this.ctx.effect(()=>{this._rootContributions.push(contribution);try{this.rebuildRootBinding()}catch(error){this._rootContributions.pop();throw error}return()=>{const index=this._rootContributions.indexOf(contribution);if(index===-1)return;this._rootContributions.splice(index,1);this.rebuildRootBinding()}},`slots.provideRoot()`);return()=>{dispose()}}installScope(scope,adapter){if(this._scopes.has(scope))throw new Error(`slot scope '${scope}' already has an adapter`);this.ctx.effect(()=>{this._scopes.set(scope,adapter);this.publishScopeRevision();return()=>{if(this._scopes.get(scope)===adapter){this._scopes.delete(scope);this.publishScopeRevision()}}},`slots.installScope(${JSON.stringify(scope)})`)}bindStoreScope(binding){const current=this._storeScopeOwners.get(binding.key);if(current===binding.ctx)return;if(current!==void 0)this.releaseStoreScope(binding.key);this._storeScopeOwners.set(binding.key,binding.ctx);binding.ctx.effect(()=>()=>{if(this._storeScopeOwners.get(binding.key)!==binding.ctx)return;this._storeScopeOwners.delete(binding.key);this.releaseStoreScope(binding.key)},`slots: store scope ${binding.key}`)}renderSlot(key,owner){if(key!==`root`)throw new Error(`ctx-level renderSlot only renders 'root' (got \"${key}\"); child slots render through the component props face`);if(this._renderer===void 0)throw new Error(`slot renderer not installed — boot must call ctx.slots.install(createSlotRenderer()) before rendering 'root'`);if(this._core.entries(`root`).length===0)throw new Error(`'root' has no registration — a layout entry must register into 'root' before the shell renders it`);return this._renderer.renderRoot(this.hostFace(),owner)}entries(key){return this._core.entries(key)}entriesOfSlot(key){return this._core.entriesOfSlot(key)}snapshot(root){return this._core.snapshot(root)}onEntryError(fn){return this._core.onEntryError(fn)}spec(key){return this._core.spec(key)}subscribe(key,fn){return this._core.subscribe(key,fn)}getVersion(key){return this._core.getVersion(key)}_register(options,component){const store=typeof options.store===`function`?options.store():options.store;const registrant=options.registrant??this.ctx.fiber?.name;const erased={...options,...store!==void 0?{store}:{},...registrant!==void 0?{registrant}:{},module:entryName(this.ctx)};const dispose=this._core.register(erased,component);if(store!==void 0){const scope=this._core.specDynamic(options.name).scope;this._acquire(store,scope)}let disposed=false;return()=>{if(disposed)return;disposed=true;dispose();if(store!==void 0)this._release(store)}}_registerFactory(options,component){const registrant=this.ctx.fiber?.name;const erased={...options,...registrant===void 0?{}:{registrant},module:entryName(this.ctx)};const dispose=this._core.registerFactory(erased,component);const definition=this._core.factory(options.name);if(definition===void 0)throw new Error(`slot factory \"${options.name}\" disappeared during registration`);if(definition.store!==void 0&&typeof definition.store!==`function`)this._acquire(definition.store,definition.scope);else if(typeof definition.store===`function`)this._factoryStores.set(definition,{occurrences:new WeakMap,mounted:new Map});let disposed=false;return()=>{if(disposed)return;disposed=true;dispose();this._factoryStores.delete(definition);if(definition.store!==void 0&&typeof definition.store!==`function`)this._release(definition.store)}}hostFace(){if(this._host!==void 0)return this._host;const service=this;this._host={subscribe:(key,fn)=>this._core.subscribe(key,fn),getVersion:key=>this._core.getVersion(key),entriesOf:key=>this._core.entries(key),entriesOfSlot:key=>this._core.entriesOfSlot(key),reportEntryError:(key,entry,error,info)=>{this._core.reportEntryError(key,entry,error,info)},reportFactoryError:(name,registration,error)=>{this._core.reportFactoryError(name,registration,error)},specOf:key=>this._core.specDynamic(key),isLive:entry=>this._core.isLive(entry),storeOf:(entry,scopeBinding)=>entry.store===void 0?void 0:this.resolveStore(entry.store,scopeBinding),factoryStoreOf:(definition,scopeBinding,occurrence)=>this.resolveFactoryStore(definition,scopeBinding,occurrence),retainFactoryOccurrence:(definition,occurrence)=>this.retainFactoryOccurrence(definition,occurrence),subscribeFactory:(name,fn)=>this._core.subscribeFactory(name,fn),getFactoryVersion:name=>this._core.factoryVersion(name),factoryOf:name=>this._core.factory(name),isFactoryLive:definition=>this._core.isFactoryLive(definition),root:this._rootSource,scopeRevision:this._scopeRevisionSource,scope:scope=>service._scopes.get(scope===`session-maybe`?`session`:scope),get locale(){return service._locale}};return this._host}rebuildRootBinding(){const hooks={};const keyedHooks={};const props={};const finalProps=new Set;for(const contribution of this._rootContributions){copyUnique(`hook`,hooks,contribution.hooks,finalProps,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName);copyUnique(`keyed hook`,keyedHooks,contribution.keyedHooks,finalProps,_deepseek_ai_dsh_client_ui_slots_client.standardHookPropName);copyUnique(`prop`,props,contribution.props,finalProps,name=>name)}this._rootBinding={key:void 0,hooks,keyedHooks,props};for(const listener of[...this._rootListeners])try{listener()}catch(error){console.error(`root standard-source subscriber failed:`,error)}}publishScopeRevision(){this._scopeRevision+=1;for(const listener of[...this._scopeListeners])try{listener()}catch(error){console.error(`scope-adapter subscriber failed:`,error)}}resolveStore(handle,scopeBinding){const record=this._stores.get(handle);if(record===void 0)throw new Error(`store handle is not registered (entry unloaded, or the handle never went through register)`);let key;if(record.scope===`root`)key=ROOT_INSTANCE_KEY;else{if(scopeBinding===void 0)throw new Error(`${record.scope} store resolution requires a session id`);key=scopeBinding.key;this.bindStoreScope(scopeBinding)}let instance=record.instances.get(key);if(instance===void 0){instance=record.scope===`root`?handle.create():handle.create(key);record.instances.set(key,instance)}return instance}resolveFactoryStore(definition,scopeBinding,occurrence){if(!this._core.isFactoryLive(definition))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`slot factory \"${definition.name}\" is not registered`);const declaration=definition.store;if(declaration===void 0)return void 0;if(typeof declaration!==`function`)return this.resolveStore(declaration,scopeBinding);const axis=this._factoryStores.get(definition);const scopeKey=definition.scope===`root`?ROOT_INSTANCE_KEY:requireScopeKey(definition,scopeBinding);if(scopeBinding!==void 0&&definition.scope!==`root`)this.bindStoreScope(scopeBinding);let record=axis.occurrences.get(occurrence);if(record===void 0){const handle=declaration();if(handle.spec.persist!==void 0)throw new SlotAssemblyError(`exclusive store for factory \"${definition.name}\" cannot declare persistence`);record={handle,instances:new Map,retainers:0};axis.occurrences.set(occurrence,record)}const existing=record.instances.get(scopeKey);if(existing!==void 0)return existing;const instance=definition.scope===`root`||scopeBinding===void 0?record.handle.create():record.handle.create(scopeBinding.key);record.instances.set(scopeKey,instance);return instance}retainFactoryOccurrence(definition,occurrence){if(!this._core.isFactoryLive(definition))return()=>{};if(typeof definition.store!==`function`)return()=>{};const axis=this._factoryStores.get(definition);const record=axis.occurrences.get(occurrence);record.retainers+=1;axis.mounted.set(occurrence,record);let released=false;return()=>{if(released)return;released=true;record.retainers-=1;if(record.retainers!==0)return;axis.mounted.delete(occurrence)}}releaseStoreScope(key){for(const record of this._stores.values()){if(record.scope===`root`)continue;record.instances.delete(key)}for(const axis of this._factoryStores.values())for(const record of axis.mounted.values())record.instances.delete(key)}_acquire(handle,scope){const record=this._stores.get(handle);if(record===void 0){this._stores.set(handle,{scope,refs:1,instances:new Map});return}record.refs+=1}_release(handle){const record=this._stores.get(handle);if(record===void 0)return;record.refs-=1;if(record.refs!==0)return;this._stores.delete(handle)}};function copyUnique(kind,target,values,finalProps,propNameOf){if(values===void 0)return;for(const[name,value]of Object.entries(values)){const propName=propNameOf(name);if(finalProps.has(propName))throw new Error(`duplicate root standard ${kind} '${name}' at prop '${propName}'`);finalProps.add(propName);target[name]=value}}SlotRegistry.prototype.register=function register(rawOptions,component){const options=rawOptions;return this.ctx.effect(()=>this[`_register`](options,component),`slots.register()`)};SlotRegistry.prototype.registerFactory=function registerFactory(rawOptions,component){const options=rawOptions;return this.ctx.effect(()=>this[`_registerFactory`](options,component),`slots.registerFactory()`)};function requireScopeKey(definition,binding){if(binding===void 0)throw new Error(`${definition.scope} factory store resolution requires a session id`);return binding.key}function buildRenderApp(deps){const{ctx}=deps;return()=>ctx.slots.renderSlot(`root`,{})}function useKeyDown(doc,handler,capture){(0,react.useLayoutEffect)(()=>{if(!handler)return;const listen=event=>{handler(event)};doc.addEventListener(`keydown`,listen,capture);return()=>{doc.removeEventListener(`keydown`,listen,capture)}},[capture,doc,handler])}function createDocumentPortal(doc){return function DocumentPortal({children,onKeyDown,onKeyDownCapture}){const[layer]=(0,react.useState)(()=>{const wrapper=doc.createElement(`div`);wrapper.setAttribute(`data-document-portal`,``);wrapper.style.display=`contents`;return wrapper});useKeyDown(doc,onKeyDownCapture,true);useKeyDown(doc,onKeyDown,false);const anchor=source=>{if(source===null)return;const owner=source.closest(`[data-plugin]`)?.getAttribute(`data-plugin`)??null;if(owner===null)layer.removeAttribute(`data-plugin`);else layer.setAttribute(`data-plugin`,owner);if(!layer.isConnected)doc.body.append(layer)};(0,react.useLayoutEffect)(()=>{if(!layer.isConnected)doc.body.append(layer);return()=>{layer.remove()}},[layer]);return(0,react_jsx_runtime.jsxs)(react_jsx_runtime.Fragment,{children:[(0,react_jsx_runtime.jsx)(`template`,{ref:anchor}),(0,react_dom.createPortal)(children,layer)]})}}const wholeViewport=viewport=>viewport;function bindDocumentViewport(page){const useSelection=bindSnapshotSelector(documentViewport(page));return function useDocumentViewport(){return useSelection(wholeViewport)}}function documentViewport(page){let snapshot;return{getSnapshot(){const{clientWidth:width,clientHeight:height}=page.documentElement;if(snapshot?.width!==width||snapshot.height!==height)snapshot={width,height};return snapshot},subscribe(listener){const view=page.defaultView;view?.addEventListener(`resize`,listener);return()=>{view?.removeEventListener(`resize`,listener)}}}}var RootErrorCapture=class{captured;options={onUncaughtError:error=>{if(this.captured===void 0)globalThis.reportError(error);else this.captured.push(error)}};run(operation){const outer=this.captured;const captured=[];this.captured=captured;try{const result=operation();if(captured.length===0)return result}catch(error){captured.unshift(error)}finally{this.captured=outer}throw captured.length===1?captured[0]:new AggregateError(captured,`renderer: React root operation failed`)}};function cssString(value){let result=`\"`;for(const character of value.toWellFormed()){const code=character.charCodeAt(0);if(code===0)result+=`�`;else if(code<32||code===127)result+=`\\\\${code.toString(16)} `;else if(character===`\"`||character===`\\\\`)result+=`\\\\${character}`;else result+=character}return`${result}\"`}function scopeStylesheet(doc,owner,css){const view=doc.defaultView;if(!view?.CSSScopeRule)throw new Error(`style scoping requires CSS @scope support in this document`);if(/@(?:import|namespace|[a-z]*\\\\)/i.test(css)){const inert=doc.implementation.createHTMLDocument(``);const style=inert.createElement(`style`);style.textContent=css;inert.head.append(style);if(!style.sheet)throw new Error(`cannot check this stylesheet for top-level @import or @namespace rules`);const{CSSImportRule,CSSNamespaceRule}=inert.defaultView??view;for(const rule of style.sheet.cssRules)if(rule instanceof CSSImportRule||rule instanceof CSSNamespaceRule)throw new Error(`@import and @namespace need the top level; compile them out before opting into style scoping`)}const own=`[data-plugin=${cssString(owner)}]`;const scopedCss=`@scope (${own}) to ([data-plugin]:not(${own})) {\\n${css}\\n}`;const probe=new view.CSSStyleSheet;probe.insertRule(scopedCss);if(!(probe.cssRules[0]instanceof view.CSSScopeRule))throw new Error(`this document did not parse the stylesheet as a CSS @scope rule`);return scopedCss}const styleKey=(owner,path)=>`${owner}\\0${path}`;const NO_STYLES=new Map;var DocumentStyles=class{container;modules;records=new Map;produced=new WeakMap;conflicts=new Set;unsubscribe;mounted=false;disposed=false;constructor(container,modules){this.container=container;this.modules=modules}mount(){if(this.disposed)throw new Error(`renderer: document styles are disposed`);if(this.mounted)throw new Error(`renderer: document styles are already mounted`);this.mounted=true;try{this.unsubscribe=this.modules.subscribeModules(()=>{if(!this.disposed)this.refresh()});this.refresh()}catch(error){this.dispose();throw error}}dispose(){if(this.disposed)return;this.disposed=true;try{this.unsubscribe?.()}finally{for(const record of this.records.values())record.element.remove();this.records.clear()}}stylesOf(record){if(record.meta===void 0)return NO_STYLES;const cached=this.produced.get(record);if(cached!==void 0)return cached;const styles=new Map;this.produced.set(record,styles);let stylesheets;try{stylesheets=record.meta().stylesheets??{}}catch(error){console.error(`module styles: metadata of ${JSON.stringify(record.id)} failed; its styles are not installed`,error);return styles}for(const[path,descriptor]of Object.entries(stylesheets))try{const css=descriptor.text({asset:reference=>this.modules.resolveAsset(reference)});styles.set(path,record.isolation.style?scopeStylesheet(this.container.ownerDocument,record.ownerId,css):css)}catch(error){console.error(`module styles: ${JSON.stringify(path)} of ${JSON.stringify(record.id)} failed and is not installed`,error)}return styles}collectStyles(){const byId=new Map;const groups=new Map;for(const record of this.modules.activeRecords()){if(!byId.has(record.id))byId.set(record.id,record);const group=groups.get(record.ownerId);if(group===void 0)groups.set(record.ownerId,[record]);else if(record.id===record.ownerId)group.unshift(record);else group.push(record)}const requested=new Map;const providers=new Map;const conflicting=new Set;const visited=new Set;const visit=ownerId=>{if(visited.has(ownerId))return;visited.add(ownerId);const records=groups.get(ownerId)??[];for(const record of records)for(const specifier of record.edges){if(specifier.startsWith(`./`))continue;const dependency=byId.get(specifier)??byId.get(specifier.replace(/\\/client$/,``));if(dependency!==void 0)visit(dependency.ownerId)}for(const record of records)for(const[path,css]of this.stylesOf(record)){const key=styleKey(record.ownerId,path);const previous=requested.get(key);if(previous===void 0){requested.set(key,{owner:record.ownerId,path,css});providers.set(key,record.id);continue}if(previous.css===css)continue;conflicting.add(key);let rejected=record.id;if(this.records.get(key)?.css===css){rejected=providers.get(key)??rejected;previous.css=css;providers.set(key,record.id)}if(!this.conflicts.has(key)){this.conflicts.add(key);console.error(`module styles: ${JSON.stringify(path)} of ${JSON.stringify(rejected)} is not installed; another module of ${JSON.stringify(record.ownerId)} provides different CSS for the same path`)}}};for(const ownerId of[...groups.keys()].sort())visit(ownerId);for(const key of this.conflicts)if(!conflicting.has(key))this.conflicts.delete(key);return requested}refresh(){const requested=this.collectStyles();for(const[key,record]of this.records){if(requested.has(key))continue;record.element.remove();this.records.delete(key)}const elements=[];for(const[key,{owner,path,css}]of requested){let record=this.records.get(key);if(record===void 0){const element=this.container.ownerDocument.createElement(`style`);element.setAttribute(`data-plugin`,owner);element.setAttribute(`data-path`,path);element.textContent=css;record={element,css};this.records.set(key,record)}else if(record.css!==css){record.element.textContent=css;record.css=css}elements.push(record.element)}const owned=new Set(elements);const ordered=[...this.container.childNodes].filter(node=>owned.has(node));for(const[index,element]of elements.entries()){if(ordered[index]===element)continue;const anchor=ordered[index]??ordered.at(-1)?.nextSibling??null;this.container.insertBefore(element,anchor);const previous=ordered.indexOf(element);if(previous!==-1)ordered.splice(previous,1);ordered.splice(index,0,element)}}};function BootHandoff(props){const[ready,setReady]=(0,react.useState)(false);(0,react.useLayoutEffect)(()=>{setReady(true)},[]);if(ready)return props.app();return(0,react.createElement)(`div`,{className:props.boot.className,\"data-dsh-boot\":``,dangerouslySetInnerHTML:{__html:props.boot.html}})}function mountApp(container,app,errors){const boot=container.querySelector(`:scope > [data-dsh-boot]`);if(boot!==null)return(0,react_dom_client.hydrateRoot)(container,(0,react.createElement)(BootHandoff,{app,boot:{className:boot.className,html:boot.innerHTML}}),errors.options);const root=(0,react_dom_client.createRoot)(container,errors.options);try{errors.run(()=>{(0,react_dom.flushSync)(()=>{root.render(app())})});return root}catch(error){try{errors.run(()=>{root.unmount()})}catch(cleanupError){throw new AggregateError([error,cleanupError],`renderer: render and root cleanup failed`,{cause:error})}throw error}}var UiRenderer=class{ctx;current;disposed=false;constructor(ctx){this.ctx=ctx}mount(container){if(this.disposed)throw new Error(`renderer: cannot mount a disposed renderer`);if(this.current!==void 0)throw new Error(`renderer: application is already mounted`);const page=container.ownerDocument;const mounted={styles:new DocumentStyles(page.head,this.ctx.modules),errors:new RootErrorCapture};this.current=mounted;try{mounted.styles.mount();const Portal=createDocumentPortal(page);mounted.releaseDocumentProps=this.ctx.slots.provideRoot({props:{useDocumentPortal:()=>Portal,useDocumentViewport:bindDocumentViewport(page)}});const root=mountApp(container,buildRenderApp({ctx:this.ctx}),mounted.errors);if(this.current!==mounted){mounted.errors.run(()=>{root.unmount()});throw new Error(`renderer: disposed during application mount`)}mounted.root=root}catch(error){try{this.unmount(mounted)}catch(cleanupError){throw new AggregateError([error,cleanupError],`renderer: mount and cleanup failed`,{cause:error})}throw error}return()=>{this.unmount(mounted)}}dispose(){if(this.disposed)return;this.disposed=true;if(this.current!==void 0)this.unmount(this.current)}unmount(mounted){if(this.current!==mounted||mounted.releasing)return;mounted.releasing=true;const failures=[];try{const root=mounted.root;if(root!==void 0)mounted.errors.run(()=>{root.unmount()})}catch(error){failures.push(error)}try{try{mounted.releaseDocumentProps?.()}finally{mounted.styles.dispose()}}catch(error){failures.push(error)}finally{this.current=void 0}if(failures.length>0)throw new AggregateError(failures,`renderer: unmount cleanup failed`)}};const inject=[`modules`];function apply(ctx){new SlotRegistry(ctx).install(createSlotRenderer());const renderer=new UiRenderer(ctx);ctx.effect(function*(){yield ctx.effect(()=>()=>{renderer.dispose()},`ui-renderer: application lifetime`);yield ctx.reflect.provide(`uiRenderer`,renderer)},`ui-renderer: service lifetime`)}exports.SlotRegistry=SlotRegistry;exports.apply=apply;exports.inject=inject;return module.exports}", False, True, value_29, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "factory", value_30, True)
        value_32 = local_t2p_l127_ca7e0756c7_16
        value_33 = value_32
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l128_3a025aedb1_35 = _Cell(value_35)
        value_37 = local_t2p_l128_3a025aedb1_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_38, True)
        value_40 = value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_generator_5714_5725_5_aba25b681c = False
def fn_resource_0_mjs_t2p_generator_5714_5725_5_aba25b681c(state, local_t2p_l1437_9a268fad33_0, local_t2p_l1438_abc0c0ef06_1, local_t2p_l1439_1cd52adf1f_2, local_t2p_l1440_c582685831_3, local_t2p_l1441_1104785d51_4, local_t2p_l1442_929abd217e_5, local_t2p_l1443_15e02f24ea_6, local_t2p_l1444_54e75e0d24_7, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_generator_5714_5725_5_aba25b681c"
    if not _by_value:
        local_t2p_l1437_9a268fad33_0 = local_t2p_l1437_9a268fad33_0._value if not local_t2p_l1437_9a268fad33_0._state else local_t2p_l1437_9a268fad33_0.get()
        local_t2p_l1438_abc0c0ef06_1 = local_t2p_l1438_abc0c0ef06_1._value if not local_t2p_l1438_abc0c0ef06_1._state else local_t2p_l1438_abc0c0ef06_1.get()
        local_t2p_l1439_1cd52adf1f_2 = local_t2p_l1439_1cd52adf1f_2._value if not local_t2p_l1439_1cd52adf1f_2._state else local_t2p_l1439_1cd52adf1f_2.get()
        local_t2p_l1440_c582685831_3 = local_t2p_l1440_c582685831_3._value if not local_t2p_l1440_c582685831_3._state else local_t2p_l1440_c582685831_3.get()
        local_t2p_l1441_1104785d51_4 = local_t2p_l1441_1104785d51_4._value if not local_t2p_l1441_1104785d51_4._state else local_t2p_l1441_1104785d51_4.get()
        local_t2p_l1442_929abd217e_5 = local_t2p_l1442_929abd217e_5._value if not local_t2p_l1442_929abd217e_5._state else local_t2p_l1442_929abd217e_5.get()
        local_t2p_l1443_15e02f24ea_6 = local_t2p_l1443_15e02f24ea_6._value if not local_t2p_l1443_15e02f24ea_6._state else local_t2p_l1443_15e02f24ea_6.get()
        local_t2p_l1444_54e75e0d24_7 = local_t2p_l1444_54e75e0d24_7._value if not local_t2p_l1444_54e75e0d24_7._state else local_t2p_l1444_54e75e0d24_7.get()
    global _linked_fn_resource_0_mjs_t2p_generator_5714_5725_5_aba25b681c, unit_a28d0c353178, unit_c5357663256e
    if not _linked_fn_resource_0_mjs_t2p_generator_5714_5725_5_aba25b681c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_cb as unit_c5357663256e
        _linked_fn_resource_0_mjs_t2p_generator_5714_5725_5_aba25b681c = True
    try:
        value_9 = local_t2p_l1444_54e75e0d24_7
        value_10 = local_t2p_l1437_9a268fad33_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1438_abc0c0ef06_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1439_1cd52adf1f_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1440_c582685831_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1441_1104785d51_4
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1442_929abd217e_5
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l1443_15e02f24ea_6
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7):
                return unit_c5357663256e.fn_resource_0_mjs_t2p_generator_5714_5726_5_00051e5761(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                value_27 = _Cell(value_26)
                value_28 = capture1._value if not capture1._state else capture1.get()
                value_29 = _Cell(value_28)
                value_30 = capture2._value if not capture2._state else capture2.get()
                value_31 = _Cell(value_30)
                value_32 = capture3._value if not capture3._state else capture3.get()
                value_33 = _Cell(value_32)
                value_34 = capture4._value if not capture4._state else capture4.get()
                value_35 = _Cell(value_34)
                value_36 = capture5._value if not capture5._state else capture5.get()
                value_37 = _Cell(value_36)
                value_38 = capture6._value if not capture6._state else capture6.get()
                value_39 = _Cell(value_38)
                return value_24(value_27, value_29, value_31, value_33, value_35, value_37, value_39)
            return _Function(unit_c5357663256e.fn_resource_0_mjs_t2p_generator_5714_5726_5_00051e5761, invoke, clone, state._function_code(unit_c5357663256e.fn_resource_0_mjs_t2p_generator_5714_5726_5_00051e5761), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_40 = value_24(value_11, value_13, value_15, value_17, value_19, value_21, value_23)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_33380____fbcf44887d = False
def fn_resource_0_mjs_t2p_fn_33380____fbcf44887d(state, local_t2p_l3696_7c69511e53_0, local_t2p_l3697_0ed6e7213b_1, local_t2p_l3698_33bfa3e7a8_2, local_t2p_l3699_4656f2df03_3, local_t2p_l3700_01e24e11b6_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_33380____fbcf44887d"
    if not _by_value:
        local_t2p_l3700_01e24e11b6_4 = local_t2p_l3700_01e24e11b6_4._value if not local_t2p_l3700_01e24e11b6_4._state else local_t2p_l3700_01e24e11b6_4.get()
    global _linked_fn_resource_0_mjs_t2p_fn_33380____fbcf44887d, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_resource_0_mjs_t2p_fn_33380____fbcf44887d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_resource_0_mjs_t2p_fn_33380____fbcf44887d = True
    try:
        value_6 = local_t2p_l3700_01e24e11b6_4
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l3701_cec40bec24_14 = value_14
        value_16 = local_t2p_l3701_cec40bec24_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l3700_01e24e11b6_4
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "length", True)
            value_21 = 0.0
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_20, value_22, "Gt", True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_18 = value_25
        else:
            value_26 = local_t2p_l3701_cec40bec24_14
            value_18 = value_26
        value_27 = value_18
        return value_27
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_56171____35957cf56a = False
def fn_resource_0_mjs_t2p_call_56171____35957cf56a(state, local_t2p_l4329_4d69d6f241_0, local_t2p_l4330_20a0f63e1a_1, local_t2p_l4331_935fde7894_2, local_t2p_l4332_0829010def_3, local_t2p_l4333_0d107f8b4b_4, local_t2p_l4334_786f59896d_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_56171____35957cf56a"
    if not _by_value:
        local_t2p_l4329_4d69d6f241_0 = local_t2p_l4329_4d69d6f241_0._value if not local_t2p_l4329_4d69d6f241_0._state else local_t2p_l4329_4d69d6f241_0.get()
        local_t2p_l4330_20a0f63e1a_1 = local_t2p_l4330_20a0f63e1a_1._value if not local_t2p_l4330_20a0f63e1a_1._state else local_t2p_l4330_20a0f63e1a_1.get()
        local_t2p_l4331_935fde7894_2 = local_t2p_l4331_935fde7894_2._value if not local_t2p_l4331_935fde7894_2._state else local_t2p_l4331_935fde7894_2.get()
        local_t2p_l4332_0829010def_3 = local_t2p_l4332_0829010def_3._value if not local_t2p_l4332_0829010def_3._state else local_t2p_l4332_0829010def_3.get()
        local_t2p_l4333_0d107f8b4b_4 = local_t2p_l4333_0d107f8b4b_4._value if not local_t2p_l4333_0d107f8b4b_4._state else local_t2p_l4333_0d107f8b4b_4.get()
        local_t2p_l4334_786f59896d_5 = local_t2p_l4334_786f59896d_5._value if not local_t2p_l4334_786f59896d_5._state else local_t2p_l4334_786f59896d_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_56171____35957cf56a, unit_51fda80c043a, unit_6eca7ed66243
    if not _linked_fn_resource_0_mjs_t2p_call_56171____35957cf56a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8e as unit_6eca7ed66243
        _linked_fn_resource_0_mjs_t2p_call_56171____35957cf56a = True
    try:
        value_7 = local_t2p_l4329_4d69d6f241_0
        value_8 = local_t2p_l4330_20a0f63e1a_1
        value_9 = local_t2p_l4334_786f59896d_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4331_935fde7894_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l4332_0829010def_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l4333_0d107f8b4b_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l4334_786f59896d_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_6eca7ed66243.fn_resource_0_mjs_t2p_fn_56171____84c5370d03(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_method_28174____5126a9d63d = False
def fn_resource_0_mjs_t2p_method_28174____5126a9d63d(state, local_t2p_l6190_675f53c946_0, local_t2p_l6191_89dbb684fc_1, local_t2p_l6192_b66ef28345_2, local_t2p_l6193_5989a5b625_3, local_t2p_l6194_e4ec62d29b_4, local_t2p_l6195_6790356366_5, local_t2p_l6196_0681273044_6, local_t2p_l6197_c1412a0da9_7, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_method_28174____5126a9d63d"
    if not _by_value:
        local_t2p_l6190_675f53c946_0 = local_t2p_l6190_675f53c946_0._value if not local_t2p_l6190_675f53c946_0._state else local_t2p_l6190_675f53c946_0.get()
        local_t2p_l6196_0681273044_6 = local_t2p_l6196_0681273044_6._value if not local_t2p_l6196_0681273044_6._state else local_t2p_l6196_0681273044_6.get()
        local_t2p_l6197_c1412a0da9_7 = local_t2p_l6197_c1412a0da9_7._value if not local_t2p_l6197_c1412a0da9_7._state else local_t2p_l6197_c1412a0da9_7.get()
    global _linked_fn_resource_0_mjs_t2p_method_28174____5126a9d63d, unit_82fe66313db2, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_method_28174____5126a9d63d:
        from pcc_js.runtime.units.runtime_source import private_fields_6e200e0c66 as unit_82fe66313db2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_method_28174____5126a9d63d = True
    try:
        value_9 = local_t2p_l6196_0681273044_6
        local_t2p_l6198_17311edfc3_9 = value_9
        value_11 = "key"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        local_t2p_l6199_e23fdbe53c_12 = value_12
        value_14 = local_t2p_l6198_17311edfc3_9
        value_15 = local_t2p_l6190_675f53c946_0
        value_16 = local_t2p_l6199_e23fdbe53c_12
        value_17 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59(state, value_14, value_15, "#mode", value_16, True)
        value_18 = local_t2p_l6199_e23fdbe53c_12
        value_19 = value_18
        value_20 = value_19
        value_21 = local_t2p_l6196_0681273044_6
        local_t2p_l6200_3728d71615_21 = value_21
        value_23 = local_t2p_l6197_c1412a0da9_7
        value_24 = 1.0
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_25, True)
        local_t2p_l6201_9e9ad5638a_26 = value_26
        value_28 = local_t2p_l6200_3728d71615_21
        value_29 = local_t2p_l6190_675f53c946_0
        value_30 = local_t2p_l6201_9e9ad5638a_26
        value_31 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59(state, value_28, value_29, "#keyStart", value_30, True)
        value_32 = local_t2p_l6201_9e9ad5638a_26
        value_33 = value_32
        value_34 = value_33
        value_35 = local_t2p_l6196_0681273044_6
        local_t2p_l6202_37afa10676_35 = value_35
        value_37 = False
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        local_t2p_l6203_413ec9eed4_38 = value_38
        value_40 = local_t2p_l6202_37afa10676_35
        value_41 = local_t2p_l6190_675f53c946_0
        value_42 = local_t2p_l6203_413ec9eed4_38
        value_43 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59(state, value_40, value_41, "#keyEscaped", value_42, True)
        value_44 = local_t2p_l6203_413ec9eed4_38
        value_45 = value_44
        value_46 = value_45
        value_47 = local_t2p_l6196_0681273044_6
        local_t2p_l6204_98ec5b9c5f_47 = value_47
        value_49 = False
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
        local_t2p_l6205_7804cefe6d_50 = value_50
        value_52 = local_t2p_l6204_98ec5b9c5f_47
        value_53 = local_t2p_l6190_675f53c946_0
        value_54 = local_t2p_l6205_7804cefe6d_50
        value_55 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59(state, value_52, value_53, "#escape", value_54, True)
        value_56 = local_t2p_l6205_7804cefe6d_50
        value_57 = value_56
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_genmethod_38221_38603_1116153256 = False
def fn_resource_0_mjs_t2p_genmethod_38221_38603_1116153256(state, local_t2p_l7303_74f98c17ce_0, local_t2p_l7304_a0af73dd80_1, local_t2p_l7305_4e34bc9974_2, local_t2p_l7306_9980376a8d_3, local_t2p_l7307_71721f9ba3_4, local_t2p_l7308_4eec0c69f5_5, local_t2p_l7309_f4b5666c0a_6, local_t2p_l7310_80526497f5_7, local_t2p_l7311_b2c85c1bc9_8, local_t2p_l7312_970844076a_9, local_t2p_l7313_b8cc8e6036_10, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_genmethod_38221_38603_1116153256"
    if not _by_value:
        local_t2p_l7303_74f98c17ce_0 = local_t2p_l7303_74f98c17ce_0._value if not local_t2p_l7303_74f98c17ce_0._state else local_t2p_l7303_74f98c17ce_0.get()
        local_t2p_l7304_a0af73dd80_1 = local_t2p_l7304_a0af73dd80_1._value if not local_t2p_l7304_a0af73dd80_1._state else local_t2p_l7304_a0af73dd80_1.get()
        local_t2p_l7305_4e34bc9974_2 = local_t2p_l7305_4e34bc9974_2._value if not local_t2p_l7305_4e34bc9974_2._state else local_t2p_l7305_4e34bc9974_2.get()
        local_t2p_l7306_9980376a8d_3 = local_t2p_l7306_9980376a8d_3._value if not local_t2p_l7306_9980376a8d_3._state else local_t2p_l7306_9980376a8d_3.get()
        local_t2p_l7307_71721f9ba3_4 = local_t2p_l7307_71721f9ba3_4._value if not local_t2p_l7307_71721f9ba3_4._state else local_t2p_l7307_71721f9ba3_4.get()
        local_t2p_l7308_4eec0c69f5_5 = local_t2p_l7308_4eec0c69f5_5._value if not local_t2p_l7308_4eec0c69f5_5._state else local_t2p_l7308_4eec0c69f5_5.get()
        local_t2p_l7309_f4b5666c0a_6 = local_t2p_l7309_f4b5666c0a_6._value if not local_t2p_l7309_f4b5666c0a_6._state else local_t2p_l7309_f4b5666c0a_6.get()
        local_t2p_l7310_80526497f5_7 = local_t2p_l7310_80526497f5_7._value if not local_t2p_l7310_80526497f5_7._state else local_t2p_l7310_80526497f5_7.get()
        local_t2p_l7311_b2c85c1bc9_8 = local_t2p_l7311_b2c85c1bc9_8._value if not local_t2p_l7311_b2c85c1bc9_8._state else local_t2p_l7311_b2c85c1bc9_8.get()
        local_t2p_l7312_970844076a_9 = local_t2p_l7312_970844076a_9._value if not local_t2p_l7312_970844076a_9._state else local_t2p_l7312_970844076a_9.get()
        local_t2p_l7313_b8cc8e6036_10 = local_t2p_l7313_b8cc8e6036_10._value if not local_t2p_l7313_b8cc8e6036_10._state else local_t2p_l7313_b8cc8e6036_10.get()
    global _linked_fn_resource_0_mjs_t2p_genmethod_38221_38603_1116153256, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a03ad9e45e76, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_genmethod_38221_38603_1116153256:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_85 as unit_a03ad9e45e76
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_genmethod_38221_38603_1116153256 = True
    try:
        value_12 = local_t2p_l7313_b8cc8e6036_10
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "streams", True)
        local_t2p_l7314_b87d432871_14 = value_14
        value_16 = local_t2p_l7314_b87d432871_14
        value_17 = "set"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
        local_t2p_l7315_ad8ff65107_19 = value_19
        value_21 = local_t2p_l7314_b87d432871_14
        value_22 = local_t2p_l7315_ad8ff65107_19
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
        local_t2p_l7316_64e89bc838_23 = value_23
        value_25 = local_t2p_l7316_64e89bc838_23
        value_26 = local_t2p_l7314_b87d432871_14
        value_27 = local_t2p_l7315_ad8ff65107_19
        value_28 = local_t2p_l7313_b8cc8e6036_10
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_28, "streamId_38288", True)
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l7313_b8cc8e6036_10
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, "stream_38344", True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_30, value_33], 2)
        local_t2p_l7317_2cfd6e263d_34 = _Cell(value_34)
        value_36 = local_t2p_l7317_2cfd6e263d_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_37, True)
        value_39 = value_38
        value_40 = local_t2p_l7313_b8cc8e6036_10
        value_41 = local_t2p_l7303_74f98c17ce_0
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l7304_a0af73dd80_1
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l7305_4e34bc9974_2
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l7306_9980376a8d_3
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l7307_71721f9ba3_4
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l7308_4eec0c69f5_5
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l7309_f4b5666c0a_6
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l7310_80526497f5_7
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l7311_b2c85c1bc9_8
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l7312_970844076a_9
        value_60 = _Cell(value_59)
        def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
            def invoke(argument10):
                return unit_a03ad9e45e76.fn_resource_0_mjs_t2p_genmethod_38221_38637_3ce781021e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                value_64 = capture1._value if not capture1._state else capture1.get()
                value_65 = _Cell(value_64)
                value_66 = capture2._value if not capture2._state else capture2.get()
                value_67 = _Cell(value_66)
                value_68 = capture3._value if not capture3._state else capture3.get()
                value_69 = _Cell(value_68)
                value_70 = capture4._value if not capture4._state else capture4.get()
                value_71 = _Cell(value_70)
                value_72 = capture5._value if not capture5._state else capture5.get()
                value_73 = _Cell(value_72)
                value_74 = capture6._value if not capture6._state else capture6.get()
                value_75 = _Cell(value_74)
                value_76 = capture7._value if not capture7._state else capture7.get()
                value_77 = _Cell(value_76)
                value_78 = capture8._value if not capture8._state else capture8.get()
                value_79 = _Cell(value_78)
                value_80 = capture9._value if not capture9._state else capture9.get()
                value_81 = _Cell(value_80)
                return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81)
            return _Function(unit_a03ad9e45e76.fn_resource_0_mjs_t2p_genmethod_38221_38637_3ce781021e, invoke, clone, state._function_code(unit_a03ad9e45e76.fn_resource_0_mjs_t2p_genmethod_38221_38637_3ce781021e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
        value_82 = value_61(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60)
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_82, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_39710_40147_401_ef5857bc2b = False
def fn_resource_0_mjs_t2p_async_39710_40147_401_ef5857bc2b(state, local_t2p_l7845_ee3c853568_0, local_t2p_l7846_560e9d3739_1, local_t2p_l7847_42842df5ac_2, local_t2p_l7848_6b9a8f1508_3, local_t2p_l7849_a033c538e4_4, local_t2p_l7850_8f02990967_5, local_t2p_l7851_a2582297c6_6, local_t2p_l7852_e7500b6e96_7, local_t2p_l7853_8056a5c4ce_8, local_t2p_l7854_ee465f83ff_9, local_t2p_l7855_f2a482d120_10, local_t2p_l7856_022a8e2001_11, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_39710_40147_401_ef5857bc2b"
    if not _by_value:
        local_t2p_l7845_ee3c853568_0 = local_t2p_l7845_ee3c853568_0._value if not local_t2p_l7845_ee3c853568_0._state else local_t2p_l7845_ee3c853568_0.get()
        local_t2p_l7846_560e9d3739_1 = local_t2p_l7846_560e9d3739_1._value if not local_t2p_l7846_560e9d3739_1._state else local_t2p_l7846_560e9d3739_1.get()
        local_t2p_l7847_42842df5ac_2 = local_t2p_l7847_42842df5ac_2._value if not local_t2p_l7847_42842df5ac_2._state else local_t2p_l7847_42842df5ac_2.get()
        local_t2p_l7848_6b9a8f1508_3 = local_t2p_l7848_6b9a8f1508_3._value if not local_t2p_l7848_6b9a8f1508_3._state else local_t2p_l7848_6b9a8f1508_3.get()
        local_t2p_l7849_a033c538e4_4 = local_t2p_l7849_a033c538e4_4._value if not local_t2p_l7849_a033c538e4_4._state else local_t2p_l7849_a033c538e4_4.get()
        local_t2p_l7850_8f02990967_5 = local_t2p_l7850_8f02990967_5._value if not local_t2p_l7850_8f02990967_5._state else local_t2p_l7850_8f02990967_5.get()
        local_t2p_l7851_a2582297c6_6 = local_t2p_l7851_a2582297c6_6._value if not local_t2p_l7851_a2582297c6_6._state else local_t2p_l7851_a2582297c6_6.get()
        local_t2p_l7852_e7500b6e96_7 = local_t2p_l7852_e7500b6e96_7._value if not local_t2p_l7852_e7500b6e96_7._state else local_t2p_l7852_e7500b6e96_7.get()
        local_t2p_l7853_8056a5c4ce_8 = local_t2p_l7853_8056a5c4ce_8._value if not local_t2p_l7853_8056a5c4ce_8._state else local_t2p_l7853_8056a5c4ce_8.get()
        local_t2p_l7854_ee465f83ff_9 = local_t2p_l7854_ee465f83ff_9._value if not local_t2p_l7854_ee465f83ff_9._state else local_t2p_l7854_ee465f83ff_9.get()
        local_t2p_l7855_f2a482d120_10 = local_t2p_l7855_f2a482d120_10._value if not local_t2p_l7855_f2a482d120_10._state else local_t2p_l7855_f2a482d120_10.get()
        local_t2p_l7856_022a8e2001_11 = local_t2p_l7856_022a8e2001_11._value if not local_t2p_l7856_022a8e2001_11._state else local_t2p_l7856_022a8e2001_11.get()
    global _linked_fn_resource_0_mjs_t2p_async_39710_40147_401_ef5857bc2b, unit_63d964883b7a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_39710_40147_401_ef5857bc2b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3e as unit_63d964883b7a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_39710_40147_401_ef5857bc2b = True
    try:
        value_13 = local_t2p_l7856_022a8e2001_11
        value_14 = local_t2p_l7845_ee3c853568_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l7846_560e9d3739_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l7847_42842df5ac_2
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l7848_6b9a8f1508_3
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l7849_a033c538e4_4
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l7850_8f02990967_5
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l7851_a2582297c6_6
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l7852_e7500b6e96_7
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l7853_8056a5c4ce_8
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l7854_ee465f83ff_9
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l7855_f2a482d120_10
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
            def invoke(argument11):
                return unit_63d964883b7a.fn_resource_0_mjs_t2p_async_39710_40148_401_3664c764e3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                value_46 = capture3._value if not capture3._state else capture3.get()
                value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                value_48 = _Cell(value_47)
                value_49 = capture4._value if not capture4._state else capture4.get()
                value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                value_51 = _Cell(value_50)
                value_52 = capture5._value if not capture5._state else capture5.get()
                value_53 = _Cell(value_52)
                value_54 = capture6._value if not capture6._state else capture6.get()
                value_55 = _Cell(value_54)
                value_56 = capture7._value if not capture7._state else capture7.get()
                value_57 = _Cell(value_56)
                value_58 = capture8._value if not capture8._state else capture8.get()
                value_59 = _Cell(value_58)
                value_60 = capture9._value if not capture9._state else capture9.get()
                value_61 = _Cell(value_60)
                value_62 = capture10._value if not capture10._state else capture10.get()
                value_63 = _Cell(value_62)
                return value_36(value_39, value_42, value_45, value_48, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
            return _Function(unit_63d964883b7a.fn_resource_0_mjs_t2p_async_39710_40148_401_3664c764e3, invoke, clone, state._function_code(unit_63d964883b7a.fn_resource_0_mjs_t2p_async_39710_40148_401_3664c764e3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
        value_64 = value_36(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35)
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_64, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_48777_48886_489_6e82139b81 = False
def fn_resource_0_mjs_t2p_async_48777_48886_489_6e82139b81(state, local_t2p_l12251_b7fa9eed35_0, local_t2p_l12252_dfb31d9232_1, local_t2p_l12253_06cfaac842_2, local_t2p_l12254_2ad1d37ebb_3, local_t2p_l12255_bdee62e21e_4, local_t2p_l12256_0be7cf6799_5, local_t2p_l12257_5e5db79498_6, local_t2p_l12258_5184e4964d_7, local_t2p_l12259_95c774c17f_8, local_t2p_l12260_26444fa6a8_9, local_t2p_l12261_d40f15b844_10, local_t2p_l12262_c41396b457_11, local_t2p_l12263_f5d23d2a0d_12, local_t2p_l12264_bd6831adcc_13, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_48777_48886_489_6e82139b81"
    if not _by_value:
        local_t2p_l12251_b7fa9eed35_0 = local_t2p_l12251_b7fa9eed35_0._value if not local_t2p_l12251_b7fa9eed35_0._state else local_t2p_l12251_b7fa9eed35_0.get()
        local_t2p_l12252_dfb31d9232_1 = local_t2p_l12252_dfb31d9232_1._value if not local_t2p_l12252_dfb31d9232_1._state else local_t2p_l12252_dfb31d9232_1.get()
        local_t2p_l12253_06cfaac842_2 = local_t2p_l12253_06cfaac842_2._value if not local_t2p_l12253_06cfaac842_2._state else local_t2p_l12253_06cfaac842_2.get()
        local_t2p_l12254_2ad1d37ebb_3 = local_t2p_l12254_2ad1d37ebb_3._value if not local_t2p_l12254_2ad1d37ebb_3._state else local_t2p_l12254_2ad1d37ebb_3.get()
        local_t2p_l12255_bdee62e21e_4 = local_t2p_l12255_bdee62e21e_4._value if not local_t2p_l12255_bdee62e21e_4._state else local_t2p_l12255_bdee62e21e_4.get()
        local_t2p_l12256_0be7cf6799_5 = local_t2p_l12256_0be7cf6799_5._value if not local_t2p_l12256_0be7cf6799_5._state else local_t2p_l12256_0be7cf6799_5.get()
        local_t2p_l12257_5e5db79498_6 = local_t2p_l12257_5e5db79498_6._value if not local_t2p_l12257_5e5db79498_6._state else local_t2p_l12257_5e5db79498_6.get()
        local_t2p_l12258_5184e4964d_7 = local_t2p_l12258_5184e4964d_7._value if not local_t2p_l12258_5184e4964d_7._state else local_t2p_l12258_5184e4964d_7.get()
        local_t2p_l12259_95c774c17f_8 = local_t2p_l12259_95c774c17f_8._value if not local_t2p_l12259_95c774c17f_8._state else local_t2p_l12259_95c774c17f_8.get()
        local_t2p_l12260_26444fa6a8_9 = local_t2p_l12260_26444fa6a8_9._value if not local_t2p_l12260_26444fa6a8_9._state else local_t2p_l12260_26444fa6a8_9.get()
        local_t2p_l12261_d40f15b844_10 = local_t2p_l12261_d40f15b844_10._value if not local_t2p_l12261_d40f15b844_10._state else local_t2p_l12261_d40f15b844_10.get()
        local_t2p_l12262_c41396b457_11 = local_t2p_l12262_c41396b457_11._value if not local_t2p_l12262_c41396b457_11._state else local_t2p_l12262_c41396b457_11.get()
        local_t2p_l12263_f5d23d2a0d_12 = local_t2p_l12263_f5d23d2a0d_12._value if not local_t2p_l12263_f5d23d2a0d_12._state else local_t2p_l12263_f5d23d2a0d_12.get()
        local_t2p_l12264_bd6831adcc_13 = local_t2p_l12264_bd6831adcc_13._value if not local_t2p_l12264_bd6831adcc_13._state else local_t2p_l12264_bd6831adcc_13.get()
    global _linked_fn_resource_0_mjs_t2p_async_48777_48886_489_6e82139b81, unit_9c5fc4332913, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_48777_48886_489_6e82139b81:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e1 as unit_9c5fc4332913
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_48777_48886_489_6e82139b81 = True
    try:
        value_15 = local_t2p_l12264_bd6831adcc_13
        value_16 = local_t2p_l12251_b7fa9eed35_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l12252_dfb31d9232_1
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l12253_06cfaac842_2
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l12254_2ad1d37ebb_3
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l12255_bdee62e21e_4
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l12256_0be7cf6799_5
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l12257_5e5db79498_6
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l12258_5184e4964d_7
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l12259_95c774c17f_8
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l12260_26444fa6a8_9
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l12261_d40f15b844_10
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l12262_c41396b457_11
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l12263_f5d23d2a0d_12
        value_41 = _Cell(value_40)
        def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12):
            def invoke(argument13):
                return unit_9c5fc4332913.fn_resource_0_mjs_t2p_async_48777_48887_489_3f1fca8454(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, _Cell(argument13))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _Cell(value_45)
                value_47 = capture2._value if not capture2._state else capture2.get()
                value_48 = _Cell(value_47)
                value_49 = capture3._value if not capture3._state else capture3.get()
                value_50 = _Cell(value_49)
                value_51 = capture4._value if not capture4._state else capture4.get()
                value_52 = _Cell(value_51)
                value_53 = capture5._value if not capture5._state else capture5.get()
                value_54 = _Cell(value_53)
                value_55 = capture6._value if not capture6._state else capture6.get()
                value_56 = _Cell(value_55)
                value_57 = capture7._value if not capture7._state else capture7.get()
                value_58 = _Cell(value_57)
                value_59 = capture8._value if not capture8._state else capture8.get()
                value_60 = _Cell(value_59)
                value_61 = capture9._value if not capture9._state else capture9.get()
                value_62 = _Cell(value_61)
                value_63 = capture10._value if not capture10._state else capture10.get()
                value_64 = _Cell(value_63)
                value_65 = capture11._value if not capture11._state else capture11.get()
                value_66 = _Cell(value_65)
                value_67 = capture12._value if not capture12._state else capture12.get()
                value_68 = _Cell(value_67)
                return value_42(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
            return _Function(unit_9c5fc4332913.fn_resource_0_mjs_t2p_async_48777_48887_489_3f1fca8454, invoke, clone, state._function_code(unit_9c5fc4332913.fn_resource_0_mjs_t2p_async_48777_48887_489_3f1fca8454), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12,))
        value_69 = value_42(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41)
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_69, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_62397_62877_630_0a1bd0b580 = False
def fn_resource_0_mjs_t2p_async_62397_62877_630_0a1bd0b580(state, local_t2p_l15540_5b74777059_0, local_t2p_l15541_0959458641_1, local_t2p_l15542_e4f4b87a3a_2, local_t2p_l15543_b6c932f89b_3, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_62397_62877_630_0a1bd0b580"
    if not _by_value:
        local_t2p_l15540_5b74777059_0 = local_t2p_l15540_5b74777059_0._value if not local_t2p_l15540_5b74777059_0._state else local_t2p_l15540_5b74777059_0.get()
        local_t2p_l15541_0959458641_1 = local_t2p_l15541_0959458641_1._value if not local_t2p_l15541_0959458641_1._state else local_t2p_l15541_0959458641_1.get()
        local_t2p_l15542_e4f4b87a3a_2 = local_t2p_l15542_e4f4b87a3a_2._value if not local_t2p_l15542_e4f4b87a3a_2._state else local_t2p_l15542_e4f4b87a3a_2.get()
        local_t2p_l15543_b6c932f89b_3 = local_t2p_l15543_b6c932f89b_3._value if not local_t2p_l15543_b6c932f89b_3._state else local_t2p_l15543_b6c932f89b_3.get()
    global _linked_fn_resource_0_mjs_t2p_async_62397_62877_630_0a1bd0b580, unit_3e61d02b2825, unit_971a4d920b70, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_resource_0_mjs_t2p_async_62397_62877_630_0a1bd0b580:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f1 as unit_3e61d02b2825
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_84 as unit_971a4d920b70
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_resource_0_mjs_t2p_async_62397_62877_630_0a1bd0b580 = True
    try:
        value_5 = local_t2p_l15543_b6c932f89b_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l15543_b6c932f89b_3
            value_9 = local_t2p_l15540_5b74777059_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l15541_0959458641_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l15542_e4f4b87a3a_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_971a4d920b70.fn_resource_0_mjs_t2p_async_62397_62907_630_34f13a61dc(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _Cell(value_18)
                    value_20 = capture2._value if not capture2._state else capture2.get()
                    value_21 = _Cell(value_20)
                    return value_15(value_17, value_19, value_21)
                return _Function(unit_971a4d920b70.fn_resource_0_mjs_t2p_async_62397_62907_630_34f13a61dc, invoke, clone, state._function_code(unit_971a4d920b70.fn_resource_0_mjs_t2p_async_62397_62907_630_34f13a61dc), (state, capture0, capture1, capture2,))
            value_22 = value_15(value_10, value_12, value_14)
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_22, True)
        else:
            value_24 = local_t2p_l15543_b6c932f89b_3
            value_25 = local_t2p_l15540_5b74777059_0
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l15541_0959458641_1
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l15542_e4f4b87a3a_2
            value_30 = _Cell(value_29)
            def value_31(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_3e61d02b2825.fn_resource_0_mjs_t2p_async_62397_63042_630_d4ea9911e3(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_32 = capture0._value if not capture0._state else capture0.get()
                    value_33 = _Cell(value_32)
                    value_34 = capture1._value if not capture1._state else capture1.get()
                    value_35 = _Cell(value_34)
                    value_36 = capture2._value if not capture2._state else capture2.get()
                    value_37 = _Cell(value_36)
                    return value_31(value_33, value_35, value_37)
                return _Function(unit_3e61d02b2825.fn_resource_0_mjs_t2p_async_62397_63042_630_d4ea9911e3, invoke, clone, state._function_code(unit_3e61d02b2825.fn_resource_0_mjs_t2p_async_62397_63042_630_d4ea9911e3), (state, capture0, capture1, capture2,))
            value_38 = value_31(value_26, value_28, value_30)
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_65189____a7ed915564 = False
def fn_resource_0_mjs_t2p_call_65189____a7ed915564(state, local_t2p_l16163_3261505f3f_0, local_t2p_l16164_e4de3ea07f_1, local_t2p_l16165_16ce05dcd8_2, local_t2p_l16166_af66c287f6_3, local_t2p_l16167_8fc7d733f9_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_65189____a7ed915564"
    if not _by_value:
        local_t2p_l16163_3261505f3f_0 = local_t2p_l16163_3261505f3f_0._value if not local_t2p_l16163_3261505f3f_0._state else local_t2p_l16163_3261505f3f_0.get()
        local_t2p_l16164_e4de3ea07f_1 = local_t2p_l16164_e4de3ea07f_1._value if not local_t2p_l16164_e4de3ea07f_1._state else local_t2p_l16164_e4de3ea07f_1.get()
        local_t2p_l16165_16ce05dcd8_2 = local_t2p_l16165_16ce05dcd8_2._value if not local_t2p_l16165_16ce05dcd8_2._state else local_t2p_l16165_16ce05dcd8_2.get()
        local_t2p_l16166_af66c287f6_3 = local_t2p_l16166_af66c287f6_3._value if not local_t2p_l16166_af66c287f6_3._state else local_t2p_l16166_af66c287f6_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_65189____a7ed915564, unit_8623beeda7b4
    if not _linked_fn_resource_0_mjs_t2p_call_65189____a7ed915564:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_05 as unit_8623beeda7b4
        _linked_fn_resource_0_mjs_t2p_call_65189____a7ed915564 = True
    try:
        value_6 = local_t2p_l16163_3261505f3f_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l16164_e4de3ea07f_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l16165_16ce05dcd8_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l16166_af66c287f6_3
        value_13 = unit_8623beeda7b4.fn_resource_0_mjs_t2p_method_65189____ca2d6c2b61(state, value_7, value_9, value_11, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_66888_67061_670_364ebf2cc6 = False
def fn_resource_0_mjs_t2p_async_66888_67061_670_364ebf2cc6(state, local_t2p_l16550_0970827735_0, local_t2p_l16551_57f0e2a57f_1, local_t2p_l16552_b7f88382d2_2, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_66888_67061_670_364ebf2cc6"
    if not _by_value:
        local_t2p_l16550_0970827735_0 = local_t2p_l16550_0970827735_0._value if not local_t2p_l16550_0970827735_0._state else local_t2p_l16550_0970827735_0.get()
        local_t2p_l16551_57f0e2a57f_1 = local_t2p_l16551_57f0e2a57f_1._value if not local_t2p_l16551_57f0e2a57f_1._state else local_t2p_l16551_57f0e2a57f_1.get()
        local_t2p_l16552_b7f88382d2_2 = local_t2p_l16552_b7f88382d2_2._value if not local_t2p_l16552_b7f88382d2_2._state else local_t2p_l16552_b7f88382d2_2.get()
    global _linked_fn_resource_0_mjs_t2p_async_66888_67061_670_364ebf2cc6, unit_1c0c4e4045eb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_66888_67061_670_364ebf2cc6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_68 as unit_1c0c4e4045eb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_66888_67061_670_364ebf2cc6 = True
    try:
        value_4 = local_t2p_l16552_b7f88382d2_2
        value_5 = local_t2p_l16552_b7f88382d2_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "options", True)
        local_t2p_l16553_31a00039b6_7 = value_7
        value_9 = local_t2p_l16553_31a00039b6_7
        value_10 = "isSnapshot"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l16554_5db0565dae_12 = value_12
        value_14 = local_t2p_l16553_31a00039b6_7
        value_15 = local_t2p_l16554_5db0565dae_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l16555_1404c8760f_16 = value_16
        value_18 = local_t2p_l16555_1404c8760f_16
        value_19 = local_t2p_l16553_31a00039b6_7
        value_20 = local_t2p_l16554_5db0565dae_12
        value_21 = local_t2p_l16552_b7f88382d2_2
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "item_66958", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "value", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l16556_a758220d09_25 = _Cell(value_25)
        value_27 = local_t2p_l16556_a758220d09_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_30, True)
        value_32 = local_t2p_l16552_b7f88382d2_2
        value_33 = local_t2p_l16550_0970827735_0
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l16551_57f0e2a57f_1
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1):
            def invoke(argument2):
                return unit_1c0c4e4045eb.fn_resource_0_mjs_t2p_async_66888_67058_672_38c62c1ae0(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _Cell(value_40)
                return value_37(value_39, value_41)
            return _Function(unit_1c0c4e4045eb.fn_resource_0_mjs_t2p_async_66888_67058_672_38c62c1ae0, invoke, clone, state._function_code(unit_1c0c4e4045eb.fn_resource_0_mjs_t2p_async_66888_67058_672_38c62c1ae0), (state, capture0, capture1,))
        value_42 = value_37(value_34, value_36)
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_42, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_69193_69200_692_4a49f88db5 = False
def fn_resource_0_mjs_t2p_async_69193_69200_692_4a49f88db5(state, local_t2p_l17057_f42da13b33_0, local_t2p_l17058_bde1237275_1, local_t2p_l17059_c3924ea85f_2, local_t2p_l17060_fba09d6808_3, local_t2p_l17061_257758d5f9_4, local_t2p_l17062_b6a397f69a_5, local_t2p_l17063_901e39eec6_6, local_t2p_l17064_c0200e50d7_7, local_t2p_l17065_62a9822943_8, local_t2p_l17066_c3746e640e_9, local_t2p_l17067_dc8109eebc_10, local_t2p_l17068_d5a4c2fa7b_11, local_t2p_l17069_68454639d8_12, local_t2p_l17070_6f1170f7c3_13, local_t2p_l17071_1847d1d2fe_14, local_t2p_l17072_8f826b379e_15, local_t2p_l17073_061479a61b_16, local_t2p_l17074_0aee9a088f_17, local_t2p_l17075_3353fb895d_18, local_t2p_l17076_bdfbe42a2f_19, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_69193_69200_692_4a49f88db5"
    if not _by_value:
        local_t2p_l17057_f42da13b33_0 = local_t2p_l17057_f42da13b33_0._value if not local_t2p_l17057_f42da13b33_0._state else local_t2p_l17057_f42da13b33_0.get()
        local_t2p_l17058_bde1237275_1 = local_t2p_l17058_bde1237275_1._value if not local_t2p_l17058_bde1237275_1._state else local_t2p_l17058_bde1237275_1.get()
        local_t2p_l17059_c3924ea85f_2 = local_t2p_l17059_c3924ea85f_2._value if not local_t2p_l17059_c3924ea85f_2._state else local_t2p_l17059_c3924ea85f_2.get()
        local_t2p_l17060_fba09d6808_3 = local_t2p_l17060_fba09d6808_3._value if not local_t2p_l17060_fba09d6808_3._state else local_t2p_l17060_fba09d6808_3.get()
        local_t2p_l17061_257758d5f9_4 = local_t2p_l17061_257758d5f9_4._value if not local_t2p_l17061_257758d5f9_4._state else local_t2p_l17061_257758d5f9_4.get()
        local_t2p_l17062_b6a397f69a_5 = local_t2p_l17062_b6a397f69a_5._value if not local_t2p_l17062_b6a397f69a_5._state else local_t2p_l17062_b6a397f69a_5.get()
        local_t2p_l17063_901e39eec6_6 = local_t2p_l17063_901e39eec6_6._value if not local_t2p_l17063_901e39eec6_6._state else local_t2p_l17063_901e39eec6_6.get()
        local_t2p_l17064_c0200e50d7_7 = local_t2p_l17064_c0200e50d7_7._value if not local_t2p_l17064_c0200e50d7_7._state else local_t2p_l17064_c0200e50d7_7.get()
        local_t2p_l17065_62a9822943_8 = local_t2p_l17065_62a9822943_8._value if not local_t2p_l17065_62a9822943_8._state else local_t2p_l17065_62a9822943_8.get()
        local_t2p_l17066_c3746e640e_9 = local_t2p_l17066_c3746e640e_9._value if not local_t2p_l17066_c3746e640e_9._state else local_t2p_l17066_c3746e640e_9.get()
        local_t2p_l17067_dc8109eebc_10 = local_t2p_l17067_dc8109eebc_10._value if not local_t2p_l17067_dc8109eebc_10._state else local_t2p_l17067_dc8109eebc_10.get()
        local_t2p_l17068_d5a4c2fa7b_11 = local_t2p_l17068_d5a4c2fa7b_11._value if not local_t2p_l17068_d5a4c2fa7b_11._state else local_t2p_l17068_d5a4c2fa7b_11.get()
        local_t2p_l17069_68454639d8_12 = local_t2p_l17069_68454639d8_12._value if not local_t2p_l17069_68454639d8_12._state else local_t2p_l17069_68454639d8_12.get()
        local_t2p_l17070_6f1170f7c3_13 = local_t2p_l17070_6f1170f7c3_13._value if not local_t2p_l17070_6f1170f7c3_13._state else local_t2p_l17070_6f1170f7c3_13.get()
        local_t2p_l17071_1847d1d2fe_14 = local_t2p_l17071_1847d1d2fe_14._value if not local_t2p_l17071_1847d1d2fe_14._state else local_t2p_l17071_1847d1d2fe_14.get()
        local_t2p_l17072_8f826b379e_15 = local_t2p_l17072_8f826b379e_15._value if not local_t2p_l17072_8f826b379e_15._state else local_t2p_l17072_8f826b379e_15.get()
        local_t2p_l17073_061479a61b_16 = local_t2p_l17073_061479a61b_16._value if not local_t2p_l17073_061479a61b_16._state else local_t2p_l17073_061479a61b_16.get()
        local_t2p_l17074_0aee9a088f_17 = local_t2p_l17074_0aee9a088f_17._value if not local_t2p_l17074_0aee9a088f_17._state else local_t2p_l17074_0aee9a088f_17.get()
        local_t2p_l17075_3353fb895d_18 = local_t2p_l17075_3353fb895d_18._value if not local_t2p_l17075_3353fb895d_18._state else local_t2p_l17075_3353fb895d_18.get()
        local_t2p_l17076_bdfbe42a2f_19 = local_t2p_l17076_bdfbe42a2f_19._value if not local_t2p_l17076_bdfbe42a2f_19._state else local_t2p_l17076_bdfbe42a2f_19.get()
    global _linked_fn_resource_0_mjs_t2p_async_69193_69200_692_4a49f88db5, unit_7fa2ebd7e0be, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_69193_69200_692_4a49f88db5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_42 as unit_7fa2ebd7e0be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_69193_69200_692_4a49f88db5 = True
    try:
        value_21 = local_t2p_l17076_bdfbe42a2f_19
        value_22 = local_t2p_l17076_bdfbe42a2f_19
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22, True)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_21, "contribution_69200", value_23, True)
        value_25 = local_t2p_l17076_bdfbe42a2f_19
        value_26 = local_t2p_l17057_f42da13b33_0
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l17058_bde1237275_1
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l17059_c3924ea85f_2
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l17060_fba09d6808_3
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l17061_257758d5f9_4
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l17062_b6a397f69a_5
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l17063_901e39eec6_6
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l17064_c0200e50d7_7
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l17065_62a9822943_8
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l17066_c3746e640e_9
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l17067_dc8109eebc_10
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l17068_d5a4c2fa7b_11
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l17069_68454639d8_12
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l17070_6f1170f7c3_13
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l17071_1847d1d2fe_14
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l17072_8f826b379e_15
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l17073_061479a61b_16
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l17074_0aee9a088f_17
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l17075_3353fb895d_18
        value_63 = _Cell(value_62)
        def value_64(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18):
            def invoke(argument19):
                return unit_7fa2ebd7e0be.fn_resource_0_mjs_t2p_async_69193_69213_695_4378be9937(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18, _Cell(argument19))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                value_67 = capture1._value if not capture1._state else capture1.get()
                value_68 = _Cell(value_67)
                value_69 = capture2._value if not capture2._state else capture2.get()
                value_70 = _Cell(value_69)
                value_71 = capture3._value if not capture3._state else capture3.get()
                value_72 = _Cell(value_71)
                value_73 = capture4._value if not capture4._state else capture4.get()
                value_74 = _Cell(value_73)
                value_75 = capture5._value if not capture5._state else capture5.get()
                value_76 = _Cell(value_75)
                value_77 = capture6._value if not capture6._state else capture6.get()
                value_78 = _Cell(value_77)
                value_79 = capture7._value if not capture7._state else capture7.get()
                value_80 = _Cell(value_79)
                value_81 = capture8._value if not capture8._state else capture8.get()
                value_82 = _Cell(value_81)
                value_83 = capture9._value if not capture9._state else capture9.get()
                value_84 = _Cell(value_83)
                value_85 = capture10._value if not capture10._state else capture10.get()
                value_86 = _Cell(value_85)
                value_87 = capture11._value if not capture11._state else capture11.get()
                value_88 = _Cell(value_87)
                value_89 = capture12._value if not capture12._state else capture12.get()
                value_90 = _Cell(value_89)
                value_91 = capture13._value if not capture13._state else capture13.get()
                value_92 = _Cell(value_91)
                value_93 = capture14._value if not capture14._state else capture14.get()
                value_94 = _Cell(value_93)
                value_95 = capture15._value if not capture15._state else capture15.get()
                value_96 = _Cell(value_95)
                value_97 = capture16._value if not capture16._state else capture16.get()
                value_98 = _Cell(value_97)
                value_99 = capture17._value if not capture17._state else capture17.get()
                value_100 = _Cell(value_99)
                value_101 = capture18._value if not capture18._state else capture18.get()
                value_102 = _Cell(value_101)
                return value_64(value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102)
            return _Function(unit_7fa2ebd7e0be.fn_resource_0_mjs_t2p_async_69193_69213_695_4378be9937, invoke, clone, state._function_code(unit_7fa2ebd7e0be.fn_resource_0_mjs_t2p_async_69193_69213_695_4378be9937), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18,))
        value_103 = value_64(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_103, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_70220_70657_707_fd48ef7b7c = False
def fn_resource_0_mjs_t2p_async_70220_70657_707_fd48ef7b7c(state, local_t2p_l17861_a97b9c7c99_0, local_t2p_l17862_c34ddeb1ad_1, local_t2p_l17863_76d0f42569_2, local_t2p_l17864_521a428084_3, local_t2p_l17865_72ad6c99d9_4, local_t2p_l17866_bb79111d47_5, local_t2p_l17867_ed49556b79_6, local_t2p_l17868_1c64049365_7, local_t2p_l17869_4bac004e26_8, local_t2p_l17870_4073b7fccb_9, local_t2p_l17871_0d20d48206_10, local_t2p_l17872_26e767d860_11, local_t2p_l17873_1db4159f11_12, local_t2p_l17874_f719f028ce_13, local_t2p_l17875_6792897864_14, local_t2p_l17876_15800f32f2_15, local_t2p_l17877_6e9e0dafc6_16, local_t2p_l17878_83cb081f3c_17, local_t2p_l17879_bfe8f51e17_18, local_t2p_l17880_ff5a5ef4f7_19, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_70220_70657_707_fd48ef7b7c"
    if not _by_value:
        local_t2p_l17861_a97b9c7c99_0 = local_t2p_l17861_a97b9c7c99_0._value if not local_t2p_l17861_a97b9c7c99_0._state else local_t2p_l17861_a97b9c7c99_0.get()
        local_t2p_l17862_c34ddeb1ad_1 = local_t2p_l17862_c34ddeb1ad_1._value if not local_t2p_l17862_c34ddeb1ad_1._state else local_t2p_l17862_c34ddeb1ad_1.get()
        local_t2p_l17863_76d0f42569_2 = local_t2p_l17863_76d0f42569_2._value if not local_t2p_l17863_76d0f42569_2._state else local_t2p_l17863_76d0f42569_2.get()
        local_t2p_l17864_521a428084_3 = local_t2p_l17864_521a428084_3._value if not local_t2p_l17864_521a428084_3._state else local_t2p_l17864_521a428084_3.get()
        local_t2p_l17865_72ad6c99d9_4 = local_t2p_l17865_72ad6c99d9_4._value if not local_t2p_l17865_72ad6c99d9_4._state else local_t2p_l17865_72ad6c99d9_4.get()
        local_t2p_l17866_bb79111d47_5 = local_t2p_l17866_bb79111d47_5._value if not local_t2p_l17866_bb79111d47_5._state else local_t2p_l17866_bb79111d47_5.get()
        local_t2p_l17867_ed49556b79_6 = local_t2p_l17867_ed49556b79_6._value if not local_t2p_l17867_ed49556b79_6._state else local_t2p_l17867_ed49556b79_6.get()
        local_t2p_l17868_1c64049365_7 = local_t2p_l17868_1c64049365_7._value if not local_t2p_l17868_1c64049365_7._state else local_t2p_l17868_1c64049365_7.get()
        local_t2p_l17869_4bac004e26_8 = local_t2p_l17869_4bac004e26_8._value if not local_t2p_l17869_4bac004e26_8._state else local_t2p_l17869_4bac004e26_8.get()
        local_t2p_l17870_4073b7fccb_9 = local_t2p_l17870_4073b7fccb_9._value if not local_t2p_l17870_4073b7fccb_9._state else local_t2p_l17870_4073b7fccb_9.get()
        local_t2p_l17871_0d20d48206_10 = local_t2p_l17871_0d20d48206_10._value if not local_t2p_l17871_0d20d48206_10._state else local_t2p_l17871_0d20d48206_10.get()
        local_t2p_l17872_26e767d860_11 = local_t2p_l17872_26e767d860_11._value if not local_t2p_l17872_26e767d860_11._state else local_t2p_l17872_26e767d860_11.get()
        local_t2p_l17873_1db4159f11_12 = local_t2p_l17873_1db4159f11_12._value if not local_t2p_l17873_1db4159f11_12._state else local_t2p_l17873_1db4159f11_12.get()
        local_t2p_l17874_f719f028ce_13 = local_t2p_l17874_f719f028ce_13._value if not local_t2p_l17874_f719f028ce_13._state else local_t2p_l17874_f719f028ce_13.get()
        local_t2p_l17875_6792897864_14 = local_t2p_l17875_6792897864_14._value if not local_t2p_l17875_6792897864_14._state else local_t2p_l17875_6792897864_14.get()
        local_t2p_l17876_15800f32f2_15 = local_t2p_l17876_15800f32f2_15._value if not local_t2p_l17876_15800f32f2_15._state else local_t2p_l17876_15800f32f2_15.get()
        local_t2p_l17877_6e9e0dafc6_16 = local_t2p_l17877_6e9e0dafc6_16._value if not local_t2p_l17877_6e9e0dafc6_16._state else local_t2p_l17877_6e9e0dafc6_16.get()
        local_t2p_l17878_83cb081f3c_17 = local_t2p_l17878_83cb081f3c_17._value if not local_t2p_l17878_83cb081f3c_17._state else local_t2p_l17878_83cb081f3c_17.get()
        local_t2p_l17879_bfe8f51e17_18 = local_t2p_l17879_bfe8f51e17_18._value if not local_t2p_l17879_bfe8f51e17_18._state else local_t2p_l17879_bfe8f51e17_18.get()
        local_t2p_l17880_ff5a5ef4f7_19 = local_t2p_l17880_ff5a5ef4f7_19._value if not local_t2p_l17880_ff5a5ef4f7_19._state else local_t2p_l17880_ff5a5ef4f7_19.get()
    global _linked_fn_resource_0_mjs_t2p_async_70220_70657_707_fd48ef7b7c, unit_a28d0c353178, unit_b4b4b2e10490
    if not _linked_fn_resource_0_mjs_t2p_async_70220_70657_707_fd48ef7b7c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_dc as unit_b4b4b2e10490
        _linked_fn_resource_0_mjs_t2p_async_70220_70657_707_fd48ef7b7c = True
    try:
        value_21 = local_t2p_l17880_ff5a5ef4f7_19
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_21, "@t2:async:70657:70709:arguments", True)
        value_23 = local_t2p_l17880_ff5a5ef4f7_19
        value_24 = local_t2p_l17861_a97b9c7c99_0
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l17862_c34ddeb1ad_1
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l17863_76d0f42569_2
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l17864_521a428084_3
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l17865_72ad6c99d9_4
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l17866_bb79111d47_5
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l17867_ed49556b79_6
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l17868_1c64049365_7
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l17869_4bac004e26_8
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l17870_4073b7fccb_9
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l17871_0d20d48206_10
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l17872_26e767d860_11
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l17873_1db4159f11_12
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l17874_f719f028ce_13
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l17875_6792897864_14
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l17876_15800f32f2_15
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l17877_6e9e0dafc6_16
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l17878_83cb081f3c_17
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l17879_bfe8f51e17_18
        value_61 = _Cell(value_60)
        def value_62(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18):
            def invoke(argument19):
                return unit_b4b4b2e10490.fn_resource_0_mjs_t2p_async_70220_70664_707_3a0ff5f4aa(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18, _Cell(argument19))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _Cell(value_63)
                value_65 = capture1._value if not capture1._state else capture1.get()
                value_66 = _Cell(value_65)
                value_67 = capture2._value if not capture2._state else capture2.get()
                value_68 = _Cell(value_67)
                value_69 = capture3._value if not capture3._state else capture3.get()
                value_70 = _Cell(value_69)
                value_71 = capture4._value if not capture4._state else capture4.get()
                value_72 = _Cell(value_71)
                value_73 = capture5._value if not capture5._state else capture5.get()
                value_74 = _Cell(value_73)
                value_75 = capture6._value if not capture6._state else capture6.get()
                value_76 = _Cell(value_75)
                value_77 = capture7._value if not capture7._state else capture7.get()
                value_78 = _Cell(value_77)
                value_79 = capture8._value if not capture8._state else capture8.get()
                value_80 = _Cell(value_79)
                value_81 = capture9._value if not capture9._state else capture9.get()
                value_82 = _Cell(value_81)
                value_83 = capture10._value if not capture10._state else capture10.get()
                value_84 = _Cell(value_83)
                value_85 = capture11._value if not capture11._state else capture11.get()
                value_86 = _Cell(value_85)
                value_87 = capture12._value if not capture12._state else capture12.get()
                value_88 = _Cell(value_87)
                value_89 = capture13._value if not capture13._state else capture13.get()
                value_90 = _Cell(value_89)
                value_91 = capture14._value if not capture14._state else capture14.get()
                value_92 = _Cell(value_91)
                value_93 = capture15._value if not capture15._state else capture15.get()
                value_94 = _Cell(value_93)
                value_95 = capture16._value if not capture16._state else capture16.get()
                value_96 = _Cell(value_95)
                value_97 = capture17._value if not capture17._state else capture17.get()
                value_98 = _Cell(value_97)
                value_99 = capture18._value if not capture18._state else capture18.get()
                value_100 = _Cell(value_99)
                return value_62(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
            return _Function(unit_b4b4b2e10490.fn_resource_0_mjs_t2p_async_70220_70664_707_3a0ff5f4aa, invoke, clone, state._function_code(unit_b4b4b2e10490.fn_resource_0_mjs_t2p_async_70220_70664_707_3a0ff5f4aa), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18,))
        value_101 = value_62(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61)
        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_101, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_73103_73402_734_d0ce08e261 = False
def fn_resource_0_mjs_t2p_async_73103_73402_734_d0ce08e261(state, local_t2p_l19715_ca040a345a_0, local_t2p_l19716_f070f83404_1, local_t2p_l19717_a792f718c9_2, local_t2p_l19718_8488ef42b6_3, local_t2p_l19719_52df85412a_4, local_t2p_l19720_dc5e6f1235_5, local_t2p_l19721_3140c0ae72_6, local_t2p_l19722_20443c9524_7, local_t2p_l19723_ceaf103cea_8, local_t2p_l19724_04ca767909_9, local_t2p_l19725_3523f790e5_10, local_t2p_l19726_95d0e11c94_11, local_t2p_l19727_139d2d8395_12, local_t2p_l19728_ea3bf7a0d2_13, local_t2p_l19729_de351217d8_14, local_t2p_l19730_78ea9ef3a6_15, local_t2p_l19731_467f939e6d_16, local_t2p_l19732_68ca212b0c_17, local_t2p_l19733_e960d426f9_18, local_t2p_l19734_35ea65a492_19, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_73103_73402_734_d0ce08e261"
    if not _by_value:
        local_t2p_l19715_ca040a345a_0 = local_t2p_l19715_ca040a345a_0._value if not local_t2p_l19715_ca040a345a_0._state else local_t2p_l19715_ca040a345a_0.get()
        local_t2p_l19716_f070f83404_1 = local_t2p_l19716_f070f83404_1._value if not local_t2p_l19716_f070f83404_1._state else local_t2p_l19716_f070f83404_1.get()
        local_t2p_l19717_a792f718c9_2 = local_t2p_l19717_a792f718c9_2._value if not local_t2p_l19717_a792f718c9_2._state else local_t2p_l19717_a792f718c9_2.get()
        local_t2p_l19718_8488ef42b6_3 = local_t2p_l19718_8488ef42b6_3._value if not local_t2p_l19718_8488ef42b6_3._state else local_t2p_l19718_8488ef42b6_3.get()
        local_t2p_l19719_52df85412a_4 = local_t2p_l19719_52df85412a_4._value if not local_t2p_l19719_52df85412a_4._state else local_t2p_l19719_52df85412a_4.get()
        local_t2p_l19720_dc5e6f1235_5 = local_t2p_l19720_dc5e6f1235_5._value if not local_t2p_l19720_dc5e6f1235_5._state else local_t2p_l19720_dc5e6f1235_5.get()
        local_t2p_l19721_3140c0ae72_6 = local_t2p_l19721_3140c0ae72_6._value if not local_t2p_l19721_3140c0ae72_6._state else local_t2p_l19721_3140c0ae72_6.get()
        local_t2p_l19722_20443c9524_7 = local_t2p_l19722_20443c9524_7._value if not local_t2p_l19722_20443c9524_7._state else local_t2p_l19722_20443c9524_7.get()
        local_t2p_l19723_ceaf103cea_8 = local_t2p_l19723_ceaf103cea_8._value if not local_t2p_l19723_ceaf103cea_8._state else local_t2p_l19723_ceaf103cea_8.get()
        local_t2p_l19724_04ca767909_9 = local_t2p_l19724_04ca767909_9._value if not local_t2p_l19724_04ca767909_9._state else local_t2p_l19724_04ca767909_9.get()
        local_t2p_l19725_3523f790e5_10 = local_t2p_l19725_3523f790e5_10._value if not local_t2p_l19725_3523f790e5_10._state else local_t2p_l19725_3523f790e5_10.get()
        local_t2p_l19726_95d0e11c94_11 = local_t2p_l19726_95d0e11c94_11._value if not local_t2p_l19726_95d0e11c94_11._state else local_t2p_l19726_95d0e11c94_11.get()
        local_t2p_l19727_139d2d8395_12 = local_t2p_l19727_139d2d8395_12._value if not local_t2p_l19727_139d2d8395_12._state else local_t2p_l19727_139d2d8395_12.get()
        local_t2p_l19728_ea3bf7a0d2_13 = local_t2p_l19728_ea3bf7a0d2_13._value if not local_t2p_l19728_ea3bf7a0d2_13._state else local_t2p_l19728_ea3bf7a0d2_13.get()
        local_t2p_l19729_de351217d8_14 = local_t2p_l19729_de351217d8_14._value if not local_t2p_l19729_de351217d8_14._state else local_t2p_l19729_de351217d8_14.get()
        local_t2p_l19730_78ea9ef3a6_15 = local_t2p_l19730_78ea9ef3a6_15._value if not local_t2p_l19730_78ea9ef3a6_15._state else local_t2p_l19730_78ea9ef3a6_15.get()
        local_t2p_l19731_467f939e6d_16 = local_t2p_l19731_467f939e6d_16._value if not local_t2p_l19731_467f939e6d_16._state else local_t2p_l19731_467f939e6d_16.get()
        local_t2p_l19732_68ca212b0c_17 = local_t2p_l19732_68ca212b0c_17._value if not local_t2p_l19732_68ca212b0c_17._state else local_t2p_l19732_68ca212b0c_17.get()
        local_t2p_l19733_e960d426f9_18 = local_t2p_l19733_e960d426f9_18._value if not local_t2p_l19733_e960d426f9_18._state else local_t2p_l19733_e960d426f9_18.get()
        local_t2p_l19734_35ea65a492_19 = local_t2p_l19734_35ea65a492_19._value if not local_t2p_l19734_35ea65a492_19._state else local_t2p_l19734_35ea65a492_19.get()
    global _linked_fn_resource_0_mjs_t2p_async_73103_73402_734_d0ce08e261, unit_0edd41012b4f, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_73103_73402_734_d0ce08e261:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b4 as unit_0edd41012b4f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_73103_73402_734_d0ce08e261 = True
    try:
        value_21 = local_t2p_l19734_35ea65a492_19
        value_22 = local_t2p_l19715_ca040a345a_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l19716_f070f83404_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l19717_a792f718c9_2
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l19718_8488ef42b6_3
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l19719_52df85412a_4
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l19720_dc5e6f1235_5
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l19721_3140c0ae72_6
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l19722_20443c9524_7
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l19723_ceaf103cea_8
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l19724_04ca767909_9
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l19725_3523f790e5_10
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l19726_95d0e11c94_11
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l19727_139d2d8395_12
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l19728_ea3bf7a0d2_13
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l19729_de351217d8_14
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l19730_78ea9ef3a6_15
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l19731_467f939e6d_16
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l19732_68ca212b0c_17
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l19733_e960d426f9_18
        value_59 = _Cell(value_58)
        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18):
            def invoke(argument19):
                return unit_0edd41012b4f.fn_resource_0_mjs_t2p_async_73103_73468_735_a3220165c4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18, _Cell(argument19))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _Cell(value_61)
                value_63 = capture1._value if not capture1._state else capture1.get()
                value_64 = _Cell(value_63)
                value_65 = capture2._value if not capture2._state else capture2.get()
                value_66 = _Cell(value_65)
                value_67 = capture3._value if not capture3._state else capture3.get()
                value_68 = _Cell(value_67)
                value_69 = capture4._value if not capture4._state else capture4.get()
                value_70 = _Cell(value_69)
                value_71 = capture5._value if not capture5._state else capture5.get()
                value_72 = _Cell(value_71)
                value_73 = capture6._value if not capture6._state else capture6.get()
                value_74 = _Cell(value_73)
                value_75 = capture7._value if not capture7._state else capture7.get()
                value_76 = _Cell(value_75)
                value_77 = capture8._value if not capture8._state else capture8.get()
                value_78 = _Cell(value_77)
                value_79 = capture9._value if not capture9._state else capture9.get()
                value_80 = _Cell(value_79)
                value_81 = capture10._value if not capture10._state else capture10.get()
                value_82 = _Cell(value_81)
                value_83 = capture11._value if not capture11._state else capture11.get()
                value_84 = _Cell(value_83)
                value_85 = capture12._value if not capture12._state else capture12.get()
                value_86 = _Cell(value_85)
                value_87 = capture13._value if not capture13._state else capture13.get()
                value_88 = _Cell(value_87)
                value_89 = capture14._value if not capture14._state else capture14.get()
                value_90 = _Cell(value_89)
                value_91 = capture15._value if not capture15._state else capture15.get()
                value_92 = _Cell(value_91)
                value_93 = capture16._value if not capture16._state else capture16.get()
                value_94 = _Cell(value_93)
                value_95 = capture17._value if not capture17._state else capture17.get()
                value_96 = _Cell(value_95)
                value_97 = capture18._value if not capture18._state else capture18.get()
                value_98 = _Cell(value_97)
                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98)
            return _Function(unit_0edd41012b4f.fn_resource_0_mjs_t2p_async_73103_73468_735_a3220165c4, invoke, clone, state._function_code(unit_0edd41012b4f.fn_resource_0_mjs_t2p_async_73103_73468_735_a3220165c4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18,))
        value_99 = value_60(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_21, value_99, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_94369____42654bff21 = False
def fn_resource_0_mjs_t2p_fn_94369____42654bff21(state, local_t2p_l23136_3386a16be5_0, local_t2p_l23137_61b73b961b_1, local_t2p_l23138_a451389dc7_2, local_t2p_l23139_d44d92d2cf_3, local_t2p_l23140_53757d23fa_4, local_t2p_l23141_aac9093778_5, local_t2p_l23142_d0d1555661_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_94369____42654bff21"
    if not _by_value:
        local_t2p_l23136_3386a16be5_0 = local_t2p_l23136_3386a16be5_0._value if not local_t2p_l23136_3386a16be5_0._state else local_t2p_l23136_3386a16be5_0.get()
        local_t2p_l23137_61b73b961b_1 = local_t2p_l23137_61b73b961b_1._value if not local_t2p_l23137_61b73b961b_1._state else local_t2p_l23137_61b73b961b_1.get()
        local_t2p_l23142_d0d1555661_6 = local_t2p_l23142_d0d1555661_6._value if not local_t2p_l23142_d0d1555661_6._state else local_t2p_l23142_d0d1555661_6.get()
    global _linked_fn_resource_0_mjs_t2p_fn_94369____42654bff21, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_94369____42654bff21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_94369____42654bff21 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "grants", False, True)
        local_t2p_l23143_c77bd4356d_8 = value_8
        value_10 = local_t2p_l23142_d0d1555661_6
        value_11 = 0.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = value_13
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = 0.0
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = value_21
            raise _Return(value_22)
        else:
            pass
        value_23 = local_t2p_l23137_61b73b961b_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = local_t2p_l23142_d0d1555661_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l23144_40b6afdc7d_28 = _Cell(value_28)
        value_30 = local_t2p_l23144_40b6afdc7d_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_24, value_25, value_31, "isRecord", True, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        value_34 = not (value_33)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        local_t2p_l23145_d8175a36f6_36 = value_36
        value_38 = local_t2p_l23145_d8175a36f6_36
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_41 = local_t2p_l23145_d8175a36f6_36
            value_40 = value_41
        else:
            value_42 = local_t2p_l23142_d0d1555661_6
            value_43 = "type"
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
            value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_42, value_44, True)
            value_46 = "baseline"
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_47, True)
            value_49 = not (value_48)
            value_50 = value_49
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
            value_40 = value_51
        value_52 = value_40
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
        if value_53:
            value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
            value_55 = "remote access: the injected access snapshot is not a baseline frame"
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
            value_57 = _Cell(value_56)
            value_58 = _Vector([value_57], 1)
            local_t2p_l23146_d776bda405_58 = _Cell(value_58)
            value_60 = local_t2p_l23146_d776bda405_58
            value_61 = value_60
            value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_54, value_61, True)
            raise _Thrown("_exception_e18b50ad06c684", value_62, True)
        else:
            pass
        value_63 = local_t2p_l23142_d0d1555661_6
        value_64 = "owner"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_63, value_65, True)
        value_67 = True
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
        value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_68, True)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l23147_a806f82dda_73 = value_73
            value_75 = local_t2p_l23147_a806f82dda_73
            value_76 = "baseline"
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
            value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_75, "type", value_77, True)
            value_79 = local_t2p_l23147_a806f82dda_73
            value_80 = True
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
            value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_79, "owner", value_81, True)
            value_83 = local_t2p_l23147_a806f82dda_73
            value_84 = value_83
            raise _Return(value_84)
        else:
            pass
        value_85 = local_t2p_l23143_c77bd4356d_8
        value_86 = local_t2p_l23142_d0d1555661_6
        value_87 = "grants"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_86, value_88, True)
        value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_89, True)
        value_91 = local_t2p_l23142_d0d1555661_6
        value_92 = "owner"
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
        value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_91, value_93, True)
        value_95 = False
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
        value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_94, value_96, True)
        value_98 = not (value_97)
        value_99 = value_98
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
        local_t2p_l23148_89fd05c077_100 = _Cell(value_100)
        while True:
            value_102 = True
            if not value_102:
                break
            try:
                value_103 = local_t2p_l23148_89fd05c077_100._value if not local_t2p_l23148_89fd05c077_100._state else local_t2p_l23148_89fd05c077_100.get()
                value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
                value_105 = not (value_104)
                if value_105:
                    def value_106():
                        nonlocal local_t2p_l23136_3386a16be5_0, local_t2p_l23137_61b73b961b_1, local_t2p_l23142_d0d1555661_6
                        value_107 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                        local_t2p_l23149_b42262b74d_107 = value_107
                        value_109 = local_t2p_l23149_b42262b74d_107
                        value_110 = "isArray"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_109, value_111, True)
                        local_t2p_l23150_c4439a4e9c_112 = value_112
                        value_114 = local_t2p_l23149_b42262b74d_107
                        value_115 = local_t2p_l23150_c4439a4e9c_112
                        value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_115, True)
                        local_t2p_l23151_99a867d495_116 = value_116
                        value_118 = local_t2p_l23151_99a867d495_116
                        value_119 = local_t2p_l23149_b42262b74d_107
                        value_120 = local_t2p_l23150_c4439a4e9c_112
                        value_121 = local_t2p_l23143_c77bd4356d_8
                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
                        value_123 = _Cell(value_122)
                        value_124 = _Vector([value_123], 1)
                        local_t2p_l23152_7f911a265f_124 = _Cell(value_124)
                        value_126 = local_t2p_l23152_7f911a265f_124
                        value_127 = value_126
                        value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_118, value_119, value_120, value_127, True)
                        value_129 = value_128
                        value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_129, True)
                        value_131 = not (value_130)
                        value_132 = value_131
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                        local_t2p_l23148_89fd05c077_100._value = value_133
                        local_t2p_l23148_89fd05c077_100._state = 0
                    value_106()
                else:
                    def value_134():
                        nonlocal local_t2p_l23136_3386a16be5_0, local_t2p_l23137_61b73b961b_1, local_t2p_l23142_d0d1555661_6
                        raise _Break()
                    value_134()
                value_135 = local_t2p_l23148_89fd05c077_100._value if not local_t2p_l23148_89fd05c077_100._state else local_t2p_l23148_89fd05c077_100.get()
                value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_135, True)
                value_137 = not (value_136)
                if value_137:
                    def value_138():
                        nonlocal local_t2p_l23136_3386a16be5_0, local_t2p_l23137_61b73b961b_1, local_t2p_l23142_d0d1555661_6
                        value_139 = local_t2p_l23143_c77bd4356d_8
                        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
                        local_t2p_l23153_72bfb177c3_140 = value_140
                        value_142 = local_t2p_l23153_72bfb177c3_140
                        value_143 = "every"
                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                        value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_142, value_144, True)
                        local_t2p_l23154_e717adeee9_145 = value_145
                        value_147 = local_t2p_l23153_72bfb177c3_140
                        value_148 = local_t2p_l23154_e717adeee9_145
                        value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_147, value_148, True)
                        local_t2p_l23155_9a8045f998_149 = value_149
                        value_151 = local_t2p_l23155_9a8045f998_149
                        value_152 = local_t2p_l23153_72bfb177c3_140
                        value_153 = local_t2p_l23154_e717adeee9_145
                        value_154 = local_t2p_l23136_3386a16be5_0
                        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
                        value_156 = _Cell(value_155)
                        value_157 = _Vector([value_156], 1)
                        local_t2p_l23156_9acf2167a8_157 = _Cell(value_157)
                        value_159 = local_t2p_l23156_9acf2167a8_157
                        value_160 = value_159
                        value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_151, value_152, value_153, value_160, True)
                        value_162 = value_161
                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_162, True)
                        value_164 = not (value_163)
                        value_165 = value_164
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_165,))
                        local_t2p_l23148_89fd05c077_100._value = value_166
                        local_t2p_l23148_89fd05c077_100._state = 0
                    value_138()
                else:
                    def value_167():
                        nonlocal local_t2p_l23136_3386a16be5_0, local_t2p_l23137_61b73b961b_1, local_t2p_l23142_d0d1555661_6
                        raise _Break()
                    value_167()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_168 = local_t2p_l23148_89fd05c077_100._value if not local_t2p_l23148_89fd05c077_100._state else local_t2p_l23148_89fd05c077_100.get()
        value_169 = value_168
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_169, True)
        if value_170:
            value_171 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
            value_172 = "remote access: the injected access snapshot carries malformed grants"
            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
            value_174 = _Cell(value_173)
            value_175 = _Vector([value_174], 1)
            local_t2p_l23157_8a75432d86_175 = _Cell(value_175)
            value_177 = local_t2p_l23157_8a75432d86_175
            value_178 = value_177
            value_179 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_171, value_178, True)
            raise _Thrown("_exception_e18b50ad06c684", value_179, True)
        else:
            pass
        value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l23158_8700f2a897_180 = value_180
        value_182 = local_t2p_l23158_8700f2a897_180
        value_183 = "baseline"
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
        value_185 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_182, "type", value_184, True)
        value_186 = local_t2p_l23158_8700f2a897_180
        value_187 = False
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
        value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_186, "owner", value_188, True)
        value_190 = local_t2p_l23158_8700f2a897_180
        value_191 = local_t2p_l23143_c77bd4356d_8
        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191, True)
        value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_190, "grants", value_192, True)
        value_194 = local_t2p_l23158_8700f2a897_180
        value_195 = value_194
        raise _Return(value_195)
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_196)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_98052____cbdad8b65e = False
def fn_resource_0_mjs_t2p_call_98052____cbdad8b65e(state, local_t2p_l23375_3b225a98f1_0, local_t2p_l23376_4f05ddbfe2_1, local_t2p_l23377_5bc709e9b1_2, local_t2p_l23378_4168d8922a_3, local_t2p_l23379_66e63e52c2_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_98052____cbdad8b65e"
    if not _by_value:
        local_t2p_l23375_3b225a98f1_0 = local_t2p_l23375_3b225a98f1_0._value if not local_t2p_l23375_3b225a98f1_0._state else local_t2p_l23375_3b225a98f1_0.get()
        local_t2p_l23376_4f05ddbfe2_1 = local_t2p_l23376_4f05ddbfe2_1._value if not local_t2p_l23376_4f05ddbfe2_1._state else local_t2p_l23376_4f05ddbfe2_1.get()
        local_t2p_l23377_5bc709e9b1_2 = local_t2p_l23377_5bc709e9b1_2._value if not local_t2p_l23377_5bc709e9b1_2._state else local_t2p_l23377_5bc709e9b1_2.get()
        local_t2p_l23379_66e63e52c2_4 = local_t2p_l23379_66e63e52c2_4._value if not local_t2p_l23379_66e63e52c2_4._state else local_t2p_l23379_66e63e52c2_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_98052____cbdad8b65e, unit_62401be5641b
    if not _linked_fn_resource_0_mjs_t2p_call_98052____cbdad8b65e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9e as unit_62401be5641b
        _linked_fn_resource_0_mjs_t2p_call_98052____cbdad8b65e = True
    try:
        value_6 = local_t2p_l23375_3b225a98f1_0
        value_7 = local_t2p_l23379_66e63e52c2_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l23376_4f05ddbfe2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l23377_5bc709e9b1_2
        value_12 = _Cell(value_11)
        value_13 = unit_62401be5641b.fn_resource_0_mjs_t2p_fn_98052____608e3e49f9(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_99603_99603_996_ed657db227 = False
def fn_resource_0_mjs_t2p_async_99603_99603_996_ed657db227(state, local_t2p_l23500_e7a0f1feea_0, local_t2p_l23501_f6e5bce280_1, local_t2p_l23502_a2a24bafdb_2, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_99603_99603_996_ed657db227"
    if not _by_value:
        local_t2p_l23502_a2a24bafdb_2 = local_t2p_l23502_a2a24bafdb_2._value if not local_t2p_l23502_a2a24bafdb_2._state else local_t2p_l23502_a2a24bafdb_2.get()
    global _linked_fn_resource_0_mjs_t2p_async_99603_99603_996_ed657db227, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_99603_99603_996_ed657db227:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_99603_99603_996_ed657db227 = True
    try:
        value_4 = local_t2p_l23502_a2a24bafdb_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_class_expression_1179_00ac11babb = False
def fn_resource_0_mjs_t2p_class_expression_1179_00ac11babb(state):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_1179_00ac11babb"
    global _linked_fn_resource_0_mjs_t2p_class_expression_1179_00ac11babb, unit_5bc69e9fdf3a, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_1179_00ac11babb:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_11 as unit_5bc69e9fdf3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_1179_00ac11babb = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "HarnessError", False, True)
        local_t2p_l31179_3fa4b2b3ca_1 = value_1
        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        local_t2p_l31180_515b1de426_3 = value_3
        value_5 = local_t2p_l31179_3fa4b2b3ca_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l31180_515b1de426_3
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_5bc69e9fdf3a.fn_resource_0_mjs_t2p_construct_117910____a0aa2f2f1c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                return value_9(value_11, value_14)
            return _Function(unit_5bc69e9fdf3a.fn_resource_0_mjs_t2p_construct_117910____a0aa2f2f1c, invoke, clone, state._function_code(unit_5bc69e9fdf3a.fn_resource_0_mjs_t2p_construct_117910____a0aa2f2f1c), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = local_t2p_l31180_515b1de426_3
        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "HarnessError", value_15, value_16, True)
        local_t2p_l31181_650de47d59_17 = value_17
        value_19 = local_t2p_l31181_650de47d59_17
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "prototype", True)
        local_t2p_l31182_f196eb805f_20 = value_20
        value_22 = local_t2p_l31179_3fa4b2b3ca_1
        value_23 = local_t2p_l31181_650de47d59_17
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_23, True)
        value_25 = local_t2p_l31181_650de47d59_17
        value_26 = value_25
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_176891_177176_1_48500c1b62 = False
def fn_resource_0_mjs_t2p_async_176891_177176_1_48500c1b62(state, local_t2p_l36339_ec73520c9b_0, local_t2p_l36340_19bca004a5_1, local_t2p_l36341_6035a9dad6_2, local_t2p_l36342_f2037d77f7_3, local_t2p_l36343_477de0a9f5_4, local_t2p_l36344_2769497bc1_5, local_t2p_l36345_0d4d90221c_6, local_t2p_l36346_7b0568d260_7, local_t2p_l36347_6b7d37872a_8, local_t2p_l36348_a32a7fdc2c_9, local_t2p_l36349_f1a8c3e6e4_10, local_t2p_l36350_9c675b3ebe_11, local_t2p_l36351_985ca3d611_12, local_t2p_l36352_13e56b8c07_13, local_t2p_l36353_b0de9f9d88_14, local_t2p_l36354_e99f148498_15, local_t2p_l36355_34eaf6f3f9_16, local_t2p_l36356_1b538d2b89_17, local_t2p_l36357_5b07887c1f_18, local_t2p_l36358_232c82f6de_19, local_t2p_l36359_abbd44560a_20, local_t2p_l36360_2b52d3e55a_21, local_t2p_l36361_1658d38a55_22, local_t2p_l36362_3ff4b7a456_23, local_t2p_l36363_5849d8276c_24, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_176891_177176_1_48500c1b62"
    if not _by_value:
        local_t2p_l36339_ec73520c9b_0 = local_t2p_l36339_ec73520c9b_0._value if not local_t2p_l36339_ec73520c9b_0._state else local_t2p_l36339_ec73520c9b_0.get()
        local_t2p_l36340_19bca004a5_1 = local_t2p_l36340_19bca004a5_1._value if not local_t2p_l36340_19bca004a5_1._state else local_t2p_l36340_19bca004a5_1.get()
        local_t2p_l36341_6035a9dad6_2 = local_t2p_l36341_6035a9dad6_2._value if not local_t2p_l36341_6035a9dad6_2._state else local_t2p_l36341_6035a9dad6_2.get()
        local_t2p_l36342_f2037d77f7_3 = local_t2p_l36342_f2037d77f7_3._value if not local_t2p_l36342_f2037d77f7_3._state else local_t2p_l36342_f2037d77f7_3.get()
        local_t2p_l36343_477de0a9f5_4 = local_t2p_l36343_477de0a9f5_4._value if not local_t2p_l36343_477de0a9f5_4._state else local_t2p_l36343_477de0a9f5_4.get()
        local_t2p_l36344_2769497bc1_5 = local_t2p_l36344_2769497bc1_5._value if not local_t2p_l36344_2769497bc1_5._state else local_t2p_l36344_2769497bc1_5.get()
        local_t2p_l36345_0d4d90221c_6 = local_t2p_l36345_0d4d90221c_6._value if not local_t2p_l36345_0d4d90221c_6._state else local_t2p_l36345_0d4d90221c_6.get()
        local_t2p_l36346_7b0568d260_7 = local_t2p_l36346_7b0568d260_7._value if not local_t2p_l36346_7b0568d260_7._state else local_t2p_l36346_7b0568d260_7.get()
        local_t2p_l36347_6b7d37872a_8 = local_t2p_l36347_6b7d37872a_8._value if not local_t2p_l36347_6b7d37872a_8._state else local_t2p_l36347_6b7d37872a_8.get()
        local_t2p_l36348_a32a7fdc2c_9 = local_t2p_l36348_a32a7fdc2c_9._value if not local_t2p_l36348_a32a7fdc2c_9._state else local_t2p_l36348_a32a7fdc2c_9.get()
        local_t2p_l36349_f1a8c3e6e4_10 = local_t2p_l36349_f1a8c3e6e4_10._value if not local_t2p_l36349_f1a8c3e6e4_10._state else local_t2p_l36349_f1a8c3e6e4_10.get()
        local_t2p_l36350_9c675b3ebe_11 = local_t2p_l36350_9c675b3ebe_11._value if not local_t2p_l36350_9c675b3ebe_11._state else local_t2p_l36350_9c675b3ebe_11.get()
        local_t2p_l36351_985ca3d611_12 = local_t2p_l36351_985ca3d611_12._value if not local_t2p_l36351_985ca3d611_12._state else local_t2p_l36351_985ca3d611_12.get()
        local_t2p_l36352_13e56b8c07_13 = local_t2p_l36352_13e56b8c07_13._value if not local_t2p_l36352_13e56b8c07_13._state else local_t2p_l36352_13e56b8c07_13.get()
        local_t2p_l36353_b0de9f9d88_14 = local_t2p_l36353_b0de9f9d88_14._value if not local_t2p_l36353_b0de9f9d88_14._state else local_t2p_l36353_b0de9f9d88_14.get()
        local_t2p_l36354_e99f148498_15 = local_t2p_l36354_e99f148498_15._value if not local_t2p_l36354_e99f148498_15._state else local_t2p_l36354_e99f148498_15.get()
        local_t2p_l36355_34eaf6f3f9_16 = local_t2p_l36355_34eaf6f3f9_16._value if not local_t2p_l36355_34eaf6f3f9_16._state else local_t2p_l36355_34eaf6f3f9_16.get()
        local_t2p_l36356_1b538d2b89_17 = local_t2p_l36356_1b538d2b89_17._value if not local_t2p_l36356_1b538d2b89_17._state else local_t2p_l36356_1b538d2b89_17.get()
        local_t2p_l36357_5b07887c1f_18 = local_t2p_l36357_5b07887c1f_18._value if not local_t2p_l36357_5b07887c1f_18._state else local_t2p_l36357_5b07887c1f_18.get()
        local_t2p_l36358_232c82f6de_19 = local_t2p_l36358_232c82f6de_19._value if not local_t2p_l36358_232c82f6de_19._state else local_t2p_l36358_232c82f6de_19.get()
        local_t2p_l36359_abbd44560a_20 = local_t2p_l36359_abbd44560a_20._value if not local_t2p_l36359_abbd44560a_20._state else local_t2p_l36359_abbd44560a_20.get()
        local_t2p_l36360_2b52d3e55a_21 = local_t2p_l36360_2b52d3e55a_21._value if not local_t2p_l36360_2b52d3e55a_21._state else local_t2p_l36360_2b52d3e55a_21.get()
        local_t2p_l36361_1658d38a55_22 = local_t2p_l36361_1658d38a55_22._value if not local_t2p_l36361_1658d38a55_22._state else local_t2p_l36361_1658d38a55_22.get()
        local_t2p_l36362_3ff4b7a456_23 = local_t2p_l36362_3ff4b7a456_23._value if not local_t2p_l36362_3ff4b7a456_23._state else local_t2p_l36362_3ff4b7a456_23.get()
        local_t2p_l36363_5849d8276c_24 = local_t2p_l36363_5849d8276c_24._value if not local_t2p_l36363_5849d8276c_24._state else local_t2p_l36363_5849d8276c_24.get()
    global _linked_fn_resource_0_mjs_t2p_async_176891_177176_1_48500c1b62, unit_a28d0c353178, unit_ca2973e4832c
    if not _linked_fn_resource_0_mjs_t2p_async_176891_177176_1_48500c1b62:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_fa as unit_ca2973e4832c
        _linked_fn_resource_0_mjs_t2p_async_176891_177176_1_48500c1b62 = True
    try:
        value_26 = local_t2p_l36363_5849d8276c_24
        value_27 = local_t2p_l36363_5849d8276c_24
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_27, True)
        value_29 = local_t2p_l36339_ec73520c9b_0
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l36340_19bca004a5_1
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l36341_6035a9dad6_2
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l36342_f2037d77f7_3
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l36343_477de0a9f5_4
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l36344_2769497bc1_5
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l36345_0d4d90221c_6
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l36346_7b0568d260_7
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l36347_6b7d37872a_8
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l36348_a32a7fdc2c_9
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l36349_f1a8c3e6e4_10
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l36350_9c675b3ebe_11
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l36351_985ca3d611_12
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l36352_13e56b8c07_13
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l36353_b0de9f9d88_14
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l36354_e99f148498_15
        value_60 = _Cell(value_59)
        value_61 = local_t2p_l36355_34eaf6f3f9_16
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l36356_1b538d2b89_17
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l36357_5b07887c1f_18
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l36358_232c82f6de_19
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l36359_abbd44560a_20
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l36360_2b52d3e55a_21
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l36361_1658d38a55_22
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l36362_3ff4b7a456_23
        value_76 = _Cell(value_75)
        def value_77(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18, capture19, capture20, capture21, capture22, capture23):
            def invoke(argument24):
                return unit_ca2973e4832c.fn_resource_0_mjs_t2p_async_176891_177169_1_41a6f490e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18, capture19, capture20, capture21, capture22, capture23, _Cell(argument24))
            def clone():
                value_78 = capture0._value if not capture0._state else capture0.get()
                value_79 = _Cell(value_78)
                value_80 = capture1._value if not capture1._state else capture1.get()
                value_81 = _Cell(value_80)
                value_82 = capture2._value if not capture2._state else capture2.get()
                value_83 = _Cell(value_82)
                value_84 = capture3._value if not capture3._state else capture3.get()
                value_85 = _Cell(value_84)
                value_86 = capture4._value if not capture4._state else capture4.get()
                value_87 = _Cell(value_86)
                value_88 = capture5._value if not capture5._state else capture5.get()
                value_89 = _Cell(value_88)
                value_90 = capture6._value if not capture6._state else capture6.get()
                value_91 = _Cell(value_90)
                value_92 = capture7._value if not capture7._state else capture7.get()
                value_93 = _Cell(value_92)
                value_94 = capture8._value if not capture8._state else capture8.get()
                value_95 = _Cell(value_94)
                value_96 = capture9._value if not capture9._state else capture9.get()
                value_97 = _Cell(value_96)
                value_98 = capture10._value if not capture10._state else capture10.get()
                value_99 = _Cell(value_98)
                value_100 = capture11._value if not capture11._state else capture11.get()
                value_101 = _Cell(value_100)
                value_102 = capture12._value if not capture12._state else capture12.get()
                value_103 = _Cell(value_102)
                value_104 = capture13._value if not capture13._state else capture13.get()
                value_105 = _Cell(value_104)
                value_106 = capture14._value if not capture14._state else capture14.get()
                value_107 = _Cell(value_106)
                value_108 = capture15._value if not capture15._state else capture15.get()
                value_109 = _Cell(value_108)
                value_110 = capture16._value if not capture16._state else capture16.get()
                value_111 = _Cell(value_110)
                value_112 = capture17._value if not capture17._state else capture17.get()
                value_113 = _Cell(value_112)
                value_114 = capture18._value if not capture18._state else capture18.get()
                value_115 = _Cell(value_114)
                value_116 = capture19._value if not capture19._state else capture19.get()
                value_117 = _Cell(value_116)
                value_118 = capture20._value if not capture20._state else capture20.get()
                value_119 = _Cell(value_118)
                value_120 = capture21._value if not capture21._state else capture21.get()
                value_121 = _Cell(value_120)
                value_122 = capture22._value if not capture22._state else capture22.get()
                value_123 = _Cell(value_122)
                value_124 = capture23._value if not capture23._state else capture23.get()
                value_125 = _Cell(value_124)
                return value_77(value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125)
            return _Function(unit_ca2973e4832c.fn_resource_0_mjs_t2p_async_176891_177169_1_41a6f490e1, invoke, clone, state._function_code(unit_ca2973e4832c.fn_resource_0_mjs_t2p_async_176891_177169_1_41a6f490e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, capture17, capture18, capture19, capture20, capture21, capture22, capture23,))
        value_126 = value_77(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76)
        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_26, value_28, value_126, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_214998_215074_2_b0cf2a156a = False
def fn_resource_0_mjs_t2p_async_214998_215074_2_b0cf2a156a(state, local_t2p_l50974_9e942ac72d_0, local_t2p_l50975_2cfaffb437_1, local_t2p_l50976_e8caa0cdfc_2, local_t2p_l50977_d02461e65e_3, local_t2p_l50978_add1a9ad2f_4, local_t2p_l50979_09e35096d9_5, local_t2p_l50980_776787104f_6, local_t2p_l50981_7f268d80da_7, local_t2p_l50982_10b41a6dcf_8, local_t2p_l50983_eacc8a3c44_9, local_t2p_l50984_b249affd39_10, local_t2p_l50985_69efb70682_11, local_t2p_l50986_50d0159eee_12, local_t2p_l50987_d8fd7024b7_13, local_t2p_l50988_a57b039011_14, local_t2p_l50989_0375443bfa_15, local_t2p_l50990_344061aaad_16, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_214998_215074_2_b0cf2a156a"
    if not _by_value:
        local_t2p_l50974_9e942ac72d_0 = local_t2p_l50974_9e942ac72d_0._value if not local_t2p_l50974_9e942ac72d_0._state else local_t2p_l50974_9e942ac72d_0.get()
        local_t2p_l50975_2cfaffb437_1 = local_t2p_l50975_2cfaffb437_1._value if not local_t2p_l50975_2cfaffb437_1._state else local_t2p_l50975_2cfaffb437_1.get()
        local_t2p_l50976_e8caa0cdfc_2 = local_t2p_l50976_e8caa0cdfc_2._value if not local_t2p_l50976_e8caa0cdfc_2._state else local_t2p_l50976_e8caa0cdfc_2.get()
        local_t2p_l50977_d02461e65e_3 = local_t2p_l50977_d02461e65e_3._value if not local_t2p_l50977_d02461e65e_3._state else local_t2p_l50977_d02461e65e_3.get()
        local_t2p_l50978_add1a9ad2f_4 = local_t2p_l50978_add1a9ad2f_4._value if not local_t2p_l50978_add1a9ad2f_4._state else local_t2p_l50978_add1a9ad2f_4.get()
        local_t2p_l50979_09e35096d9_5 = local_t2p_l50979_09e35096d9_5._value if not local_t2p_l50979_09e35096d9_5._state else local_t2p_l50979_09e35096d9_5.get()
        local_t2p_l50980_776787104f_6 = local_t2p_l50980_776787104f_6._value if not local_t2p_l50980_776787104f_6._state else local_t2p_l50980_776787104f_6.get()
        local_t2p_l50981_7f268d80da_7 = local_t2p_l50981_7f268d80da_7._value if not local_t2p_l50981_7f268d80da_7._state else local_t2p_l50981_7f268d80da_7.get()
        local_t2p_l50982_10b41a6dcf_8 = local_t2p_l50982_10b41a6dcf_8._value if not local_t2p_l50982_10b41a6dcf_8._state else local_t2p_l50982_10b41a6dcf_8.get()
        local_t2p_l50983_eacc8a3c44_9 = local_t2p_l50983_eacc8a3c44_9._value if not local_t2p_l50983_eacc8a3c44_9._state else local_t2p_l50983_eacc8a3c44_9.get()
        local_t2p_l50984_b249affd39_10 = local_t2p_l50984_b249affd39_10._value if not local_t2p_l50984_b249affd39_10._state else local_t2p_l50984_b249affd39_10.get()
        local_t2p_l50985_69efb70682_11 = local_t2p_l50985_69efb70682_11._value if not local_t2p_l50985_69efb70682_11._state else local_t2p_l50985_69efb70682_11.get()
        local_t2p_l50986_50d0159eee_12 = local_t2p_l50986_50d0159eee_12._value if not local_t2p_l50986_50d0159eee_12._state else local_t2p_l50986_50d0159eee_12.get()
        local_t2p_l50987_d8fd7024b7_13 = local_t2p_l50987_d8fd7024b7_13._value if not local_t2p_l50987_d8fd7024b7_13._state else local_t2p_l50987_d8fd7024b7_13.get()
        local_t2p_l50988_a57b039011_14 = local_t2p_l50988_a57b039011_14._value if not local_t2p_l50988_a57b039011_14._state else local_t2p_l50988_a57b039011_14.get()
        local_t2p_l50989_0375443bfa_15 = local_t2p_l50989_0375443bfa_15._value if not local_t2p_l50989_0375443bfa_15._state else local_t2p_l50989_0375443bfa_15.get()
        local_t2p_l50990_344061aaad_16 = local_t2p_l50990_344061aaad_16._value if not local_t2p_l50990_344061aaad_16._state else local_t2p_l50990_344061aaad_16.get()
    global _linked_fn_resource_0_mjs_t2p_async_214998_215074_2_b0cf2a156a, unit_61808cec2129, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_214998_215074_2_b0cf2a156a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_ab as unit_61808cec2129
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_214998_215074_2_b0cf2a156a = True
    try:
        value_18 = local_t2p_l50990_344061aaad_16
        value_19 = local_t2p_l50974_9e942ac72d_0
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l50975_2cfaffb437_1
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l50976_e8caa0cdfc_2
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l50977_d02461e65e_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l50978_add1a9ad2f_4
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l50979_09e35096d9_5
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l50980_776787104f_6
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l50981_7f268d80da_7
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l50982_10b41a6dcf_8
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l50983_eacc8a3c44_9
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l50984_b249affd39_10
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l50985_69efb70682_11
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l50986_50d0159eee_12
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l50987_d8fd7024b7_13
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l50988_a57b039011_14
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l50989_0375443bfa_15
        value_50 = _Cell(value_49)
        def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15):
            def invoke(argument16):
                return unit_61808cec2129.fn_resource_0_mjs_t2p_async_214998_214992_2_1382226263(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, _Cell(argument16))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                value_54 = capture1._value if not capture1._state else capture1.get()
                value_55 = _Cell(value_54)
                value_56 = capture2._value if not capture2._state else capture2.get()
                value_57 = _Cell(value_56)
                value_58 = capture3._value if not capture3._state else capture3.get()
                value_59 = _Cell(value_58)
                value_60 = capture4._value if not capture4._state else capture4.get()
                value_61 = _Cell(value_60)
                value_62 = capture5._value if not capture5._state else capture5.get()
                value_63 = _Cell(value_62)
                value_64 = capture6._value if not capture6._state else capture6.get()
                value_65 = _Cell(value_64)
                value_66 = capture7._value if not capture7._state else capture7.get()
                value_67 = _Cell(value_66)
                value_68 = capture8._value if not capture8._state else capture8.get()
                value_69 = _Cell(value_68)
                value_70 = capture9._value if not capture9._state else capture9.get()
                value_71 = _Cell(value_70)
                value_72 = capture10._value if not capture10._state else capture10.get()
                value_73 = _Cell(value_72)
                value_74 = capture11._value if not capture11._state else capture11.get()
                value_75 = _Cell(value_74)
                value_76 = capture12._value if not capture12._state else capture12.get()
                value_77 = _Cell(value_76)
                value_78 = capture13._value if not capture13._state else capture13.get()
                value_79 = _Cell(value_78)
                value_80 = capture14._value if not capture14._state else capture14.get()
                value_81 = _Cell(value_80)
                value_82 = capture15._value if not capture15._state else capture15.get()
                value_83 = _Cell(value_82)
                return value_51(value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83)
            return _Function(unit_61808cec2129.fn_resource_0_mjs_t2p_async_214998_214992_2_1382226263, invoke, clone, state._function_code(unit_61808cec2129.fn_resource_0_mjs_t2p_async_214998_214992_2_1382226263), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15,))
        value_84 = value_51(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50)
        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_18, value_84, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_226184_226346_2_d6d58cf81e = False
def fn_resource_0_mjs_t2p_async_226184_226346_2_d6d58cf81e(state, local_t2p_l55185_bb04ccb64d_0, local_t2p_l55186_dcf175ea34_1, local_t2p_l55187_a67fc93c82_2, local_t2p_l55188_8cac3405e0_3, local_t2p_l55189_50e60a0b4b_4, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_226184_226346_2_d6d58cf81e"
    if not _by_value:
        local_t2p_l55185_bb04ccb64d_0 = local_t2p_l55185_bb04ccb64d_0._value if not local_t2p_l55185_bb04ccb64d_0._state else local_t2p_l55185_bb04ccb64d_0.get()
        local_t2p_l55186_dcf175ea34_1 = local_t2p_l55186_dcf175ea34_1._value if not local_t2p_l55186_dcf175ea34_1._state else local_t2p_l55186_dcf175ea34_1.get()
        local_t2p_l55187_a67fc93c82_2 = local_t2p_l55187_a67fc93c82_2._value if not local_t2p_l55187_a67fc93c82_2._state else local_t2p_l55187_a67fc93c82_2.get()
        local_t2p_l55188_8cac3405e0_3 = local_t2p_l55188_8cac3405e0_3._value if not local_t2p_l55188_8cac3405e0_3._state else local_t2p_l55188_8cac3405e0_3.get()
        local_t2p_l55189_50e60a0b4b_4 = local_t2p_l55189_50e60a0b4b_4._value if not local_t2p_l55189_50e60a0b4b_4._state else local_t2p_l55189_50e60a0b4b_4.get()
    global _linked_fn_resource_0_mjs_t2p_async_226184_226346_2_d6d58cf81e, unit_07ca74ef2e24, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_226184_226346_2_d6d58cf81e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_08 as unit_07ca74ef2e24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_226184_226346_2_d6d58cf81e = True
    try:
        value_6 = local_t2p_l55189_50e60a0b4b_4
        value_7 = local_t2p_l55189_50e60a0b4b_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "result_226216", True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_8, True)
        value_10 = local_t2p_l55189_50e60a0b4b_4
        value_11 = local_t2p_l55185_bb04ccb64d_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l55186_dcf175ea34_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l55187_a67fc93c82_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l55188_8cac3405e0_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_07ca74ef2e24.fn_resource_0_mjs_t2p_async_226184_226339_2_1ec3fb8d94(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                return value_19(value_21, value_23, value_25, value_27)
            return _Function(unit_07ca74ef2e24.fn_resource_0_mjs_t2p_async_226184_226339_2_1ec3fb8d94, invoke, clone, state._function_code(unit_07ca74ef2e24.fn_resource_0_mjs_t2p_async_226184_226339_2_1ec3fb8d94), (state, capture0, capture1, capture2, capture3,))
        value_28 = value_19(value_12, value_14, value_16, value_18)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_226513_226507_2_894cd4a1d1 = False
def fn_resource_0_mjs_t2p_async_226513_226507_2_894cd4a1d1(state, local_t2p_l55339_752f75bb69_0, local_t2p_l55340_9cee8d9006_1, local_t2p_l55341_2a0899f09b_2, local_t2p_l55342_450d3a4971_3, local_t2p_l55343_f1b423f9e6_4, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_226513_226507_2_894cd4a1d1"
    if not _by_value:
        local_t2p_l55343_f1b423f9e6_4 = local_t2p_l55343_f1b423f9e6_4._value if not local_t2p_l55343_f1b423f9e6_4._state else local_t2p_l55343_f1b423f9e6_4.get()
    global _linked_fn_resource_0_mjs_t2p_async_226513_226507_2_894cd4a1d1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_226513_226507_2_894cd4a1d1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_226513_226507_2_894cd4a1d1 = True
    try:
        value_6 = local_t2p_l55343_f1b423f9e6_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_229032_229221_2_6ab02df8dc = False
def fn_resource_0_mjs_t2p_async_229032_229221_2_6ab02df8dc(state, local_t2p_l56335_913d0c5c37_0, local_t2p_l56336_7ed1ee836e_1, local_t2p_l56337_12c5052342_2, local_t2p_l56338_1f438f88fe_3, local_t2p_l56339_d5f5896929_4, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_229032_229221_2_6ab02df8dc"
    if not _by_value:
        local_t2p_l56335_913d0c5c37_0 = local_t2p_l56335_913d0c5c37_0._value if not local_t2p_l56335_913d0c5c37_0._state else local_t2p_l56335_913d0c5c37_0.get()
        local_t2p_l56336_7ed1ee836e_1 = local_t2p_l56336_7ed1ee836e_1._value if not local_t2p_l56336_7ed1ee836e_1._state else local_t2p_l56336_7ed1ee836e_1.get()
        local_t2p_l56337_12c5052342_2 = local_t2p_l56337_12c5052342_2._value if not local_t2p_l56337_12c5052342_2._state else local_t2p_l56337_12c5052342_2.get()
        local_t2p_l56338_1f438f88fe_3 = local_t2p_l56338_1f438f88fe_3._value if not local_t2p_l56338_1f438f88fe_3._state else local_t2p_l56338_1f438f88fe_3.get()
        local_t2p_l56339_d5f5896929_4 = local_t2p_l56339_d5f5896929_4._value if not local_t2p_l56339_d5f5896929_4._state else local_t2p_l56339_d5f5896929_4.get()
    global _linked_fn_resource_0_mjs_t2p_async_229032_229221_2_6ab02df8dc, unit_7bd860b585bd, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_229032_229221_2_6ab02df8dc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8b as unit_7bd860b585bd
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_229032_229221_2_6ab02df8dc = True
    try:
        value_6 = local_t2p_l56339_d5f5896929_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, "archived_229282", "archived", False, True)
        value_8 = local_t2p_l56339_d5f5896929_4
        value_9 = local_t2p_l56335_913d0c5c37_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l56336_7ed1ee836e_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l56337_12c5052342_2
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l56338_1f438f88fe_3
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_7bd860b585bd.fn_resource_0_mjs_t2p_async_229032_229222_2_22f3a82cd3(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                value_24 = capture3._value if not capture3._state else capture3.get()
                value_25 = _Cell(value_24)
                return value_17(value_19, value_21, value_23, value_25)
            return _Function(unit_7bd860b585bd.fn_resource_0_mjs_t2p_async_229032_229222_2_22f3a82cd3, invoke, clone, state._function_code(unit_7bd860b585bd.fn_resource_0_mjs_t2p_async_229032_229222_2_22f3a82cd3), (state, capture0, capture1, capture2, capture3,))
        value_26 = value_17(value_10, value_12, value_14, value_16)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_method_232076____027dbcdcd8 = False
def fn_resource_0_mjs_t2p_method_232076____027dbcdcd8(state, local_t2p_l57013_cd1f5d84c4_0, local_t2p_l57014_aa41ea376f_1, local_t2p_l57015_fa61d9dbce_2, local_t2p_l57016_868671ae71_3, local_t2p_l57017_9345c71d12_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_method_232076____027dbcdcd8"
    if not _by_value:
        local_t2p_l57017_9345c71d12_4 = local_t2p_l57017_9345c71d12_4._value if not local_t2p_l57017_9345c71d12_4._state else local_t2p_l57017_9345c71d12_4.get()
    global _linked_fn_resource_0_mjs_t2p_method_232076____027dbcdcd8, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_method_232076____027dbcdcd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_method_232076____027dbcdcd8 = True
    try:
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l57018_263366a9a5_6 = value_6
        value_8 = local_t2p_l57018_263366a9a5_6
        value_9 = local_t2p_l57017_9345c71d12_4
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "items", True)
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "items", value_10, True)
        value_12 = local_t2p_l57018_263366a9a5_6
        value_13 = local_t2p_l57017_9345c71d12_4
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "archivedSessionIds", True)
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "archivedSessionIds", value_14, True)
        value_16 = local_t2p_l57018_263366a9a5_6
        value_17 = local_t2p_l57017_9345c71d12_4
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "pinnedSessionIds", True)
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "pinnedSessionIds", value_18, True)
        value_20 = local_t2p_l57018_263366a9a5_6
        value_21 = local_t2p_l57017_9345c71d12_4
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "state", True)
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "state", value_22, True)
        value_24 = local_t2p_l57018_263366a9a5_6
        value_25 = local_t2p_l57017_9345c71d12_4
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "phase", True)
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "phase", value_26, True)
        value_28 = local_t2p_l57018_263366a9a5_6
        value_29 = local_t2p_l57017_9345c71d12_4
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "error", True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "error", value_30, True)
        value_32 = local_t2p_l57018_263366a9a5_6
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_242414_242408_2_4cad51f925 = False
def fn_resource_0_mjs_t2p_async_242414_242408_2_4cad51f925(state, local_t2p_l59182_db4a54b32b_0, local_t2p_l59183_d40a770b8a_1, local_t2p_l59184_d9530d7c20_2, local_t2p_l59185_cde22c62af_3, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_242414_242408_2_4cad51f925"
    if not _by_value:
        local_t2p_l59185_cde22c62af_3 = local_t2p_l59185_cde22c62af_3._value if not local_t2p_l59185_cde22c62af_3._state else local_t2p_l59185_cde22c62af_3.get()
    global _linked_fn_resource_0_mjs_t2p_async_242414_242408_2_4cad51f925, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_242414_242408_2_4cad51f925:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_242414_242408_2_4cad51f925 = True
    try:
        value_5 = local_t2p_l59185_cde22c62af_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_243715_244003_2_1efa9c93ab = False
def fn_resource_0_mjs_t2p_async_243715_244003_2_1efa9c93ab(state, local_t2p_l59670_7c30415a8a_0, local_t2p_l59671_e581da5339_1, local_t2p_l59672_d80e6a61f1_2, local_t2p_l59673_616d96b4dd_3, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_243715_244003_2_1efa9c93ab"
    if not _by_value:
        local_t2p_l59670_7c30415a8a_0 = local_t2p_l59670_7c30415a8a_0._value if not local_t2p_l59670_7c30415a8a_0._state else local_t2p_l59670_7c30415a8a_0.get()
        local_t2p_l59671_e581da5339_1 = local_t2p_l59671_e581da5339_1._value if not local_t2p_l59671_e581da5339_1._state else local_t2p_l59671_e581da5339_1.get()
        local_t2p_l59672_d80e6a61f1_2 = local_t2p_l59672_d80e6a61f1_2._value if not local_t2p_l59672_d80e6a61f1_2._state else local_t2p_l59672_d80e6a61f1_2.get()
        local_t2p_l59673_616d96b4dd_3 = local_t2p_l59673_616d96b4dd_3._value if not local_t2p_l59673_616d96b4dd_3._state else local_t2p_l59673_616d96b4dd_3.get()
    global _linked_fn_resource_0_mjs_t2p_async_243715_244003_2_1efa9c93ab, unit_73e301235121, unit_9cf40e83cb9a, unit_a1aecfdd0986, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_243715_244003_2_1efa9c93ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c7 as unit_a1aecfdd0986
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_243715_244003_2_1efa9c93ab = True
    try:
        value_5 = local_t2p_l59673_616d96b4dd_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_7 = "ScriptRealm globals are not extensible"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l59674_0619994baa_10 = _Cell(value_10)
        value_12 = local_t2p_l59674_0619994baa_10
        value_13 = value_12
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_13, True)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_14, True)
        value_16 = local_t2p_l59673_616d96b4dd_3
        value_17 = local_t2p_l59670_7c30415a8a_0
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l59671_e581da5339_1
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l59672_d80e6a61f1_2
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_a1aecfdd0986.fn_resource_0_mjs_t2p_async_243715_243997_2_cebb57c2d4(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                return value_23(value_25, value_27, value_29)
            return _Function(unit_a1aecfdd0986.fn_resource_0_mjs_t2p_async_243715_243997_2_cebb57c2d4, invoke, clone, state._function_code(unit_a1aecfdd0986.fn_resource_0_mjs_t2p_async_243715_243997_2_cebb57c2d4), (state, capture0, capture1, capture2,))
        value_30 = value_23(value_18, value_20, value_22)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_method_245660____6902720bee = False
def fn_resource_0_mjs_t2p_method_245660____6902720bee(state, local_t2p_l60074_eb5f5b3613_0, local_t2p_l60075_b6abb4efe5_1, local_t2p_l60076_af466d3d13_2, local_t2p_l60077_20d308ddbc_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_method_245660____6902720bee"
    if not _by_value:
        local_t2p_l60075_b6abb4efe5_1 = local_t2p_l60075_b6abb4efe5_1._value if not local_t2p_l60075_b6abb4efe5_1._state else local_t2p_l60075_b6abb4efe5_1.get()
        local_t2p_l60077_20d308ddbc_3 = local_t2p_l60077_20d308ddbc_3._value if not local_t2p_l60077_20d308ddbc_3._state else local_t2p_l60077_20d308ddbc_3.get()
    global _linked_fn_resource_0_mjs_t2p_method_245660____6902720bee, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_method_245660____6902720bee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_method_245660____6902720bee = True
    try:
        value_5 = local_t2p_l60077_20d308ddbc_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "disposal", True)
        value_7 = 0.0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = value_9
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l60077_20d308ddbc_3
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "disposal", True)
            raise _Return(value_17)
        else:
            pass
        value_18 = None
        try:
            try:
                value_20 = local_t2p_l60077_20d308ddbc_3
                local_t2p_l60078_76c9d59ed8_20 = value_20
                value_22 = local_t2p_l60078_76c9d59ed8_20
                value_23 = "close"
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
                local_t2p_l60079_92d4d63328_25 = value_25
                value_27 = local_t2p_l60078_76c9d59ed8_20
                value_28 = local_t2p_l60079_92d4d63328_25
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
                local_t2p_l60080_bc93e31128_29 = value_29
                value_31 = local_t2p_l60080_bc93e31128_29
                value_32 = local_t2p_l60078_76c9d59ed8_20
                value_33 = local_t2p_l60079_92d4d63328_25
                value_34 = _Vector([], 0)
                local_t2p_l60081_6fd109cd1f_34 = _Cell(value_34)
                value_36 = local_t2p_l60081_6fd109cd1f_34
                value_37 = value_36
                value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_37, True)
                value_39 = value_38
                value_40 = local_t2p_l60077_20d308ddbc_3
                local_t2p_l60082_e983875a96_40 = value_40
                value_42 = "disposal"
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                local_t2p_l60083_ae808b33ef_43 = value_43
                def value_45():
                    nonlocal local_t2p_l60075_b6abb4efe5_1, local_t2p_l60077_20d308ddbc_3
                    value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
                    local_t2p_l60084_4582870d93_46 = value_46
                    value_48 = local_t2p_l60084_4582870d93_46
                    value_49 = "resolve"
                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                    value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
                    local_t2p_l60085_7ef3fe654b_51 = value_51
                    value_53 = local_t2p_l60084_4582870d93_46
                    value_54 = local_t2p_l60085_7ef3fe654b_51
                    value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
                    local_t2p_l60086_b477c4fbd6_55 = value_55
                    value_57 = local_t2p_l60086_b477c4fbd6_55
                    value_58 = local_t2p_l60084_4582870d93_46
                    value_59 = local_t2p_l60085_7ef3fe654b_51
                    value_60 = _Vector([], 0)
                    local_t2p_l60087_2a49ed5fa6_60 = _Cell(value_60)
                    value_62 = local_t2p_l60087_2a49ed5fa6_60
                    value_63 = value_62
                    value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_63, True)
                    value_65 = value_64
                    return value_65
                value_66 = value_45()
                local_t2p_l60088_6c2868fb2c_66 = value_66
                value_68 = local_t2p_l60082_e983875a96_40
                value_69 = local_t2p_l60083_ae808b33ef_43
                value_70 = local_t2p_l60088_6c2868fb2c_66
                value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_69, value_70, True, True)
                value_72 = local_t2p_l60088_6c2868fb2c_66
                value_73 = value_72
                value_74 = value_73
            except _Thrown as value_19:
                if value_19.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l60089_7e559ec3bc_74 = _Cell(value_19.value)
                    value_76 = local_t2p_l60077_20d308ddbc_3
                    local_t2p_l60090_6ea29919c0_76 = value_76
                    value_78 = "disposal"
                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                    local_t2p_l60091_84c9598060_79 = value_79
                    def value_81():
                        nonlocal local_t2p_l60075_b6abb4efe5_1, local_t2p_l60077_20d308ddbc_3
                        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
                        local_t2p_l60092_117029ecd0_82 = value_82
                        value_84 = local_t2p_l60092_117029ecd0_82
                        value_85 = "reject"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_84, value_86, True)
                        local_t2p_l60093_3ad215c473_87 = value_87
                        value_89 = local_t2p_l60092_117029ecd0_82
                        value_90 = local_t2p_l60093_3ad215c473_87
                        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_89, value_90, True)
                        local_t2p_l60094_a2a7926f46_91 = value_91
                        value_93 = local_t2p_l60094_a2a7926f46_91
                        value_94 = local_t2p_l60092_117029ecd0_82
                        value_95 = local_t2p_l60093_3ad215c473_87
                        value_96 = local_t2p_l60075_b6abb4efe5_1
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_97, "ScriptRealmError", True)
                        value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l60095_4d2e4c70f6_99 = value_99
                        value_101 = local_t2p_l60095_4d2e4c70f6_99
                        value_102 = "dispose"
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_101, "stage", value_103, True)
                        value_105 = local_t2p_l60095_4d2e4c70f6_99
                        value_106 = local_t2p_l60077_20d308ddbc_3
                        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "id", True)
                        value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_105, "realmId", value_107, True)
                        value_109 = local_t2p_l60095_4d2e4c70f6_99
                        value_110 = "script-realms: could not dispose "
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                        local_t2p_l60096_72fc07a601_112 = value_112
                        value_114 = local_t2p_l60096_72fc07a601_112
                        value_115 = "stringify"
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                        value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_114, value_116, True)
                        local_t2p_l60097_4e9a4fb9f5_117 = value_117
                        value_119 = local_t2p_l60096_72fc07a601_112
                        value_120 = local_t2p_l60097_4e9a4fb9f5_117
                        value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_119, value_120, True)
                        local_t2p_l60098_ca21562831_121 = value_121
                        value_123 = local_t2p_l60098_ca21562831_121
                        value_124 = local_t2p_l60096_72fc07a601_112
                        value_125 = local_t2p_l60097_4e9a4fb9f5_117
                        def value_126():
                            nonlocal local_t2p_l60075_b6abb4efe5_1, local_t2p_l60077_20d308ddbc_3
                            value_127 = local_t2p_l60077_20d308ddbc_3
                            value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, "id", True)
                            value_129 = _Cell(value_128)
                            value_130 = _Vector([value_129], 1)
                            local_t2p_l60099_d64fa41d78_130 = _Cell(value_130)
                            value_132 = local_t2p_l60099_d64fa41d78_130
                            value_133 = value_132
                            return value_133
                        value_134 = value_126()
                        value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_123, value_124, value_125, value_134, True)
                        value_136 = value_135
                        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_136, True)
                        value_138 = ""
                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_137, value_139, True)
                        value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_111, value_140, True)
                        value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "message", value_141, True)
                        value_143 = local_t2p_l60095_4d2e4c70f6_99
                        value_144 = local_t2p_l60089_7e559ec3bc_74._value if not local_t2p_l60089_7e559ec3bc_74._state else local_t2p_l60089_7e559ec3bc_74.get()
                        value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, "cause", value_144, True)
                        value_146 = local_t2p_l60095_4d2e4c70f6_99
                        value_147 = value_146
                        value_148 = _Cell(value_147)
                        value_149 = _Vector([value_148], 1)
                        local_t2p_l60100_21a468d78d_149 = _Cell(value_149)
                        value_151 = local_t2p_l60100_21a468d78d_149
                        value_152 = value_151
                        value_153 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_98, value_152, True)
                        value_154 = _Cell(value_153)
                        value_155 = _Vector([value_154], 1)
                        local_t2p_l60101_d4f1127c1b_155 = _Cell(value_155)
                        value_157 = local_t2p_l60101_d4f1127c1b_155
                        value_158 = value_157
                        value_159 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_93, value_94, value_95, value_158, True)
                        value_160 = value_159
                        local_t2p_l60102_4d06fd692a_160 = value_160
                        value_162 = local_t2p_l60090_6ea29919c0_76
                        value_163 = local_t2p_l60091_84c9598060_79
                        value_164 = local_t2p_l60102_4d06fd692a_160
                        value_165 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_162, value_163, value_164, True, True)
                        value_166 = local_t2p_l60102_4d06fd692a_160
                        value_167 = value_166
                        return value_167
                    value_168 = value_81()
                    value_169 = value_168
                else:
                    raise
        except BaseException as value_19:
            value_18 = value_19
        if not isinstance(value_18, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_18):
                    pass
            except BaseException as value_19:
                value_18 = value_19
        if value_18 is not None:
            raise value_18
        value_170 = local_t2p_l60077_20d308ddbc_3
        value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_170, "disposal", True)
        raise _Return(value_171)
        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_172)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_284097_285828_2_6e15ecda35 = False
def fn_resource_0_mjs_t2p_async_284097_285828_2_6e15ecda35(state, local_t2p_l62259_77db2a0f80_0, local_t2p_l62260_ef04dbf9ef_1, local_t2p_l62261_4b3d25c550_2, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_284097_285828_2_6e15ecda35"
    if not _by_value:
        local_t2p_l62261_4b3d25c550_2 = local_t2p_l62261_4b3d25c550_2._value if not local_t2p_l62261_4b3d25c550_2._state else local_t2p_l62261_4b3d25c550_2.get()
    global _linked_fn_resource_0_mjs_t2p_async_284097_285828_2_6e15ecda35, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_284097_285828_2_6e15ecda35:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_284097_285828_2_6e15ecda35 = True
    try:
        value_4 = local_t2p_l62261_4b3d25c550_2
        value_5 = local_t2p_l62261_4b3d25c550_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_278719_279773_2_6f2db57416 = False
def fn_resource_0_mjs_t2p_async_278719_279773_2_6f2db57416(state, local_t2p_l66865_a1f60b60f6_0, local_t2p_l66866_ed52955b73_1, local_t2p_l66867_953e7786c1_2, local_t2p_l66868_7412bd981d_3, local_t2p_l66869_5f4b840093_4, local_t2p_l66870_5d1baa4be4_5, local_t2p_l66871_c8a0169e0c_6, local_t2p_l66872_55dc24490c_7, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_278719_279773_2_6f2db57416"
    if not _by_value:
        local_t2p_l66865_a1f60b60f6_0 = local_t2p_l66865_a1f60b60f6_0._value if not local_t2p_l66865_a1f60b60f6_0._state else local_t2p_l66865_a1f60b60f6_0.get()
        local_t2p_l66866_ed52955b73_1 = local_t2p_l66866_ed52955b73_1._value if not local_t2p_l66866_ed52955b73_1._state else local_t2p_l66866_ed52955b73_1.get()
        local_t2p_l66867_953e7786c1_2 = local_t2p_l66867_953e7786c1_2._value if not local_t2p_l66867_953e7786c1_2._state else local_t2p_l66867_953e7786c1_2.get()
        local_t2p_l66868_7412bd981d_3 = local_t2p_l66868_7412bd981d_3._value if not local_t2p_l66868_7412bd981d_3._state else local_t2p_l66868_7412bd981d_3.get()
        local_t2p_l66869_5f4b840093_4 = local_t2p_l66869_5f4b840093_4._value if not local_t2p_l66869_5f4b840093_4._state else local_t2p_l66869_5f4b840093_4.get()
        local_t2p_l66870_5d1baa4be4_5 = local_t2p_l66870_5d1baa4be4_5._value if not local_t2p_l66870_5d1baa4be4_5._state else local_t2p_l66870_5d1baa4be4_5.get()
        local_t2p_l66871_c8a0169e0c_6 = local_t2p_l66871_c8a0169e0c_6._value if not local_t2p_l66871_c8a0169e0c_6._state else local_t2p_l66871_c8a0169e0c_6.get()
        local_t2p_l66872_55dc24490c_7 = local_t2p_l66872_55dc24490c_7._value if not local_t2p_l66872_55dc24490c_7._state else local_t2p_l66872_55dc24490c_7.get()
    global _linked_fn_resource_0_mjs_t2p_async_278719_279773_2_6f2db57416, unit_3a1f3ddd3f40, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_278719_279773_2_6f2db57416:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_ba as unit_3a1f3ddd3f40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_278719_279773_2_6f2db57416 = True
    try:
        value_9 = local_t2p_l66872_55dc24490c_7
        value_10 = local_t2p_l66872_55dc24490c_7
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10, True)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_9, "ac_279773", value_11, True)
        value_13 = local_t2p_l66872_55dc24490c_7
        value_14 = local_t2p_l66865_a1f60b60f6_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l66866_ed52955b73_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l66867_953e7786c1_2
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l66868_7412bd981d_3
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l66869_5f4b840093_4
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l66870_5d1baa4be4_5
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l66871_c8a0169e0c_6
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7):
                return unit_3a1f3ddd3f40.fn_resource_0_mjs_t2p_async_278719_279796_2_98bbf7a8f6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                value_31 = capture1._value if not capture1._state else capture1.get()
                value_32 = _Cell(value_31)
                value_33 = capture2._value if not capture2._state else capture2.get()
                value_34 = _Cell(value_33)
                value_35 = capture3._value if not capture3._state else capture3.get()
                value_36 = _Cell(value_35)
                value_37 = capture4._value if not capture4._state else capture4.get()
                value_38 = _Cell(value_37)
                value_39 = capture5._value if not capture5._state else capture5.get()
                value_40 = _Cell(value_39)
                value_41 = capture6._value if not capture6._state else capture6.get()
                value_42 = _Cell(value_41)
                return value_28(value_30, value_32, value_34, value_36, value_38, value_40, value_42)
            return _Function(unit_3a1f3ddd3f40.fn_resource_0_mjs_t2p_async_278719_279796_2_98bbf7a8f6, invoke, clone, state._function_code(unit_3a1f3ddd3f40.fn_resource_0_mjs_t2p_async_278719_279796_2_98bbf7a8f6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_43 = value_28(value_15, value_17, value_19, value_21, value_23, value_25, value_27)
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_43, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_class_expression_3045_bde5f839ae = False
def fn_resource_0_mjs_t2p_class_expression_3045_bde5f839ae(state, local_t2p_l70754_9cd7129db3_0, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_3045_bde5f839ae"
    if not _by_value:
        local_t2p_l70754_9cd7129db3_0 = local_t2p_l70754_9cd7129db3_0._value if not local_t2p_l70754_9cd7129db3_0._state else local_t2p_l70754_9cd7129db3_0.get()
    global _linked_fn_resource_0_mjs_t2p_class_expression_3045_bde5f839ae, unit_0b5f9dfa30a9, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_3045_bde5f839ae:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a5 as unit_0b5f9dfa30a9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_3045_bde5f839ae = True
    try:
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "RemoteError", False, True)
        local_t2p_l70755_a1cdebe8f6_2 = value_2
        value_4 = local_t2p_l70754_9cd7129db3_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_4, True)
        local_t2p_l70756_c124eb7d39_5 = value_5
        value_7 = local_t2p_l70755_a1cdebe8f6_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l70754_9cd7129db3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l70756_c124eb7d39_5
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5):
                return unit_0b5f9dfa30a9.fn_resource_0_mjs_t2p_construct_304545____dec9981678(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                return value_13(value_15, value_17, value_20)
            return _Function(unit_0b5f9dfa30a9.fn_resource_0_mjs_t2p_construct_304545____dec9981678, invoke, clone, state._function_code(unit_0b5f9dfa30a9.fn_resource_0_mjs_t2p_construct_304545____dec9981678), (state, capture0, capture1, capture2,))
        value_21 = value_13(value_8, value_10, value_12)
        value_22 = local_t2p_l70756_c124eb7d39_5
        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "RemoteError", value_21, value_22, True)
        local_t2p_l70757_cea5797998_23 = value_23
        value_25 = local_t2p_l70757_cea5797998_23
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "prototype", True)
        local_t2p_l70758_9b9eddb751_26 = value_26
        value_28 = local_t2p_l70755_a1cdebe8f6_2
        value_29 = local_t2p_l70757_cea5797998_23
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_29, True)
        value_31 = local_t2p_l70757_cea5797998_23
        value_32 = value_31
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_351639____cf931df51a = False
def fn_resource_0_mjs_t2p_fn_351639____cf931df51a(state, local_t2p_l76884_358f8d5ba0_0, local_t2p_l76885_7387fcad0d_1, local_t2p_l76886_cb1b44b7c5_2, local_t2p_l76887_a69aa52033_3, local_t2p_l76888_43a9333c75_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_351639____cf931df51a"
    if not _by_value:
        local_t2p_l76884_358f8d5ba0_0 = local_t2p_l76884_358f8d5ba0_0._value if not local_t2p_l76884_358f8d5ba0_0._state else local_t2p_l76884_358f8d5ba0_0.get()
        local_t2p_l76885_7387fcad0d_1 = local_t2p_l76885_7387fcad0d_1._value if not local_t2p_l76885_7387fcad0d_1._state else local_t2p_l76885_7387fcad0d_1.get()
    global _linked_fn_resource_0_mjs_t2p_fn_351639____cf931df51a, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_351639____cf931df51a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_351639____cf931df51a = True
    try:
        value_6 = local_t2p_l76885_7387fcad0d_1
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "_deepseek_ai_dsh_user_questions_userQuestions_answer_parameter_2_strict$schema$value", True)
        local_t2p_l76889_d221020ec1_7 = value_7
        value_9 = local_t2p_l76889_d221020ec1_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l76889_d221020ec1_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l76884_358f8d5ba0_0
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "z", True)
            local_t2p_l76890_e365718ea0_19 = value_19
            value_21 = local_t2p_l76890_e365718ea0_19
            value_22 = "strictObject"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
            local_t2p_l76891_09795e5ebe_24 = value_24
            value_26 = local_t2p_l76890_e365718ea0_19
            value_27 = local_t2p_l76891_09795e5ebe_24
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
            local_t2p_l76892_c7e4e8cabc_28 = value_28
            value_30 = local_t2p_l76892_c7e4e8cabc_28
            value_31 = local_t2p_l76890_e365718ea0_19
            value_32 = local_t2p_l76891_09795e5ebe_24
            value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l76893_235e066bae_33 = value_33
            value_35 = local_t2p_l76893_235e066bae_33
            def value_36():
                nonlocal local_t2p_l76884_358f8d5ba0_0, local_t2p_l76885_7387fcad0d_1
                value_37 = local_t2p_l76884_358f8d5ba0_0
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "z", True)
                local_t2p_l76894_1a2e46f4af_39 = value_39
                value_41 = local_t2p_l76894_1a2e46f4af_39
                value_42 = "array"
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
                local_t2p_l76895_699629074e_44 = value_44
                value_46 = local_t2p_l76894_1a2e46f4af_39
                value_47 = local_t2p_l76895_699629074e_44
                value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
                local_t2p_l76896_a930f97edf_48 = value_48
                value_50 = local_t2p_l76896_a930f97edf_48
                value_51 = local_t2p_l76894_1a2e46f4af_39
                value_52 = local_t2p_l76895_699629074e_44
                value_53 = local_t2p_l76884_358f8d5ba0_0
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "z", True)
                local_t2p_l76897_46ffb908cb_55 = value_55
                value_57 = local_t2p_l76897_46ffb908cb_55
                value_58 = "strictObject"
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
                local_t2p_l76898_0e95a42221_60 = value_60
                value_62 = local_t2p_l76897_46ffb908cb_55
                value_63 = local_t2p_l76898_0e95a42221_60
                value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
                local_t2p_l76899_c61c43b544_64 = value_64
                value_66 = local_t2p_l76899_c61c43b544_64
                value_67 = local_t2p_l76897_46ffb908cb_55
                value_68 = local_t2p_l76898_0e95a42221_60
                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l76900_6eb439df52_69 = value_69
                value_71 = local_t2p_l76900_6eb439df52_69
                value_72 = local_t2p_l76884_358f8d5ba0_0
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
                value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "z", True)
                local_t2p_l76901_1953c25320_74 = value_74
                value_76 = local_t2p_l76901_1953c25320_74
                value_77 = "string"
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
                local_t2p_l76902_b930d1b815_79 = value_79
                value_81 = local_t2p_l76901_1953c25320_74
                value_82 = local_t2p_l76902_b930d1b815_79
                value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
                local_t2p_l76903_ae3969c86d_83 = value_83
                value_85 = local_t2p_l76903_ae3969c86d_83
                value_86 = local_t2p_l76901_1953c25320_74
                value_87 = local_t2p_l76902_b930d1b815_79
                value_88 = _Vector([], 0)
                local_t2p_l76904_2291fcb17b_88 = _Cell(value_88)
                value_90 = local_t2p_l76904_2291fcb17b_88
                value_91 = value_90
                value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_91, True)
                value_93 = value_92
                local_t2p_l76905_0b77dfec46_93 = value_93
                value_95 = local_t2p_l76905_0b77dfec46_93
                value_96 = "describe"
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_95, value_97, True)
                local_t2p_l76906_6adb0d31bc_98 = value_98
                value_100 = local_t2p_l76905_0b77dfec46_93
                value_101 = local_t2p_l76906_6adb0d31bc_98
                value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_100, value_101, True)
                local_t2p_l76907_e214df77a1_102 = value_102
                value_104 = local_t2p_l76907_e214df77a1_102
                value_105 = local_t2p_l76905_0b77dfec46_93
                value_106 = local_t2p_l76906_6adb0d31bc_98
                value_107 = "The answered question id."
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                value_109 = _Cell(value_108)
                value_110 = _Vector([value_109], 1)
                local_t2p_l76908_4046dff7e6_110 = _Cell(value_110)
                value_112 = local_t2p_l76908_4046dff7e6_110
                value_113 = value_112
                value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_104, value_105, value_106, value_113, True)
                value_115 = value_114
                value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, "id", value_115, True)
                value_117 = local_t2p_l76900_6eb439df52_69
                value_118 = local_t2p_l76884_358f8d5ba0_0
                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_119, "z", True)
                local_t2p_l76909_e68abaf7bf_120 = value_120
                value_122 = local_t2p_l76909_e68abaf7bf_120
                value_123 = "array"
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_122, value_124, True)
                local_t2p_l76910_eef73c184b_125 = value_125
                value_127 = local_t2p_l76909_e68abaf7bf_120
                value_128 = local_t2p_l76910_eef73c184b_125
                value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_127, value_128, True)
                local_t2p_l76911_300b36296a_129 = value_129
                value_131 = local_t2p_l76911_300b36296a_129
                value_132 = local_t2p_l76909_e68abaf7bf_120
                value_133 = local_t2p_l76910_eef73c184b_125
                value_134 = local_t2p_l76884_358f8d5ba0_0
                value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
                value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, "z", True)
                local_t2p_l76912_c1adfb23a3_136 = value_136
                value_138 = local_t2p_l76912_c1adfb23a3_136
                value_139 = "string"
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_138, value_140, True)
                local_t2p_l76913_ec91a885f3_141 = value_141
                value_143 = local_t2p_l76912_c1adfb23a3_136
                value_144 = local_t2p_l76913_ec91a885f3_141
                value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_143, value_144, True)
                local_t2p_l76914_ee025a3ca5_145 = value_145
                value_147 = local_t2p_l76914_ee025a3ca5_145
                value_148 = local_t2p_l76912_c1adfb23a3_136
                value_149 = local_t2p_l76913_ec91a885f3_141
                value_150 = _Vector([], 0)
                local_t2p_l76915_9517488dd7_150 = _Cell(value_150)
                value_152 = local_t2p_l76915_9517488dd7_150
                value_153 = value_152
                value_154 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_147, value_148, value_149, value_153, True)
                value_155 = value_154
                value_156 = _Cell(value_155)
                value_157 = _Vector([value_156], 1)
                local_t2p_l76916_e26f2675d4_157 = _Cell(value_157)
                value_159 = local_t2p_l76916_e26f2675d4_157
                value_160 = value_159
                value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_131, value_132, value_133, value_160, True)
                value_162 = value_161
                local_t2p_l76917_b225ad1b1f_162 = value_162
                value_164 = local_t2p_l76917_b225ad1b1f_162
                value_165 = "describe"
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_164, value_166, True)
                local_t2p_l76918_beba8df265_167 = value_167
                value_169 = local_t2p_l76917_b225ad1b1f_162
                value_170 = local_t2p_l76918_beba8df265_167
                value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_170, True)
                local_t2p_l76919_fd60376d46_171 = value_171
                value_173 = local_t2p_l76919_fd60376d46_171
                value_174 = local_t2p_l76917_b225ad1b1f_162
                value_175 = local_t2p_l76918_beba8df265_167
                value_176 = "Selected option labels. May accompany custom text for a multi-select question."
                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                value_178 = _Cell(value_177)
                value_179 = _Vector([value_178], 1)
                local_t2p_l76920_ad036abb3a_179 = _Cell(value_179)
                value_181 = local_t2p_l76920_ad036abb3a_179
                value_182 = value_181
                value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_173, value_174, value_175, value_182, True)
                value_184 = value_183
                value_185 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "selected", value_184, True)
                value_186 = local_t2p_l76900_6eb439df52_69
                value_187 = local_t2p_l76884_358f8d5ba0_0
                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187, True)
                value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_188, "z", True)
                local_t2p_l76921_657660e2bf_189 = value_189
                value_191 = local_t2p_l76921_657660e2bf_189
                value_192 = "string"
                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_191, value_193, True)
                local_t2p_l76922_4da0dd0502_194 = value_194
                value_196 = local_t2p_l76921_657660e2bf_189
                value_197 = local_t2p_l76922_4da0dd0502_194
                value_198 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_196, value_197, True)
                local_t2p_l76923_1eee731404_198 = value_198
                value_200 = local_t2p_l76923_1eee731404_198
                value_201 = local_t2p_l76921_657660e2bf_189
                value_202 = local_t2p_l76922_4da0dd0502_194
                value_203 = _Vector([], 0)
                local_t2p_l76924_b6774feac5_203 = _Cell(value_203)
                value_205 = local_t2p_l76924_b6774feac5_203
                value_206 = value_205
                value_207 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_200, value_201, value_202, value_206, True)
                value_208 = value_207
                local_t2p_l76925_d6803d7be0_208 = value_208
                value_210 = local_t2p_l76925_d6803d7be0_208
                value_211 = "optional"
                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_210, value_212, True)
                local_t2p_l76926_b840f111d3_213 = value_213
                value_215 = local_t2p_l76925_d6803d7be0_208
                value_216 = local_t2p_l76926_b840f111d3_213
                value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_215, value_216, True)
                local_t2p_l76927_c0b022c4aa_217 = value_217
                value_219 = local_t2p_l76927_c0b022c4aa_217
                value_220 = local_t2p_l76925_d6803d7be0_208
                value_221 = local_t2p_l76926_b840f111d3_213
                value_222 = _Vector([], 0)
                local_t2p_l76928_4d3ca33127_222 = _Cell(value_222)
                value_224 = local_t2p_l76928_4d3ca33127_222
                value_225 = value_224
                value_226 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_219, value_220, value_221, value_225, True)
                value_227 = value_226
                local_t2p_l76929_1b4a1b94d4_227 = value_227
                value_229 = local_t2p_l76929_1b4a1b94d4_227
                value_230 = "describe"
                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_229, value_231, True)
                local_t2p_l76930_526cf18405_232 = value_232
                value_234 = local_t2p_l76929_1b4a1b94d4_227
                value_235 = local_t2p_l76930_526cf18405_232
                value_236 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_234, value_235, True)
                local_t2p_l76931_7f35023703_236 = value_236
                value_238 = local_t2p_l76931_7f35023703_236
                value_239 = local_t2p_l76929_1b4a1b94d4_227
                value_240 = local_t2p_l76930_526cf18405_232
                value_241 = "Optional free-text \"Other\" answer."
                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                value_243 = _Cell(value_242)
                value_244 = _Vector([value_243], 1)
                local_t2p_l76932_8709936236_244 = _Cell(value_244)
                value_246 = local_t2p_l76932_8709936236_244
                value_247 = value_246
                value_248 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_238, value_239, value_240, value_247, True)
                value_249 = value_248
                value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_186, "custom", value_249, True)
                value_251 = local_t2p_l76900_6eb439df52_69
                value_252 = value_251
                value_253 = _Cell(value_252)
                value_254 = _Vector([value_253], 1)
                local_t2p_l76933_4b1f19b421_254 = _Cell(value_254)
                value_256 = local_t2p_l76933_4b1f19b421_254
                value_257 = value_256
                value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_257, True)
                value_259 = value_258
                value_260 = _Cell(value_259)
                value_261 = _Vector([value_260], 1)
                local_t2p_l76934_066658ed8b_261 = _Cell(value_261)
                value_263 = local_t2p_l76934_066658ed8b_261
                value_264 = value_263
                value_265 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_264, True)
                value_266 = value_265
                return value_266
            value_267 = value_36()
            local_t2p_l76935_2c0c7e5bde_267 = value_267
            value_269 = local_t2p_l76935_2c0c7e5bde_267
            value_270 = "describe"
            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
            value_272 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_269, value_271, True)
            local_t2p_l76936_9f8e105e9f_272 = value_272
            value_274 = local_t2p_l76935_2c0c7e5bde_267
            value_275 = local_t2p_l76936_9f8e105e9f_272
            value_276 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_274, value_275, True)
            local_t2p_l76937_8b59cfb746_276 = value_276
            value_278 = local_t2p_l76937_8b59cfb746_276
            value_279 = local_t2p_l76935_2c0c7e5bde_267
            value_280 = local_t2p_l76936_9f8e105e9f_272
            value_281 = "Structured answers keyed by question id."
            value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
            value_283 = _Cell(value_282)
            value_284 = _Vector([value_283], 1)
            local_t2p_l76938_f412b2a3d9_284 = _Cell(value_284)
            value_286 = local_t2p_l76938_f412b2a3d9_284
            value_287 = value_286
            value_288 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_278, value_279, value_280, value_287, True)
            value_289 = value_288
            value_290 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, "answers", value_289, True)
            value_291 = local_t2p_l76893_235e066bae_33
            value_292 = value_291
            value_293 = _Cell(value_292)
            value_294 = _Vector([value_293], 1)
            local_t2p_l76939_d30388ad2c_294 = _Cell(value_294)
            value_296 = local_t2p_l76939_d30388ad2c_294
            value_297 = value_296
            value_298 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_297, True)
            value_299 = value_298
            local_t2p_l76940_6aeb33d49c_299 = value_299
            value_301 = local_t2p_l76885_7387fcad0d_1
            value_302 = local_t2p_l76940_6aeb33d49c_299
            value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_301, value_302, True)
            value_304 = local_t2p_l76940_6aeb33d49c_299
            value_305 = value_304
            value_16 = value_305
        else:
            value_306 = local_t2p_l76889_d221020ec1_7
            value_16 = value_306
        value_307 = value_16
        value_308 = value_307
        return value_308
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_493046____80e5d8b810 = False
def fn_resource_0_mjs_t2p_fn_493046____80e5d8b810(state, local_t2p_l84169_7fbe2c308b_0, local_t2p_l84170_26c37c131a_1, local_t2p_l84171_56fd397da9_2, local_t2p_l84172_4c4873402b_3, local_t2p_l84173_8a64d31594_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_493046____80e5d8b810"
    if not _by_value:
        local_t2p_l84169_7fbe2c308b_0 = local_t2p_l84169_7fbe2c308b_0._value if not local_t2p_l84169_7fbe2c308b_0._state else local_t2p_l84169_7fbe2c308b_0.get()
        local_t2p_l84170_26c37c131a_1 = local_t2p_l84170_26c37c131a_1._value if not local_t2p_l84170_26c37c131a_1._state else local_t2p_l84170_26c37c131a_1.get()
    global _linked_fn_resource_0_mjs_t2p_fn_493046____80e5d8b810, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_493046____80e5d8b810:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_493046____80e5d8b810 = True
    try:
        value_6 = local_t2p_l84170_26c37c131a_1
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "_deepseek_ai_dsh_goal_goals_clear_parameter_0_strict$schema$value", True)
        local_t2p_l84174_b61e9eb502_7 = value_7
        value_9 = local_t2p_l84174_b61e9eb502_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l84174_b61e9eb502_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l84169_7fbe2c308b_0
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "z", True)
            local_t2p_l84175_779f446730_19 = value_19
            value_21 = local_t2p_l84175_779f446730_19
            value_22 = "string"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
            local_t2p_l84176_99e8d583a4_24 = value_24
            value_26 = local_t2p_l84175_779f446730_19
            value_27 = local_t2p_l84176_99e8d583a4_24
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
            local_t2p_l84177_b7529a9157_28 = value_28
            value_30 = local_t2p_l84177_b7529a9157_28
            value_31 = local_t2p_l84175_779f446730_19
            value_32 = local_t2p_l84176_99e8d583a4_24
            value_33 = _Vector([], 0)
            local_t2p_l84178_5db6d5e412_33 = _Cell(value_33)
            value_35 = local_t2p_l84178_5db6d5e412_33
            value_36 = value_35
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_36, True)
            value_38 = value_37
            local_t2p_l84179_7317b82f32_38 = value_38
            value_40 = local_t2p_l84170_26c37c131a_1
            value_41 = local_t2p_l84179_7317b82f32_38
            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_41, True)
            value_43 = local_t2p_l84179_7317b82f32_38
            value_44 = value_43
            value_16 = value_44
        else:
            value_45 = local_t2p_l84174_b61e9eb502_7
            value_16 = value_45
        value_46 = value_16
        value_47 = value_46
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_907316____ce2a95ffa5 = False
def fn_resource_0_mjs_t2p_call_907316____ce2a95ffa5(state, local_t2p_l109499_3a1ce79a4e_0, local_t2p_l109500_50a1e4d328_1, local_t2p_l109501_262a761dad_2, local_t2p_l109502_4cd8c3a25b_3, local_t2p_l109503_d47b600f9a_4, local_t2p_l109504_3c4ed7f89f_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_907316____ce2a95ffa5"
    if not _by_value:
        local_t2p_l109499_3a1ce79a4e_0 = local_t2p_l109499_3a1ce79a4e_0._value if not local_t2p_l109499_3a1ce79a4e_0._state else local_t2p_l109499_3a1ce79a4e_0.get()
        local_t2p_l109500_50a1e4d328_1 = local_t2p_l109500_50a1e4d328_1._value if not local_t2p_l109500_50a1e4d328_1._state else local_t2p_l109500_50a1e4d328_1.get()
        local_t2p_l109501_262a761dad_2 = local_t2p_l109501_262a761dad_2._value if not local_t2p_l109501_262a761dad_2._state else local_t2p_l109501_262a761dad_2.get()
        local_t2p_l109502_4cd8c3a25b_3 = local_t2p_l109502_4cd8c3a25b_3._value if not local_t2p_l109502_4cd8c3a25b_3._state else local_t2p_l109502_4cd8c3a25b_3.get()
        local_t2p_l109504_3c4ed7f89f_5 = local_t2p_l109504_3c4ed7f89f_5._value if not local_t2p_l109504_3c4ed7f89f_5._state else local_t2p_l109504_3c4ed7f89f_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_907316____ce2a95ffa5, unit_40218571e7d5
    if not _linked_fn_resource_0_mjs_t2p_call_907316____ce2a95ffa5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1c as unit_40218571e7d5
        _linked_fn_resource_0_mjs_t2p_call_907316____ce2a95ffa5 = True
    try:
        value_7 = local_t2p_l109499_3a1ce79a4e_0
        value_8 = local_t2p_l109500_50a1e4d328_1
        value_9 = local_t2p_l109504_3c4ed7f89f_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l109501_262a761dad_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l109502_4cd8c3a25b_3
        value_14 = _Cell(value_13)
        value_15 = unit_40218571e7d5.fn_resource_0_mjs_t2p_fn_907316____6bbfd737b9(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_1032542____d35086fca3 = False
def fn_resource_0_mjs_t2p_fn_1032542____d35086fca3(state, local_t2p_l117600_783d11a12d_0, local_t2p_l117601_21d621c0b9_1, local_t2p_l117602_1ea8eb0c9d_2, local_t2p_l117603_61169edd55_3, local_t2p_l117604_f876928394_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_1032542____d35086fca3"
    if not _by_value:
        local_t2p_l117600_783d11a12d_0 = local_t2p_l117600_783d11a12d_0._value if not local_t2p_l117600_783d11a12d_0._state else local_t2p_l117600_783d11a12d_0.get()
        local_t2p_l117601_21d621c0b9_1 = local_t2p_l117601_21d621c0b9_1._value if not local_t2p_l117601_21d621c0b9_1._state else local_t2p_l117601_21d621c0b9_1.get()
    global _linked_fn_resource_0_mjs_t2p_fn_1032542____d35086fca3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_1032542____d35086fca3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_1032542____d35086fca3 = True
    try:
        value_6 = local_t2p_l117601_21d621c0b9_1
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "_deepseek_ai_dsh_plugin_manager_pluginManager_waitForInstall_parameter_0$schema$value", True)
        local_t2p_l117605_be84989cd6_7 = value_7
        value_9 = local_t2p_l117605_be84989cd6_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l117605_be84989cd6_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l117600_783d11a12d_0
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "z", True)
            local_t2p_l117606_2153e0e2fe_19 = value_19
            value_21 = local_t2p_l117606_2153e0e2fe_19
            value_22 = "string"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
            local_t2p_l117607_448f8b6967_24 = value_24
            value_26 = local_t2p_l117606_2153e0e2fe_19
            value_27 = local_t2p_l117607_448f8b6967_24
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
            local_t2p_l117608_805f4900a4_28 = value_28
            value_30 = local_t2p_l117608_805f4900a4_28
            value_31 = local_t2p_l117606_2153e0e2fe_19
            value_32 = local_t2p_l117607_448f8b6967_24
            value_33 = _Vector([], 0)
            local_t2p_l117609_b09341b5b5_33 = _Cell(value_33)
            value_35 = local_t2p_l117609_b09341b5b5_33
            value_36 = value_35
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_36, True)
            value_38 = value_37
            local_t2p_l117610_f2b67bbb41_38 = value_38
            value_40 = local_t2p_l117601_21d621c0b9_1
            value_41 = local_t2p_l117610_f2b67bbb41_38
            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_41, True)
            value_43 = local_t2p_l117610_f2b67bbb41_38
            value_44 = value_43
            value_16 = value_44
        else:
            value_45 = local_t2p_l117605_be84989cd6_7
            value_16 = value_45
        value_46 = value_16
        value_47 = value_46
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_1120493____cbef2687c5 = False
def fn_resource_0_mjs_t2p_call_1120493____cbef2687c5(state, local_t2p_l121437_07b7fb64dd_0, local_t2p_l121438_035126b911_1, local_t2p_l121439_a1586d5f83_2, local_t2p_l121440_81a19e5e4a_3, local_t2p_l121441_8b846ef21f_4, local_t2p_l121442_49b5c48d5b_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_1120493____cbef2687c5"
    if not _by_value:
        local_t2p_l121437_07b7fb64dd_0 = local_t2p_l121437_07b7fb64dd_0._value if not local_t2p_l121437_07b7fb64dd_0._state else local_t2p_l121437_07b7fb64dd_0.get()
        local_t2p_l121438_035126b911_1 = local_t2p_l121438_035126b911_1._value if not local_t2p_l121438_035126b911_1._state else local_t2p_l121438_035126b911_1.get()
        local_t2p_l121439_a1586d5f83_2 = local_t2p_l121439_a1586d5f83_2._value if not local_t2p_l121439_a1586d5f83_2._state else local_t2p_l121439_a1586d5f83_2.get()
        local_t2p_l121440_81a19e5e4a_3 = local_t2p_l121440_81a19e5e4a_3._value if not local_t2p_l121440_81a19e5e4a_3._state else local_t2p_l121440_81a19e5e4a_3.get()
        local_t2p_l121442_49b5c48d5b_5 = local_t2p_l121442_49b5c48d5b_5._value if not local_t2p_l121442_49b5c48d5b_5._state else local_t2p_l121442_49b5c48d5b_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_1120493____cbef2687c5, unit_8671f26a1153
    if not _linked_fn_resource_0_mjs_t2p_call_1120493____cbef2687c5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_14 as unit_8671f26a1153
        _linked_fn_resource_0_mjs_t2p_call_1120493____cbef2687c5 = True
    try:
        value_7 = local_t2p_l121437_07b7fb64dd_0
        value_8 = local_t2p_l121438_035126b911_1
        value_9 = local_t2p_l121442_49b5c48d5b_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l121439_a1586d5f83_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l121440_81a19e5e4a_3
        value_14 = _Cell(value_13)
        value_15 = unit_8671f26a1153.fn_resource_0_mjs_t2p_fn_1120493____e09af5285c(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_1489252____d50fbff3a3 = False
def fn_resource_0_mjs_t2p_call_1489252____d50fbff3a3(state, local_t2p_l150517_bd57c00a59_0, local_t2p_l150518_9bf350521c_1, local_t2p_l150519_e4049e70ee_2, local_t2p_l150520_eb5810ee55_3, local_t2p_l150521_6b16b7b6ba_4, local_t2p_l150522_e5dcbc8d35_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_1489252____d50fbff3a3"
    if not _by_value:
        local_t2p_l150517_bd57c00a59_0 = local_t2p_l150517_bd57c00a59_0._value if not local_t2p_l150517_bd57c00a59_0._state else local_t2p_l150517_bd57c00a59_0.get()
        local_t2p_l150518_9bf350521c_1 = local_t2p_l150518_9bf350521c_1._value if not local_t2p_l150518_9bf350521c_1._state else local_t2p_l150518_9bf350521c_1.get()
        local_t2p_l150519_e4049e70ee_2 = local_t2p_l150519_e4049e70ee_2._value if not local_t2p_l150519_e4049e70ee_2._state else local_t2p_l150519_e4049e70ee_2.get()
        local_t2p_l150520_eb5810ee55_3 = local_t2p_l150520_eb5810ee55_3._value if not local_t2p_l150520_eb5810ee55_3._state else local_t2p_l150520_eb5810ee55_3.get()
        local_t2p_l150522_e5dcbc8d35_5 = local_t2p_l150522_e5dcbc8d35_5._value if not local_t2p_l150522_e5dcbc8d35_5._state else local_t2p_l150522_e5dcbc8d35_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_1489252____d50fbff3a3, unit_836f3a436294
    if not _linked_fn_resource_0_mjs_t2p_call_1489252____d50fbff3a3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_ff as unit_836f3a436294
        _linked_fn_resource_0_mjs_t2p_call_1489252____d50fbff3a3 = True
    try:
        value_7 = local_t2p_l150517_bd57c00a59_0
        value_8 = local_t2p_l150518_9bf350521c_1
        value_9 = local_t2p_l150522_e5dcbc8d35_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l150519_e4049e70ee_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l150520_eb5810ee55_3
        value_14 = _Cell(value_13)
        value_15 = unit_836f3a436294.fn_resource_0_mjs_t2p_fn_1489252____5abdeb60dd(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_1492705____d21230689a = False
def fn_resource_0_mjs_t2p_call_1492705____d21230689a(state, local_t2p_l150867_311696f5be_0, local_t2p_l150868_9d48ec7b52_1, local_t2p_l150869_7a6afec3bb_2, local_t2p_l150870_d7e6420c17_3, local_t2p_l150871_6eadc0b6b2_4, local_t2p_l150872_7118b65f1c_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_1492705____d21230689a"
    if not _by_value:
        local_t2p_l150867_311696f5be_0 = local_t2p_l150867_311696f5be_0._value if not local_t2p_l150867_311696f5be_0._state else local_t2p_l150867_311696f5be_0.get()
        local_t2p_l150868_9d48ec7b52_1 = local_t2p_l150868_9d48ec7b52_1._value if not local_t2p_l150868_9d48ec7b52_1._state else local_t2p_l150868_9d48ec7b52_1.get()
        local_t2p_l150869_7a6afec3bb_2 = local_t2p_l150869_7a6afec3bb_2._value if not local_t2p_l150869_7a6afec3bb_2._state else local_t2p_l150869_7a6afec3bb_2.get()
        local_t2p_l150870_d7e6420c17_3 = local_t2p_l150870_d7e6420c17_3._value if not local_t2p_l150870_d7e6420c17_3._state else local_t2p_l150870_d7e6420c17_3.get()
        local_t2p_l150872_7118b65f1c_5 = local_t2p_l150872_7118b65f1c_5._value if not local_t2p_l150872_7118b65f1c_5._state else local_t2p_l150872_7118b65f1c_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_1492705____d21230689a, unit_c2906db15956
    if not _linked_fn_resource_0_mjs_t2p_call_1492705____d21230689a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_07 as unit_c2906db15956
        _linked_fn_resource_0_mjs_t2p_call_1492705____d21230689a = True
    try:
        value_7 = local_t2p_l150867_311696f5be_0
        value_8 = local_t2p_l150868_9d48ec7b52_1
        value_9 = local_t2p_l150872_7118b65f1c_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l150869_7a6afec3bb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l150870_d7e6420c17_3
        value_14 = _Cell(value_13)
        value_15 = unit_c2906db15956.fn_resource_0_mjs_t2p_fn_1492705____a940156f83(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_1513496____882faa1f04 = False
def fn_resource_0_mjs_t2p_fn_1513496____882faa1f04(state, local_t2p_l152759_27a3a0bfa2_0, local_t2p_l152760_575e0db555_1, local_t2p_l152761_8ee1fcd87a_2, local_t2p_l152762_17592c2d20_3, local_t2p_l152763_f63860d8b8_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_1513496____882faa1f04"
    if not _by_value:
        local_t2p_l152759_27a3a0bfa2_0 = local_t2p_l152759_27a3a0bfa2_0._value if not local_t2p_l152759_27a3a0bfa2_0._state else local_t2p_l152759_27a3a0bfa2_0.get()
        local_t2p_l152760_575e0db555_1 = local_t2p_l152760_575e0db555_1._value if not local_t2p_l152760_575e0db555_1._state else local_t2p_l152760_575e0db555_1.get()
    global _linked_fn_resource_0_mjs_t2p_fn_1513496____882faa1f04, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_1513496____882faa1f04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_1513496____882faa1f04 = True
    try:
        value_6 = local_t2p_l152760_575e0db555_1
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "_deepseek_ai_dsh_api_workspace_controller_workspace_create_parameter_0_strict$schema$value", True)
        local_t2p_l152764_7902afb81e_7 = value_7
        value_9 = local_t2p_l152764_7902afb81e_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l152764_7902afb81e_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l152759_27a3a0bfa2_0
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "z", True)
            local_t2p_l152765_a26feb9212_19 = value_19
            value_21 = local_t2p_l152765_a26feb9212_19
            value_22 = "strictObject"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
            local_t2p_l152766_2a0d90bb6d_24 = value_24
            value_26 = local_t2p_l152765_a26feb9212_19
            value_27 = local_t2p_l152766_2a0d90bb6d_24
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
            local_t2p_l152767_812c08eb81_28 = value_28
            value_30 = local_t2p_l152767_812c08eb81_28
            value_31 = local_t2p_l152765_a26feb9212_19
            value_32 = local_t2p_l152766_2a0d90bb6d_24
            value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l152768_48a81671d9_33 = value_33
            value_35 = local_t2p_l152768_48a81671d9_33
            def value_36():
                nonlocal local_t2p_l152759_27a3a0bfa2_0, local_t2p_l152760_575e0db555_1
                value_37 = local_t2p_l152759_27a3a0bfa2_0
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "z", True)
                local_t2p_l152769_a0bd4efab7_39 = value_39
                value_41 = local_t2p_l152769_a0bd4efab7_39
                value_42 = "string"
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
                local_t2p_l152770_5ee25c7b82_44 = value_44
                value_46 = local_t2p_l152769_a0bd4efab7_39
                value_47 = local_t2p_l152770_5ee25c7b82_44
                value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
                local_t2p_l152771_68efcb187b_48 = value_48
                value_50 = local_t2p_l152771_68efcb187b_48
                value_51 = local_t2p_l152769_a0bd4efab7_39
                value_52 = local_t2p_l152770_5ee25c7b82_44
                value_53 = _Vector([], 0)
                local_t2p_l152772_eed6e3a109_53 = _Cell(value_53)
                value_55 = local_t2p_l152772_eed6e3a109_53
                value_56 = value_55
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_56, True)
                value_58 = value_57
                return value_58
            value_59 = value_36()
            local_t2p_l152773_d2a67b4cc7_59 = value_59
            value_61 = local_t2p_l152773_d2a67b4cc7_59
            value_62 = "readonly"
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
            local_t2p_l152774_4d96928545_64 = value_64
            value_66 = local_t2p_l152773_d2a67b4cc7_59
            value_67 = local_t2p_l152774_4d96928545_64
            value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
            local_t2p_l152775_5e849e567c_68 = value_68
            value_70 = local_t2p_l152775_5e849e567c_68
            value_71 = local_t2p_l152773_d2a67b4cc7_59
            value_72 = local_t2p_l152774_4d96928545_64
            value_73 = _Vector([], 0)
            local_t2p_l152776_9b65eccad4_73 = _Cell(value_73)
            value_75 = local_t2p_l152776_9b65eccad4_73
            value_76 = value_75
            value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_76, True)
            value_78 = value_77
            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, "path", value_78, True)
            value_80 = local_t2p_l152768_48a81671d9_33
            def value_81():
                nonlocal local_t2p_l152759_27a3a0bfa2_0, local_t2p_l152760_575e0db555_1
                value_82 = local_t2p_l152759_27a3a0bfa2_0
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "z", True)
                local_t2p_l152777_bf4f264557_84 = value_84
                value_86 = local_t2p_l152777_bf4f264557_84
                value_87 = "boolean"
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_86, value_88, True)
                local_t2p_l152778_828117e095_89 = value_89
                value_91 = local_t2p_l152777_bf4f264557_84
                value_92 = local_t2p_l152778_828117e095_89
                value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_91, value_92, True)
                local_t2p_l152779_8eacb0d0b1_93 = value_93
                value_95 = local_t2p_l152779_8eacb0d0b1_93
                value_96 = local_t2p_l152777_bf4f264557_84
                value_97 = local_t2p_l152778_828117e095_89
                value_98 = _Vector([], 0)
                local_t2p_l152780_b595b940be_98 = _Cell(value_98)
                value_100 = local_t2p_l152780_b595b940be_98
                value_101 = value_100
                value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_95, value_96, value_97, value_101, True)
                value_103 = value_102
                local_t2p_l152781_bc613de565_103 = value_103
                value_105 = local_t2p_l152781_bc613de565_103
                value_106 = "readonly"
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_105, value_107, True)
                local_t2p_l152782_3ce2926494_108 = value_108
                value_110 = local_t2p_l152781_bc613de565_103
                value_111 = local_t2p_l152782_3ce2926494_108
                value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_110, value_111, True)
                local_t2p_l152783_61a4efb6f0_112 = value_112
                value_114 = local_t2p_l152783_61a4efb6f0_112
                value_115 = local_t2p_l152781_bc613de565_103
                value_116 = local_t2p_l152782_3ce2926494_108
                value_117 = _Vector([], 0)
                local_t2p_l152784_b3ccb8245a_117 = _Cell(value_117)
                value_119 = local_t2p_l152784_b3ccb8245a_117
                value_120 = value_119
                value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_114, value_115, value_116, value_120, True)
                value_122 = value_121
                local_t2p_l152785_64dada1b99_122 = value_122
                value_124 = local_t2p_l152785_64dada1b99_122
                value_125 = "optional"
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_126, True)
                local_t2p_l152786_2de68f8058_127 = value_127
                value_129 = local_t2p_l152785_64dada1b99_122
                value_130 = local_t2p_l152786_2de68f8058_127
                value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
                local_t2p_l152787_eab492f644_131 = value_131
                value_133 = local_t2p_l152787_eab492f644_131
                value_134 = local_t2p_l152785_64dada1b99_122
                value_135 = local_t2p_l152786_2de68f8058_127
                value_136 = _Vector([], 0)
                local_t2p_l152788_1f136243d9_136 = _Cell(value_136)
                value_138 = local_t2p_l152788_1f136243d9_136
                value_139 = value_138
                value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_133, value_134, value_135, value_139, True)
                value_141 = value_140
                return value_141
            value_142 = value_81()
            local_t2p_l152789_8eb0be350b_142 = value_142
            value_144 = local_t2p_l152789_8eb0be350b_142
            value_145 = "describe"
            value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
            value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_144, value_146, True)
            local_t2p_l152790_b8fa68d3c7_147 = value_147
            value_149 = local_t2p_l152789_8eb0be350b_142
            value_150 = local_t2p_l152790_b8fa68d3c7_147
            value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_149, value_150, True)
            local_t2p_l152791_142a7e2392_151 = value_151
            value_153 = local_t2p_l152791_142a7e2392_151
            value_154 = local_t2p_l152789_8eb0be350b_142
            value_155 = local_t2p_l152790_b8fa68d3c7_147
            value_156 = "Create the Workspace although its directory is inside the Host's configured installation directory, instead of refusing the request as `workspace/installation-directory`."
            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
            value_158 = _Cell(value_157)
            value_159 = _Vector([value_158], 1)
            local_t2p_l152792_3c4d4e9fab_159 = _Cell(value_159)
            value_161 = local_t2p_l152792_3c4d4e9fab_159
            value_162 = value_161
            value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_153, value_154, value_155, value_162, True)
            value_164 = value_163
            value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_80, "acceptInstallationDirectory", value_164, True)
            value_166 = local_t2p_l152768_48a81671d9_33
            value_167 = value_166
            value_168 = _Cell(value_167)
            value_169 = _Vector([value_168], 1)
            local_t2p_l152793_36172c11a1_169 = _Cell(value_169)
            value_171 = local_t2p_l152793_36172c11a1_169
            value_172 = value_171
            value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_172, True)
            value_174 = value_173
            local_t2p_l152794_d557c7f2c8_174 = value_174
            value_176 = local_t2p_l152760_575e0db555_1
            value_177 = local_t2p_l152794_d557c7f2c8_174
            value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_176, value_177, True)
            value_179 = local_t2p_l152794_d557c7f2c8_174
            value_180 = value_179
            value_16 = value_180
        else:
            value_181 = local_t2p_l152764_7902afb81e_7
            value_16 = value_181
        value_182 = value_16
        value_183 = value_182
        return value_183
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_1702117____f124ddb4f8 = False
def fn_resource_0_mjs_t2p_call_1702117____f124ddb4f8(state, local_t2p_l168137_48d3ac9c5d_0, local_t2p_l168138_313da58f70_1, local_t2p_l168139_27e144cdca_2, local_t2p_l168140_3cad3de6e5_3, local_t2p_l168141_fac7084ac7_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_1702117____f124ddb4f8"
    if not _by_value:
        local_t2p_l168137_48d3ac9c5d_0 = local_t2p_l168137_48d3ac9c5d_0._value if not local_t2p_l168137_48d3ac9c5d_0._state else local_t2p_l168137_48d3ac9c5d_0.get()
        local_t2p_l168138_313da58f70_1 = local_t2p_l168138_313da58f70_1._value if not local_t2p_l168138_313da58f70_1._state else local_t2p_l168138_313da58f70_1.get()
        local_t2p_l168139_27e144cdca_2 = local_t2p_l168139_27e144cdca_2._value if not local_t2p_l168139_27e144cdca_2._state else local_t2p_l168139_27e144cdca_2.get()
        local_t2p_l168141_fac7084ac7_4 = local_t2p_l168141_fac7084ac7_4._value if not local_t2p_l168141_fac7084ac7_4._state else local_t2p_l168141_fac7084ac7_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_1702117____f124ddb4f8, unit_51fda80c043a, unit_9ee2d8530f5a
    if not _linked_fn_resource_0_mjs_t2p_call_1702117____f124ddb4f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6d as unit_9ee2d8530f5a
        _linked_fn_resource_0_mjs_t2p_call_1702117____f124ddb4f8 = True
    try:
        value_6 = local_t2p_l168137_48d3ac9c5d_0
        value_7 = local_t2p_l168141_fac7084ac7_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l168138_313da58f70_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l168139_27e144cdca_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l168141_fac7084ac7_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_9ee2d8530f5a.fn_resource_0_mjs_t2p_fn_1702117____67a09e36e2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_1740473____ab8e16eb2e = False
def fn_resource_0_mjs_t2p_call_1740473____ab8e16eb2e(state, local_t2p_l174300_b1971433f0_0, local_t2p_l174301_fbc88a1797_1, local_t2p_l174302_8367130cab_2, local_t2p_l174303_2cfed97cc5_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_1740473____ab8e16eb2e"
    if not _by_value:
        local_t2p_l174300_b1971433f0_0 = local_t2p_l174300_b1971433f0_0._value if not local_t2p_l174300_b1971433f0_0._state else local_t2p_l174300_b1971433f0_0.get()
        local_t2p_l174301_fbc88a1797_1 = local_t2p_l174301_fbc88a1797_1._value if not local_t2p_l174301_fbc88a1797_1._state else local_t2p_l174301_fbc88a1797_1.get()
        local_t2p_l174303_2cfed97cc5_3 = local_t2p_l174303_2cfed97cc5_3._value if not local_t2p_l174303_2cfed97cc5_3._state else local_t2p_l174303_2cfed97cc5_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_1740473____ab8e16eb2e, unit_08c939eb7811, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_1740473____ab8e16eb2e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b7 as unit_08c939eb7811
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_1740473____ab8e16eb2e = True
    try:
        value_5 = local_t2p_l174303_2cfed97cc5_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l174300_b1971433f0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l174301_fbc88a1797_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l174303_2cfed97cc5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = unit_08c939eb7811.fn_resource_0_mjs_t2p_fn_1740473____4bbbe81c45(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_1802546____77b97631fa = False
def fn_resource_0_mjs_t2p_call_1802546____77b97631fa(state, local_t2p_l179645_cb1ffe8f61_0, local_t2p_l179646_d64590969f_1, local_t2p_l179647_e6dc50e786_2, local_t2p_l179648_a625f0e511_3, local_t2p_l179649_e5d55d7e73_4, local_t2p_l179650_758c23f923_5, local_t2p_l179651_69b8efb0cf_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_1802546____77b97631fa"
    if not _by_value:
        local_t2p_l179645_cb1ffe8f61_0 = local_t2p_l179645_cb1ffe8f61_0._value if not local_t2p_l179645_cb1ffe8f61_0._state else local_t2p_l179645_cb1ffe8f61_0.get()
        local_t2p_l179646_d64590969f_1 = local_t2p_l179646_d64590969f_1._value if not local_t2p_l179646_d64590969f_1._state else local_t2p_l179646_d64590969f_1.get()
        local_t2p_l179647_e6dc50e786_2 = local_t2p_l179647_e6dc50e786_2._value if not local_t2p_l179647_e6dc50e786_2._state else local_t2p_l179647_e6dc50e786_2.get()
        local_t2p_l179648_a625f0e511_3 = local_t2p_l179648_a625f0e511_3._value if not local_t2p_l179648_a625f0e511_3._state else local_t2p_l179648_a625f0e511_3.get()
        local_t2p_l179649_e5d55d7e73_4 = local_t2p_l179649_e5d55d7e73_4._value if not local_t2p_l179649_e5d55d7e73_4._state else local_t2p_l179649_e5d55d7e73_4.get()
        local_t2p_l179651_69b8efb0cf_6 = local_t2p_l179651_69b8efb0cf_6._value if not local_t2p_l179651_69b8efb0cf_6._state else local_t2p_l179651_69b8efb0cf_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_1802546____77b97631fa, unit_51fda80c043a, unit_73c3ff4b46e9
    if not _linked_fn_resource_0_mjs_t2p_call_1802546____77b97631fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a8 as unit_73c3ff4b46e9
        _linked_fn_resource_0_mjs_t2p_call_1802546____77b97631fa = True
    try:
        value_8 = local_t2p_l179645_cb1ffe8f61_0
        value_9 = local_t2p_l179646_d64590969f_1
        value_10 = local_t2p_l179647_e6dc50e786_2
        value_11 = local_t2p_l179651_69b8efb0cf_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l179648_a625f0e511_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l179649_e5d55d7e73_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l179651_69b8efb0cf_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l179651_69b8efb0cf_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = local_t2p_l179651_69b8efb0cf_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 2.0, True)
        value_23 = local_t2p_l179651_69b8efb0cf_6
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 3.0, True)
        value_25 = unit_73c3ff4b46e9.fn_resource_0_mjs_t2p_fn_1802546____eeb730ff9b(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_1882153____5cdc9ba9b1 = False
def fn_resource_0_mjs_t2p_fn_1882153____5cdc9ba9b1(state, local_t2p_l189358_1cd50db7bf_0, local_t2p_l189359_2bc810bf97_1, local_t2p_l189360_3de3d78735_2, local_t2p_l189361_1f36140d03_3, local_t2p_l189362_46ec09c9ac_4, local_t2p_l189363_dce556a052_5, local_t2p_l189364_a4d3940567_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_1882153____5cdc9ba9b1"
    if not _by_value:
        local_t2p_l189358_1cd50db7bf_0 = local_t2p_l189358_1cd50db7bf_0._value if not local_t2p_l189358_1cd50db7bf_0._state else local_t2p_l189358_1cd50db7bf_0.get()
        local_t2p_l189359_2bc810bf97_1 = local_t2p_l189359_2bc810bf97_1._value if not local_t2p_l189359_2bc810bf97_1._state else local_t2p_l189359_2bc810bf97_1.get()
        local_t2p_l189360_3de3d78735_2 = local_t2p_l189360_3de3d78735_2._value if not local_t2p_l189360_3de3d78735_2._state else local_t2p_l189360_3de3d78735_2.get()
        local_t2p_l189361_1f36140d03_3 = local_t2p_l189361_1f36140d03_3._value if not local_t2p_l189361_1f36140d03_3._state else local_t2p_l189361_1f36140d03_3.get()
    global _linked_fn_resource_0_mjs_t2p_fn_1882153____5cdc9ba9b1, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_1882153____5cdc9ba9b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_1882153____5cdc9ba9b1 = True
    try:
        value_8 = 0.0
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
        value_10 = local_t2p_l189358_1cd50db7bf_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "jsx", True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l189359_2bc810bf97_1
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = _Cell(value_16)
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l189365_81ac54ee99_18 = value_18
        value_20 = local_t2p_l189365_81ac54ee99_18
        value_21 = local_t2p_l189360_3de3d78735_2
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "usePanelInfo", value_21, True)
        value_23 = local_t2p_l189365_81ac54ee99_18
        value_24 = local_t2p_l189361_1f36140d03_3
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "renderSlot", value_24, True)
        value_26 = local_t2p_l189365_81ac54ee99_18
        value_27 = value_26
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_17, value_28], 2)
        local_t2p_l189366_c07338e909_29 = _Cell(value_29)
        value_31 = local_t2p_l189366_c07338e909_29
        value_32 = value_31
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_32, "", False, True)
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2272843____94771368f6 = False
def fn_resource_0_mjs_t2p_call_2272843____94771368f6(state, local_t2p_l193825_95204f592d_0, local_t2p_l193826_b440b4178f_1, local_t2p_l193827_7b284391cb_2, local_t2p_l193828_eac3616126_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2272843____94771368f6"
    if not _by_value:
        local_t2p_l193825_95204f592d_0 = local_t2p_l193825_95204f592d_0._value if not local_t2p_l193825_95204f592d_0._state else local_t2p_l193825_95204f592d_0.get()
        local_t2p_l193826_b440b4178f_1 = local_t2p_l193826_b440b4178f_1._value if not local_t2p_l193826_b440b4178f_1._state else local_t2p_l193826_b440b4178f_1.get()
        local_t2p_l193827_7b284391cb_2 = local_t2p_l193827_7b284391cb_2._value if not local_t2p_l193827_7b284391cb_2._state else local_t2p_l193827_7b284391cb_2.get()
        local_t2p_l193828_eac3616126_3 = local_t2p_l193828_eac3616126_3._value if not local_t2p_l193828_eac3616126_3._state else local_t2p_l193828_eac3616126_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_2272843____94771368f6, unit_51fda80c043a, unit_b50e8834a208
    if not _linked_fn_resource_0_mjs_t2p_call_2272843____94771368f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c2 as unit_b50e8834a208
        _linked_fn_resource_0_mjs_t2p_call_2272843____94771368f6 = True
    try:
        value_5 = local_t2p_l193828_eac3616126_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l193825_95204f592d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l193826_b440b4178f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l193827_7b284391cb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l193828_eac3616126_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l193828_eac3616126_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_b50e8834a208.fn_resource_0_mjs_t2p_fn_2272843____0afe94cce3(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2294803____d071ab5a0b = False
def fn_resource_0_mjs_t2p_fn_2294803____d071ab5a0b(state, local_t2p_l195879_cccf407c94_0, local_t2p_l195880_5a889fe92a_1, local_t2p_l195881_8fe0e7e43f_2, local_t2p_l195882_c6b661f4d8_3, local_t2p_l195883_44bfb9df7d_4, local_t2p_l195884_b90ccfe70b_5, local_t2p_l195885_7bfd4db48e_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2294803____d071ab5a0b"
    if not _by_value:
        local_t2p_l195879_cccf407c94_0 = local_t2p_l195879_cccf407c94_0._value if not local_t2p_l195879_cccf407c94_0._state else local_t2p_l195879_cccf407c94_0.get()
        local_t2p_l195880_5a889fe92a_1 = local_t2p_l195880_5a889fe92a_1._value if not local_t2p_l195880_5a889fe92a_1._state else local_t2p_l195880_5a889fe92a_1.get()
        local_t2p_l195881_8fe0e7e43f_2 = local_t2p_l195881_8fe0e7e43f_2._value if not local_t2p_l195881_8fe0e7e43f_2._state else local_t2p_l195881_8fe0e7e43f_2.get()
        local_t2p_l195885_7bfd4db48e_6 = local_t2p_l195885_7bfd4db48e_6._value if not local_t2p_l195885_7bfd4db48e_6._state else local_t2p_l195885_7bfd4db48e_6.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2294803____d071ab5a0b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_2294803____d071ab5a0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_2294803____d071ab5a0b = True
    try:
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l195886_e1df63eaed_8 = value_8
        value_10 = local_t2p_l195886_e1df63eaed_8
        value_11 = "max"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l195887_b3d7374c8a_13 = value_13
        value_15 = local_t2p_l195886_e1df63eaed_8
        value_16 = local_t2p_l195887_b3d7374c8a_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l195888_b6c7b76dd2_17 = value_17
        value_19 = local_t2p_l195888_b6c7b76dd2_17
        value_20 = local_t2p_l195886_e1df63eaed_8
        value_21 = local_t2p_l195887_b3d7374c8a_13
        value_22 = local_t2p_l195881_8fe0e7e43f_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l195889_a7653d7678_25 = value_25
        value_27 = local_t2p_l195889_a7653d7678_25
        value_28 = "min"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l195890_c1ef443a1b_30 = value_30
        value_32 = local_t2p_l195889_a7653d7678_25
        value_33 = local_t2p_l195890_c1ef443a1b_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l195891_495209d8b7_34 = value_34
        value_36 = local_t2p_l195891_495209d8b7_34
        value_37 = local_t2p_l195889_a7653d7678_25
        value_38 = local_t2p_l195890_c1ef443a1b_30
        value_39 = local_t2p_l195885_7bfd4db48e_6
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l195879_cccf407c94_0
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = local_t2p_l195881_8fe0e7e43f_2
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_42, value_44, True)
        value_46 = local_t2p_l195880_5a889fe92a_1
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_45, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_40, value_49], 2)
        local_t2p_l195892_74267ddadc_50 = _Cell(value_50)
        value_52 = local_t2p_l195892_74267ddadc_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_53, True)
        value_55 = value_54
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_24, value_56], 2)
        local_t2p_l195893_57716cbd1d_57 = _Cell(value_57)
        value_59 = local_t2p_l195893_57716cbd1d_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_60, True)
        value_62 = value_61
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2337478____67ba9fd20a = False
def fn_resource_0_mjs_t2p_fn_2337478____67ba9fd20a(state, local_t2p_l199474_3256649138_0, local_t2p_l199475_f18eb70655_1, local_t2p_l199476_ea6281c1a1_2, local_t2p_l199477_1d268274ad_3, local_t2p_l199478_df89029376_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2337478____67ba9fd20a"
    if not _by_value:
        local_t2p_l199474_3256649138_0 = local_t2p_l199474_3256649138_0._value if not local_t2p_l199474_3256649138_0._state else local_t2p_l199474_3256649138_0.get()
        local_t2p_l199475_f18eb70655_1 = local_t2p_l199475_f18eb70655_1._value if not local_t2p_l199475_f18eb70655_1._state else local_t2p_l199475_f18eb70655_1.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2337478____67ba9fd20a, unit_232313f05355, unit_7b3fe7ddb961, unit_a3b0d496aa1c, unit_ac2a4879f67a, unit_e12ba3d6e9cf
    if not _linked_fn_resource_0_mjs_t2p_fn_2337478____67ba9fd20a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a3 as unit_a3b0d496aa1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_13 as unit_e12ba3d6e9cf
        _linked_fn_resource_0_mjs_t2p_fn_2337478____67ba9fd20a = True
    try:
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l199479_eba90c0979_6 = value_6
        value_8 = local_t2p_l199479_eba90c0979_6
        value_9 = local_t2p_l199474_3256649138_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l199475_f18eb70655_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e12ba3d6e9cf.fn_resource_0_mjs_t2p_call_2337499____2ef952687c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_e12ba3d6e9cf.fn_resource_0_mjs_t2p_call_2337499____2ef952687c, invoke, clone, state._function_code(unit_e12ba3d6e9cf.fn_resource_0_mjs_t2p_call_2337499____2ef952687c), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onPointerEnter", 1.0, "event=>{if(event.pointerType===`touch`)return;hovered.current=true;sync()}", False, True, value_18, True)
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "onPointerEnter", value_19, True)
        value_21 = local_t2p_l199479_eba90c0979_6
        value_22 = local_t2p_l199474_3256649138_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l199475_f18eb70655_1
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_a3b0d496aa1c.fn_resource_0_mjs_t2p_call_2337589____2bcb26ea4a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                return value_26(value_28, value_30)
            return _Function(unit_a3b0d496aa1c.fn_resource_0_mjs_t2p_call_2337589____2bcb26ea4a, invoke, clone, state._function_code(unit_a3b0d496aa1c.fn_resource_0_mjs_t2p_call_2337589____2bcb26ea4a), (state, capture0, capture1,))
        value_31 = value_26(value_23, value_25)
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onPointerLeave", 0.0, "()=>{hovered.current=false;sync()}", False, True, value_31, True)
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "onPointerLeave", value_32, True)
        value_34 = local_t2p_l199479_eba90c0979_6
        value_35 = value_34
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2694951____737c847451 = False
def fn_resource_0_mjs_t2p_call_2694951____737c847451(state, local_t2p_l212890_ae433e716e_0, local_t2p_l212891_52934dc7b2_1, local_t2p_l212892_9631bdabe3_2, local_t2p_l212893_05c7ebc126_3, local_t2p_l212894_b2ec73b5ae_4, local_t2p_l212895_aa62b7b1a1_5, local_t2p_l212896_7e31dd5fad_6, local_t2p_l212897_62134bed71_7, local_t2p_l212898_34511008c6_8, local_t2p_l212899_53c31f80d9_9, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2694951____737c847451"
    if not _by_value:
        local_t2p_l212890_ae433e716e_0 = local_t2p_l212890_ae433e716e_0._value if not local_t2p_l212890_ae433e716e_0._state else local_t2p_l212890_ae433e716e_0.get()
        local_t2p_l212891_52934dc7b2_1 = local_t2p_l212891_52934dc7b2_1._value if not local_t2p_l212891_52934dc7b2_1._state else local_t2p_l212891_52934dc7b2_1.get()
        local_t2p_l212892_9631bdabe3_2 = local_t2p_l212892_9631bdabe3_2._value if not local_t2p_l212892_9631bdabe3_2._state else local_t2p_l212892_9631bdabe3_2.get()
        local_t2p_l212893_05c7ebc126_3 = local_t2p_l212893_05c7ebc126_3._value if not local_t2p_l212893_05c7ebc126_3._state else local_t2p_l212893_05c7ebc126_3.get()
        local_t2p_l212894_b2ec73b5ae_4 = local_t2p_l212894_b2ec73b5ae_4._value if not local_t2p_l212894_b2ec73b5ae_4._state else local_t2p_l212894_b2ec73b5ae_4.get()
        local_t2p_l212895_aa62b7b1a1_5 = local_t2p_l212895_aa62b7b1a1_5._value if not local_t2p_l212895_aa62b7b1a1_5._state else local_t2p_l212895_aa62b7b1a1_5.get()
        local_t2p_l212896_7e31dd5fad_6 = local_t2p_l212896_7e31dd5fad_6._value if not local_t2p_l212896_7e31dd5fad_6._state else local_t2p_l212896_7e31dd5fad_6.get()
        local_t2p_l212897_62134bed71_7 = local_t2p_l212897_62134bed71_7._value if not local_t2p_l212897_62134bed71_7._state else local_t2p_l212897_62134bed71_7.get()
        local_t2p_l212899_53c31f80d9_9 = local_t2p_l212899_53c31f80d9_9._value if not local_t2p_l212899_53c31f80d9_9._state else local_t2p_l212899_53c31f80d9_9.get()
    global _linked_fn_resource_0_mjs_t2p_call_2694951____737c847451, unit_51fda80c043a, unit_b1efd9872e05
    if not _linked_fn_resource_0_mjs_t2p_call_2694951____737c847451:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_ec as unit_b1efd9872e05
        _linked_fn_resource_0_mjs_t2p_call_2694951____737c847451 = True
    try:
        value_11 = local_t2p_l212890_ae433e716e_0
        value_12 = local_t2p_l212891_52934dc7b2_1
        value_13 = local_t2p_l212892_9631bdabe3_2
        value_14 = local_t2p_l212893_05c7ebc126_3
        value_15 = local_t2p_l212894_b2ec73b5ae_4
        value_16 = local_t2p_l212895_aa62b7b1a1_5
        value_17 = local_t2p_l212899_53c31f80d9_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l212896_7e31dd5fad_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l212897_62134bed71_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l212899_53c31f80d9_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = local_t2p_l212899_53c31f80d9_9
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 1.0, True)
        value_27 = unit_b1efd9872e05.fn_resource_0_mjs_t2p_fn_2694951____de3bab6a82(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2745956____6cc27b7d16 = False
def fn_resource_0_mjs_t2p_fn_2745956____6cc27b7d16(state, local_t2p_l217685_b2cbe4a109_0, local_t2p_l217686_00f4543744_1, local_t2p_l217687_5b097b2582_2, local_t2p_l217688_e97246b927_3, local_t2p_l217689_e12a6010c1_4, local_t2p_l217690_0576eba2b4_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2745956____6cc27b7d16"
    if not _by_value:
        local_t2p_l217689_e12a6010c1_4 = local_t2p_l217689_e12a6010c1_4._value if not local_t2p_l217689_e12a6010c1_4._state else local_t2p_l217689_e12a6010c1_4.get()
        local_t2p_l217690_0576eba2b4_5 = local_t2p_l217690_0576eba2b4_5._value if not local_t2p_l217690_0576eba2b4_5._state else local_t2p_l217690_0576eba2b4_5.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2745956____6cc27b7d16, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_2745956____6cc27b7d16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_2745956____6cc27b7d16 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "range2", False, True)
        local_t2p_l217691_4b23a162c1_7 = value_7
        value_9 = local_t2p_l217691_4b23a162c1_7
        value_10 = _Vector([], 0)
        local_t2p_l217692_049e57ca8c_10 = _Cell(value_10)
        value_12 = local_t2p_l217692_049e57ca8c_10
        value_13 = value_12
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l217693_2ba3109900_16 = _Cell(value_16)
        value_18 = local_t2p_l217693_2ba3109900_16._value if not local_t2p_l217693_2ba3109900_16._state else local_t2p_l217693_2ba3109900_16.get()
        value_19 = local_t2p_l217689_e12a6010c1_4
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_19, True)
        value_21 = local_t2p_l217693_2ba3109900_16._value if not local_t2p_l217693_2ba3109900_16._state else local_t2p_l217693_2ba3109900_16.get()
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_21, True)
        local_t2p_l217693_2ba3109900_16._value = value_22
        local_t2p_l217693_2ba3109900_16._state = 0
        while True:
            value_23 = local_t2p_l217693_2ba3109900_16._value if not local_t2p_l217693_2ba3109900_16._state else local_t2p_l217693_2ba3109900_16.get()
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
            value_25 = local_t2p_l217690_0576eba2b4_5
            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_24, value_25, "Le", True)
            value_27 = value_26
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l217691_4b23a162c1_7
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
                local_t2p_l217694_2fa431da72_32 = value_32
                value_34 = local_t2p_l217694_2fa431da72_32
                value_35 = "push"
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
                local_t2p_l217695_5bec171347_37 = value_37
                value_39 = local_t2p_l217694_2fa431da72_32
                value_40 = local_t2p_l217695_5bec171347_37
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
                local_t2p_l217696_a2eb889cfa_41 = value_41
                value_43 = local_t2p_l217696_a2eb889cfa_41
                value_44 = local_t2p_l217694_2fa431da72_32
                value_45 = local_t2p_l217695_5bec171347_37
                value_46 = local_t2p_l217693_2ba3109900_16._value if not local_t2p_l217693_2ba3109900_16._state else local_t2p_l217693_2ba3109900_16.get()
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                value_48 = _Cell(value_47)
                value_49 = _Vector([value_48], 1)
                local_t2p_l217697_e29d2a974b_49 = _Cell(value_49)
                value_51 = local_t2p_l217697_e29d2a974b_49
                value_52 = value_51
                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_52, True)
                value_54 = value_53
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_55 = local_t2p_l217693_2ba3109900_16._value if not local_t2p_l217693_2ba3109900_16._state else local_t2p_l217693_2ba3109900_16.get()
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_55, True)
                local_t2p_l217693_2ba3109900_16._value = value_56
                local_t2p_l217693_2ba3109900_16._state = 0
                value_57 = local_t2p_l217693_2ba3109900_16._value if not local_t2p_l217693_2ba3109900_16._state else local_t2p_l217693_2ba3109900_16.get()
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_57, "i", True)
                value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_58, True)
                local_t2p_l217698_174371292c_59 = value_59
                value_61 = local_t2p_l217698_174371292c_59
                value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_61, 1.0, True)
                local_t2p_l217699_bce599fd6f_62 = value_62
                value_64 = local_t2p_l217693_2ba3109900_16._value if not local_t2p_l217693_2ba3109900_16._state else local_t2p_l217693_2ba3109900_16.get()
                value_65 = local_t2p_l217699_bce599fd6f_62
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_65, True)
                value_67 = local_t2p_l217698_174371292c_59
                value_68 = value_67
            except _Continue:
                continue
            except _Break:
                break
        value_69 = local_t2p_l217691_4b23a162c1_7
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2779232____bba27effd5 = False
def fn_resource_0_mjs_t2p_fn_2779232____bba27effd5(state, local_t2p_l218958_d54fdb4a66_0, local_t2p_l218959_757161bdbc_1, local_t2p_l218960_0df71dd24c_2, local_t2p_l218961_e28a0dcb03_3, local_t2p_l218962_4d7feae334_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2779232____bba27effd5"
    if not _by_value:
        local_t2p_l218961_e28a0dcb03_3 = local_t2p_l218961_e28a0dcb03_3._value if not local_t2p_l218961_e28a0dcb03_3._state else local_t2p_l218961_e28a0dcb03_3.get()
        local_t2p_l218962_4d7feae334_4 = local_t2p_l218962_4d7feae334_4._value if not local_t2p_l218962_4d7feae334_4._state else local_t2p_l218962_4d7feae334_4.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2779232____bba27effd5, unit_978244ecfe9e
    if not _linked_fn_resource_0_mjs_t2p_fn_2779232____bba27effd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_resource_0_mjs_t2p_fn_2779232____bba27effd5 = True
    try:
        value_6 = local_t2p_l218961_e28a0dcb03_3
        value_7 = local_t2p_l218962_4d7feae334_4
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2799178____98f397caa8 = False
def fn_resource_0_mjs_t2p_call_2799178____98f397caa8(state, local_t2p_l220137_7c2916b4b4_0, local_t2p_l220138_5c0525214c_1, local_t2p_l220139_6cb5dfb031_2, local_t2p_l220140_19e4fd8795_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2799178____98f397caa8"
    if not _by_value:
        local_t2p_l220137_7c2916b4b4_0 = local_t2p_l220137_7c2916b4b4_0._value if not local_t2p_l220137_7c2916b4b4_0._state else local_t2p_l220137_7c2916b4b4_0.get()
        local_t2p_l220138_5c0525214c_1 = local_t2p_l220138_5c0525214c_1._value if not local_t2p_l220138_5c0525214c_1._state else local_t2p_l220138_5c0525214c_1.get()
        local_t2p_l220139_6cb5dfb031_2 = local_t2p_l220139_6cb5dfb031_2._value if not local_t2p_l220139_6cb5dfb031_2._state else local_t2p_l220139_6cb5dfb031_2.get()
        local_t2p_l220140_19e4fd8795_3 = local_t2p_l220140_19e4fd8795_3._value if not local_t2p_l220140_19e4fd8795_3._state else local_t2p_l220140_19e4fd8795_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_2799178____98f397caa8, unit_51fda80c043a, unit_528d226c5cfb
    if not _linked_fn_resource_0_mjs_t2p_call_2799178____98f397caa8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3b as unit_528d226c5cfb
        _linked_fn_resource_0_mjs_t2p_call_2799178____98f397caa8 = True
    try:
        value_5 = local_t2p_l220140_19e4fd8795_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l220137_7c2916b4b4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l220138_5c0525214c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l220139_6cb5dfb031_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l220140_19e4fd8795_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_528d226c5cfb.fn_resource_0_mjs_t2p_fn_2799178____380bb3b33a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2871087____96fc2e35fb = False
def fn_resource_0_mjs_t2p_call_2871087____96fc2e35fb(state, local_t2p_l225400_0962fefc4b_0, local_t2p_l225401_b3fc99be19_1, local_t2p_l225402_5be8ff2579_2, local_t2p_l225403_8078d3cbb9_3, local_t2p_l225404_3eb1bc06fc_4, local_t2p_l225405_0123011f5c_5, local_t2p_l225406_e302fcae3c_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2871087____96fc2e35fb"
    if not _by_value:
        local_t2p_l225400_0962fefc4b_0 = local_t2p_l225400_0962fefc4b_0._value if not local_t2p_l225400_0962fefc4b_0._state else local_t2p_l225400_0962fefc4b_0.get()
        local_t2p_l225401_b3fc99be19_1 = local_t2p_l225401_b3fc99be19_1._value if not local_t2p_l225401_b3fc99be19_1._state else local_t2p_l225401_b3fc99be19_1.get()
        local_t2p_l225402_5be8ff2579_2 = local_t2p_l225402_5be8ff2579_2._value if not local_t2p_l225402_5be8ff2579_2._state else local_t2p_l225402_5be8ff2579_2.get()
        local_t2p_l225403_8078d3cbb9_3 = local_t2p_l225403_8078d3cbb9_3._value if not local_t2p_l225403_8078d3cbb9_3._state else local_t2p_l225403_8078d3cbb9_3.get()
        local_t2p_l225404_3eb1bc06fc_4 = local_t2p_l225404_3eb1bc06fc_4._value if not local_t2p_l225404_3eb1bc06fc_4._state else local_t2p_l225404_3eb1bc06fc_4.get()
        local_t2p_l225406_e302fcae3c_6 = local_t2p_l225406_e302fcae3c_6._value if not local_t2p_l225406_e302fcae3c_6._state else local_t2p_l225406_e302fcae3c_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_2871087____96fc2e35fb, unit_51fda80c043a, unit_75dd76458c95
    if not _linked_fn_resource_0_mjs_t2p_call_2871087____96fc2e35fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_50 as unit_75dd76458c95
        _linked_fn_resource_0_mjs_t2p_call_2871087____96fc2e35fb = True
    try:
        value_8 = local_t2p_l225400_0962fefc4b_0
        value_9 = local_t2p_l225401_b3fc99be19_1
        value_10 = local_t2p_l225402_5be8ff2579_2
        value_11 = local_t2p_l225406_e302fcae3c_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l225403_8078d3cbb9_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l225404_3eb1bc06fc_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l225406_e302fcae3c_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_75dd76458c95.fn_resource_0_mjs_t2p_fn_2871087____169bc0188f(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2879412____eb43e2906d = False
def fn_resource_0_mjs_t2p_fn_2879412____eb43e2906d(state, local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225849_0cf7591953_3, local_t2p_l225850_dff388e30e_4, local_t2p_l225851_d15fabec28_5, local_t2p_l225852_05e0112799_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2879412____eb43e2906d"
    if not _by_value:
        local_t2p_l225846_eb42a47145_0 = local_t2p_l225846_eb42a47145_0._value if not local_t2p_l225846_eb42a47145_0._state else local_t2p_l225846_eb42a47145_0.get()
        local_t2p_l225847_06cfaa39a5_1 = local_t2p_l225847_06cfaa39a5_1._value if not local_t2p_l225847_06cfaa39a5_1._state else local_t2p_l225847_06cfaa39a5_1.get()
        local_t2p_l225848_4f443856d8_2 = local_t2p_l225848_4f443856d8_2._value if not local_t2p_l225848_4f443856d8_2._state else local_t2p_l225848_4f443856d8_2.get()
        local_t2p_l225852_05e0112799_6 = local_t2p_l225852_05e0112799_6._value if not local_t2p_l225852_05e0112799_6._state else local_t2p_l225852_05e0112799_6.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2879412____eb43e2906d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_2879412____eb43e2906d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_2879412____eb43e2906d = True
    try:
        value_8 = local_t2p_l225852_05e0112799_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "type", True)
        value_10 = "paragraph"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l225853_5524479fa7_14 = value_14
        value_16 = local_t2p_l225853_5524479fa7_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l225852_05e0112799_6
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "children", True)
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "length", True)
            value_22 = 1.0
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_23, True)
            value_25 = value_24
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
            value_18 = value_26
        else:
            value_27 = local_t2p_l225853_5524479fa7_14
            value_18 = value_27
        value_28 = value_18
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        if value_29:
            value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "child", False, True)
            local_t2p_l225854_3d0be69d23_30 = value_30
            value_32 = local_t2p_l225852_05e0112799_6
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "children", True)
            value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_33, True)
            local_t2p_l225855_34df5cf053_34 = value_34
            value_36 = local_t2p_l225854_3d0be69d23_30
            local_t2p_l225856_64db9e53e5_36 = _Cell(None, False)
            value_38 = None
            try:
                try:
                    def value_40():
                        nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6
                        value_41 = local_t2p_l225855_34df5cf053_34
                        value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_41, 0.0, True)
                        local_t2p_l225856_64db9e53e5_36._value = value_42
                        local_t2p_l225856_64db9e53e5_36._state = 0
                    value_40()
                except _Thrown as value_39:
                    if value_39.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l225857_a9a4cf1d62_42 = _Cell(value_39.value)
                        value_44 = None
                        try:
                            try:
                                def value_46():
                                    nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6
                                    value_47 = None
                                    try:
                                        try:
                                            value_49 = local_t2p_l225855_34df5cf053_34
                                            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_49, True)
                                        except _Thrown as value_48:
                                            if value_48.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l225858_979ed00262_50 = _Cell(value_48.value)
                                            else:
                                                raise
                                    except BaseException as value_48:
                                        value_47 = value_48
                                    if not isinstance(value_47, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_47):
                                                pass
                                        except BaseException as value_48:
                                            value_47 = value_48
                                    if value_47 is not None:
                                        raise value_47
                                value_46()
                            except _Thrown as value_45:
                                if value_45.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l225859_17618158ef_51 = _Cell(value_45.value)
                                else:
                                    raise
                        except BaseException as value_45:
                            value_44 = value_45
                        if not isinstance(value_44, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_44):
                                    pass
                            except BaseException as value_45:
                                value_44 = value_45
                        if value_44 is not None:
                            raise value_44
                        value_53 = local_t2p_l225857_a9a4cf1d62_42._value if not local_t2p_l225857_a9a4cf1d62_42._state else local_t2p_l225857_a9a4cf1d62_42.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_53, True)
                    else:
                        raise
            except BaseException as value_39:
                value_38 = value_39
            if not isinstance(value_38, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_38):
                        pass
                except BaseException as value_39:
                    value_38 = value_39
            if value_38 is not None:
                raise value_38
            value_54 = local_t2p_l225856_64db9e53e5_36._value if not local_t2p_l225856_64db9e53e5_36._state else local_t2p_l225856_64db9e53e5_36.get()
            value_55 = value_54
            value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_55, True)
            value_57 = local_t2p_l225855_34df5cf053_34
            value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_57, 1.0, True)
            value_59 = local_t2p_l225854_3d0be69d23_30
            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "type", True)
            value_62 = "text"
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
            value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_61, value_63, True)
            value_65 = value_64
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
            local_t2p_l225860_872a252e68_66 = _Cell(value_66)
            while True:
                value_68 = True
                if not value_68:
                    break
                try:
                    def value_69():
                        nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6
                        value_70 = local_t2p_l225860_872a252e68_66._value if not local_t2p_l225860_872a252e68_66._state else local_t2p_l225860_872a252e68_66.get()
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
                        if value_71:
                            value_72 = local_t2p_l225854_3d0be69d23_30
                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
                            value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "position", True)
                            value_75 = 0.0
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_78 = value_77
                            value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_74, value_78, True)
                            value_80 = not (value_79)
                            value_81 = value_80
                            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                            local_t2p_l225860_872a252e68_66._value = value_82
                            local_t2p_l225860_872a252e68_66._state = 0
                        else:
                            raise _Break()
                        value_83 = local_t2p_l225860_872a252e68_66._value if not local_t2p_l225860_872a252e68_66._state else local_t2p_l225860_872a252e68_66.get()
                        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_83, True)
                        if value_84:
                            value_85 = local_t2p_l225847_06cfaa39a5_1
                            local_t2p_l225861_2ca79d73b5_85 = value_85
                            value_87 = local_t2p_l225861_2ca79d73b5_85
                            value_88 = "slice"
                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                            value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_87, value_89, True)
                            local_t2p_l225862_a6c10db7ac_90 = value_90
                            value_92 = local_t2p_l225861_2ca79d73b5_85
                            value_93 = local_t2p_l225862_a6c10db7ac_90
                            value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_92, value_93, True)
                            local_t2p_l225863_c6a6f66f2f_94 = value_94
                            value_96 = local_t2p_l225863_c6a6f66f2f_94
                            value_97 = local_t2p_l225861_2ca79d73b5_85
                            value_98 = local_t2p_l225862_a6c10db7ac_90
                            value_99 = local_t2p_l225854_3d0be69d23_30
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
                            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, "position", True)
                            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "start", True)
                            value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "offset", True)
                            value_104 = _Cell(value_103)
                            value_105 = local_t2p_l225854_3d0be69d23_30
                            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
                            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "position", True)
                            value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, "end", True)
                            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "offset", True)
                            value_110 = _Cell(value_109)
                            value_111 = _Vector([value_104, value_110], 2)
                            local_t2p_l225864_df64a10f0e_111 = _Cell(value_111)
                            value_113 = local_t2p_l225864_df64a10f0e_111
                            value_114 = value_113
                            value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_96, value_97, value_98, value_114, True)
                            value_116 = value_115
                            value_117 = local_t2p_l225854_3d0be69d23_30
                            value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
                            value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "value", True)
                            value_120 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_116, value_119, True)
                            value_121 = value_120
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                            local_t2p_l225860_872a252e68_66._value = value_122
                            local_t2p_l225860_872a252e68_66._state = 0
                        else:
                            raise _Break()
                        raise _Break()
                    value_69()
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
            value_123 = local_t2p_l225860_872a252e68_66._value if not local_t2p_l225860_872a252e68_66._state else local_t2p_l225860_872a252e68_66.get()
            value_124 = value_123
            value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
            if value_125:
                value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "match", False, True)
                local_t2p_l225865_44c872e344_126 = value_126
                value_128 = local_t2p_l225865_44c872e344_126
                def value_129():
                    nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6
                    value_130 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^!\\[([^\\]\\n]*)\\]\\(((?:\\/(?!\\/)|\\.{1,2}\\/|[a-z]:[\\\\/])[^\\n<>()[\\]\"']+\\.[a-z\\d]+)\\)$/iu", True)
                    local_t2p_l225866_b86dc4bd5b_130 = value_130
                    value_132 = local_t2p_l225866_b86dc4bd5b_130
                    value_133 = "exec"
                    value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                    value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_132, value_134, True)
                    local_t2p_l225867_e9d21eedfd_135 = value_135
                    value_137 = local_t2p_l225866_b86dc4bd5b_130
                    value_138 = local_t2p_l225867_e9d21eedfd_135
                    value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_137, value_138, True)
                    local_t2p_l225868_4961a8b22d_139 = value_139
                    value_141 = local_t2p_l225868_4961a8b22d_139
                    value_142 = local_t2p_l225866_b86dc4bd5b_130
                    value_143 = local_t2p_l225867_e9d21eedfd_135
                    value_144 = local_t2p_l225854_3d0be69d23_30
                    value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144, True)
                    value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_145, "value", True)
                    value_147 = _Cell(value_146)
                    value_148 = _Vector([value_147], 1)
                    local_t2p_l225869_c74db33852_148 = _Cell(value_148)
                    value_150 = local_t2p_l225869_c74db33852_148
                    value_151 = value_150
                    value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_141, value_142, value_143, value_151, True)
                    value_153 = value_152
                    return value_153
                value_154 = value_129()
                value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_128, value_154, True)
                def value_156():
                    nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6
                    value_157 = local_t2p_l225865_44c872e344_126
                    value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_160 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_158, value_159, True)
                    value_161 = not (value_160)
                    value_162 = value_161
                    value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                    local_t2p_l225870_e7916fa53b_163 = _Cell(value_163)
                    while True:
                        value_165 = True
                        if not value_165:
                            break
                        try:
                            value_166 = local_t2p_l225870_e7916fa53b_163._value if not local_t2p_l225870_e7916fa53b_163._state else local_t2p_l225870_e7916fa53b_163.get()
                            value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_166, True)
                            if value_167:
                                value_168 = local_t2p_l225865_44c872e344_126
                                value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168, True)
                                value_170 = 2.0
                                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_170,))
                                value_172 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_169, value_171, True)
                                local_t2p_l225871_c8e4050a72_172 = value_172
                                value_174 = local_t2p_l225871_c8e4050a72_172
                                value_175 = "includes"
                                value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                                value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_174, value_176, True)
                                local_t2p_l225872_6cc239440b_177 = value_177
                                value_179 = local_t2p_l225871_c8e4050a72_172
                                value_180 = local_t2p_l225872_6cc239440b_177
                                value_181 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_179, value_180, True)
                                local_t2p_l225873_3a6c6fa1fc_181 = value_181
                                value_183 = local_t2p_l225873_3a6c6fa1fc_181
                                value_184 = local_t2p_l225871_c8e4050a72_172
                                value_185 = local_t2p_l225872_6cc239440b_177
                                value_186 = " "
                                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                value_188 = _Cell(value_187)
                                value_189 = _Vector([value_188], 1)
                                local_t2p_l225874_6e46076552_189 = _Cell(value_189)
                                value_191 = local_t2p_l225874_6e46076552_189
                                value_192 = value_191
                                value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_183, value_184, value_185, value_192, True)
                                value_194 = value_193
                                local_t2p_l225870_e7916fa53b_163._value = value_194
                                local_t2p_l225870_e7916fa53b_163._state = 0
                            else:
                                raise _Break()
                            value_195 = local_t2p_l225870_e7916fa53b_163._value if not local_t2p_l225870_e7916fa53b_163._state else local_t2p_l225870_e7916fa53b_163.get()
                            value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_195, True)
                            if value_196:
                                value_197 = local_t2p_l225846_eb42a47145_0
                                value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197, True)
                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_200 = local_t2p_l225865_44c872e344_126
                                value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
                                value_202 = 2.0
                                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_202,))
                                value_204 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_201, value_203, True)
                                value_205 = _Cell(value_204)
                                value_206 = _Vector([value_205], 1)
                                local_t2p_l225875_25e10ba569_206 = _Cell(value_206)
                                value_208 = local_t2p_l225875_25e10ba569_206
                                value_209 = value_208
                                value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_198, value_199, value_209, "classifyFileType", True, True)
                                value_211 = "image"
                                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                                value_213 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_210, value_212, True)
                                value_214 = value_213
                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_214,))
                                local_t2p_l225870_e7916fa53b_163._value = value_215
                                local_t2p_l225870_e7916fa53b_163._state = 0
                            else:
                                raise _Break()
                            raise _Break()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            pass
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_216 = local_t2p_l225870_e7916fa53b_163._value if not local_t2p_l225870_e7916fa53b_163._state else local_t2p_l225870_e7916fa53b_163.get()
                    value_217 = value_216
                    return value_217
                value_218 = value_156()
                value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_218, True)
                if value_219:
                    def value_220():
                        nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6
                        value_221 = local_t2p_l225852_05e0112799_6
                        local_t2p_l225876_f251dca693_221 = value_221
                        value_223 = "children"
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                        local_t2p_l225877_3297bbb7d4_224 = value_224
                        value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l225878_ba75784b1d_226 = value_226
                        value_228 = local_t2p_l225878_ba75784b1d_226
                        value_229 = "image"
                        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_229,))
                        value_231 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, "type", value_230, True)
                        value_232 = local_t2p_l225878_ba75784b1d_226
                        value_233 = local_t2p_l225865_44c872e344_126
                        value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233, True)
                        value_235 = 1.0
                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_235,))
                        value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_234, value_236, True)
                        value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_232, "alt", value_237, True)
                        value_239 = local_t2p_l225878_ba75784b1d_226
                        value_240 = local_t2p_l225865_44c872e344_126
                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240, True)
                        value_242 = 2.0
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_242,))
                        value_244 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_241, value_243, True)
                        value_245 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_239, "url", value_244, True)
                        value_246 = local_t2p_l225878_ba75784b1d_226
                        value_247 = local_t2p_l225854_3d0be69d23_30
                        value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
                        value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_248, "position", True)
                        value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_246, "position", value_249, True)
                        value_251 = local_t2p_l225878_ba75784b1d_226
                        value_252 = value_251
                        value_253 = _Cell(value_252)
                        value_254 = _Vector([value_253], 1)
                        local_t2p_l225879_6706514914_254 = _Cell(value_254)
                        value_256 = local_t2p_l225879_6706514914_254
                        value_257 = value_256
                        value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_257, True)
                        local_t2p_l225880_a1aefac1a9_258 = value_258
                        value_260 = local_t2p_l225876_f251dca693_221
                        value_261 = local_t2p_l225877_3297bbb7d4_224
                        value_262 = local_t2p_l225880_a1aefac1a9_258
                        value_263 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_260, value_261, value_262, True, True)
                        value_264 = local_t2p_l225880_a1aefac1a9_258
                        value_265 = value_264
                        value_266 = value_265
                    value_220()
                else:
                    pass
            else:
                pass
        else:
            value_267 = local_t2p_l225852_05e0112799_6
            value_268 = "children"
            value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
            value_270 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_267, value_269, True)
            value_271 = value_270
            value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_271,))
            value_273 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_272, True)
            if value_273:
                value_274 = local_t2p_l225852_05e0112799_6
                value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_274, "children", True)
                value_276 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_275, True)
                local_t2p_l225881_ad990d0556_276 = value_276
                value_278 = local_t2p_l225881_ad990d0556_276
                value_279 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_278, 0.0, True)
                local_t2p_l225882_79937a77be_279 = value_279
                value_281 = None
                try:
                    try:
                        def value_283():
                            nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6, local_t2p_l225882_79937a77be_279
                            while True:
                                value_284 = local_t2p_l225882_79937a77be_279
                                value_285 = value_284 >= 0.0
                                value_286 = value_285
                                if not value_286:
                                    break
                                try:
                                    value_287 = local_t2p_l225881_ad990d0556_276
                                    value_288 = local_t2p_l225882_79937a77be_279
                                    value_289 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_287, value_288, True)
                                    local_t2p_l225883_fd3aa8eae3_289 = value_289
                                    value_291 = local_t2p_l225848_4f443856d8_2
                                    value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291, True)
                                    value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_294 = local_t2p_l225883_fd3aa8eae3_289
                                    value_295 = _Cell(value_294)
                                    value_296 = _Vector([value_295], 1)
                                    local_t2p_l225884_342de45c0b_296 = _Cell(value_296)
                                    value_298 = local_t2p_l225884_342de45c0b_296
                                    value_299 = value_298
                                    value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_292, value_293, value_299, "visit", True, True)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_301 = local_t2p_l225881_ad990d0556_276
                                    value_302 = local_t2p_l225882_79937a77be_279
                                    value_303 = value_302 + 1.0
                                    value_304 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_301, value_303, True)
                                    local_t2p_l225882_79937a77be_279 = value_304
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_283()
                    except _Thrown as value_282:
                        if value_282.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l225885_b5518c016b_304 = _Cell(value_282.value)
                            value_306 = None
                            try:
                                try:
                                    def value_308():
                                        nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6, local_t2p_l225882_79937a77be_279
                                        value_309 = local_t2p_l225881_ad990d0556_276
                                        value_310 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_309, True)
                                    value_308()
                                except _Thrown as value_307:
                                    if value_307.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l225886_fe3728f41a_310 = _Cell(value_307.value)
                                    else:
                                        raise
                            except BaseException as value_307:
                                value_306 = value_307
                            if not isinstance(value_306, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_306):
                                        pass
                                except BaseException as value_307:
                                    value_306 = value_307
                            if value_306 is not None:
                                raise value_306
                            value_312 = local_t2p_l225885_b5518c016b_304._value if not local_t2p_l225885_b5518c016b_304._state else local_t2p_l225885_b5518c016b_304.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_312, True)
                        else:
                            raise
                except BaseException as value_282:
                    value_281 = value_282
                if not isinstance(value_281, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_281):
                            def value_313():
                                nonlocal local_t2p_l225846_eb42a47145_0, local_t2p_l225847_06cfaa39a5_1, local_t2p_l225848_4f443856d8_2, local_t2p_l225852_05e0112799_6, local_t2p_l225882_79937a77be_279
                                value_314 = local_t2p_l225881_ad990d0556_276
                                value_315 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_314, True)
                            value_313()
                    except BaseException as value_282:
                        value_281 = value_282
                if value_281 is not None:
                    raise value_281
            else:
                pass
        value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_316)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2884014____f6e45936a8 = False
def fn_resource_0_mjs_t2p_fn_2884014____f6e45936a8(state, local_t2p_l226363_ca69d7caff_0, local_t2p_l226364_364780f8f1_1, local_t2p_l226365_74726cc9dc_2, local_t2p_l226366_bd38d7a0cd_3, local_t2p_l226367_e3ebd88122_4, local_t2p_l226368_575af51e8c_5, local_t2p_l226369_75faa941fc_6, local_t2p_l226370_fae385949b_7, local_t2p_l226371_eb61e55494_8, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2884014____f6e45936a8"
    if not _by_value:
        local_t2p_l226363_ca69d7caff_0 = local_t2p_l226363_ca69d7caff_0._value if not local_t2p_l226363_ca69d7caff_0._state else local_t2p_l226363_ca69d7caff_0.get()
        local_t2p_l226364_364780f8f1_1 = local_t2p_l226364_364780f8f1_1._value if not local_t2p_l226364_364780f8f1_1._state else local_t2p_l226364_364780f8f1_1.get()
        local_t2p_l226365_74726cc9dc_2 = local_t2p_l226365_74726cc9dc_2._value if not local_t2p_l226365_74726cc9dc_2._state else local_t2p_l226365_74726cc9dc_2.get()
        local_t2p_l226366_bd38d7a0cd_3 = local_t2p_l226366_bd38d7a0cd_3._value if not local_t2p_l226366_bd38d7a0cd_3._state else local_t2p_l226366_bd38d7a0cd_3.get()
        local_t2p_l226371_eb61e55494_8 = local_t2p_l226371_eb61e55494_8._value if not local_t2p_l226371_eb61e55494_8._state else local_t2p_l226371_eb61e55494_8.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2884014____f6e45936a8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_2884014____f6e45936a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_2884014____f6e45936a8 = True
    try:
        value_10 = local_t2p_l226371_eb61e55494_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l226364_364780f8f1_1
            local_t2p_l226372_3099fb603d_16 = value_16
            value_18 = local_t2p_l226372_3099fb603d_16
            value_19 = "exit"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
            local_t2p_l226373_70dadce3c2_21 = value_21
            value_23 = local_t2p_l226372_3099fb603d_16
            value_24 = local_t2p_l226373_70dadce3c2_21
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
            local_t2p_l226374_40bae224c6_25 = value_25
            value_27 = local_t2p_l226374_40bae224c6_25
            value_28 = local_t2p_l226372_3099fb603d_16
            value_29 = local_t2p_l226373_70dadce3c2_21
            value_30 = "chunkText"
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
            value_32 = _Cell(value_31)
            value_33 = _Vector([value_32], 1)
            local_t2p_l226375_fc06cc2f5f_33 = _Cell(value_33)
            value_35 = local_t2p_l226375_fc06cc2f5f_33
            value_36 = value_35
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_36, True)
            value_38 = value_37
            value_39 = local_t2p_l226364_364780f8f1_1
            local_t2p_l226376_8d38e0a32c_39 = value_39
            value_41 = local_t2p_l226376_8d38e0a32c_39
            value_42 = "exit"
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
            local_t2p_l226377_413d675999_44 = value_44
            value_46 = local_t2p_l226376_8d38e0a32c_39
            value_47 = local_t2p_l226377_413d675999_44
            value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
            local_t2p_l226378_231a602237_48 = value_48
            value_50 = local_t2p_l226378_231a602237_48
            value_51 = local_t2p_l226376_8d38e0a32c_39
            value_52 = local_t2p_l226377_413d675999_44
            value_53 = "paragraph"
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l226379_51568b9f4a_56 = _Cell(value_56)
            value_58 = local_t2p_l226379_51568b9f4a_56
            value_59 = value_58
            value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_59, True)
            value_61 = value_60
            value_62 = local_t2p_l226364_364780f8f1_1
            local_t2p_l226380_058f64ea52_62 = value_62
            value_64 = local_t2p_l226380_058f64ea52_62
            value_65 = "consume"
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
            local_t2p_l226381_810c81862b_67 = value_67
            value_69 = local_t2p_l226380_058f64ea52_62
            value_70 = local_t2p_l226381_810c81862b_67
            value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
            local_t2p_l226382_0296729bc9_71 = value_71
            value_73 = local_t2p_l226382_0296729bc9_71
            value_74 = local_t2p_l226380_058f64ea52_62
            value_75 = local_t2p_l226381_810c81862b_67
            value_76 = local_t2p_l226371_eb61e55494_8
            value_77 = _Cell(value_76)
            value_78 = _Vector([value_77], 1)
            local_t2p_l226383_a3e82f0be9_78 = _Cell(value_78)
            value_80 = local_t2p_l226383_a3e82f0be9_78
            value_81 = value_80
            value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_81, True)
            value_83 = value_82
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_84
        else:
            pass
        value_85 = local_t2p_l226363_ca69d7caff_0
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_88 = local_t2p_l226371_eb61e55494_8
        value_89 = _Cell(value_88)
        value_90 = _Vector([value_89], 1)
        local_t2p_l226384_412e9db36d_90 = _Cell(value_90)
        value_92 = local_t2p_l226384_412e9db36d_90
        value_93 = value_92
        value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_86, value_87, value_93, "markdownLineEnding", True, True)
        value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94, True)
        if value_95:
            value_96 = local_t2p_l226364_364780f8f1_1
            local_t2p_l226385_8f4f861f7e_96 = value_96
            value_98 = local_t2p_l226385_8f4f861f7e_96
            value_99 = "consume"
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
            value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_100, True)
            local_t2p_l226386_01668c4d6a_101 = value_101
            value_103 = local_t2p_l226385_8f4f861f7e_96
            value_104 = local_t2p_l226386_01668c4d6a_101
            value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_103, value_104, True)
            local_t2p_l226387_a702207fc4_105 = value_105
            value_107 = local_t2p_l226387_a702207fc4_105
            value_108 = local_t2p_l226385_8f4f861f7e_96
            value_109 = local_t2p_l226386_01668c4d6a_101
            value_110 = local_t2p_l226371_eb61e55494_8
            value_111 = _Cell(value_110)
            value_112 = _Vector([value_111], 1)
            local_t2p_l226388_912b9908ad_112 = _Cell(value_112)
            value_114 = local_t2p_l226388_912b9908ad_112
            value_115 = value_114
            value_116 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_107, value_108, value_109, value_115, True)
            value_117 = value_116
            value_118 = local_t2p_l226364_364780f8f1_1
            local_t2p_l226389_815773f397_118 = value_118
            value_120 = local_t2p_l226389_815773f397_118
            value_121 = "exit"
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
            value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_120, value_122, True)
            local_t2p_l226390_6de58966a3_123 = value_123
            value_125 = local_t2p_l226389_815773f397_118
            value_126 = local_t2p_l226390_6de58966a3_123
            value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_125, value_126, True)
            local_t2p_l226391_97b2f21c0d_127 = value_127
            value_129 = local_t2p_l226391_97b2f21c0d_127
            value_130 = local_t2p_l226389_815773f397_118
            value_131 = local_t2p_l226390_6de58966a3_123
            value_132 = "chunkText"
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
            value_134 = _Cell(value_133)
            value_135 = _Vector([value_134], 1)
            local_t2p_l226392_bfdd04e6e3_135 = _Cell(value_135)
            value_137 = local_t2p_l226392_bfdd04e6e3_135
            value_138 = value_137
            value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_129, value_130, value_131, value_138, True)
            value_140 = value_139
            value_141 = local_t2p_l226365_74726cc9dc_2
            value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
            return value_142
        else:
            pass
        value_143 = local_t2p_l226364_364780f8f1_1
        local_t2p_l226393_f12075e6f2_143 = value_143
        value_145 = local_t2p_l226393_f12075e6f2_143
        value_146 = "consume"
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
        value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_145, value_147, True)
        local_t2p_l226394_6cedbde612_148 = value_148
        value_150 = local_t2p_l226393_f12075e6f2_143
        value_151 = local_t2p_l226394_6cedbde612_148
        value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_150, value_151, True)
        local_t2p_l226395_22ab8b69de_152 = value_152
        value_154 = local_t2p_l226395_22ab8b69de_152
        value_155 = local_t2p_l226393_f12075e6f2_143
        value_156 = local_t2p_l226394_6cedbde612_148
        value_157 = local_t2p_l226371_eb61e55494_8
        value_158 = _Cell(value_157)
        value_159 = _Vector([value_158], 1)
        local_t2p_l226396_dde719e438_159 = _Cell(value_159)
        value_161 = local_t2p_l226396_dde719e438_159
        value_162 = value_161
        value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_154, value_155, value_156, value_162, True)
        value_164 = value_163
        value_165 = local_t2p_l226366_bd38d7a0cd_3
        value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
        return value_166
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_167
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2888244____80f5a3e79f = False
def fn_resource_0_mjs_t2p_call_2888244____80f5a3e79f(state, local_t2p_l226948_f9ab6ade56_0, local_t2p_l226949_fa3cc44728_1, local_t2p_l226950_30504d94ba_2, local_t2p_l226951_e0732508ef_3, local_t2p_l226952_c3299987ba_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2888244____80f5a3e79f"
    if not _by_value:
        local_t2p_l226948_f9ab6ade56_0 = local_t2p_l226948_f9ab6ade56_0._value if not local_t2p_l226948_f9ab6ade56_0._state else local_t2p_l226948_f9ab6ade56_0.get()
        local_t2p_l226949_fa3cc44728_1 = local_t2p_l226949_fa3cc44728_1._value if not local_t2p_l226949_fa3cc44728_1._state else local_t2p_l226949_fa3cc44728_1.get()
        local_t2p_l226950_30504d94ba_2 = local_t2p_l226950_30504d94ba_2._value if not local_t2p_l226950_30504d94ba_2._state else local_t2p_l226950_30504d94ba_2.get()
        local_t2p_l226951_e0732508ef_3 = local_t2p_l226951_e0732508ef_3._value if not local_t2p_l226951_e0732508ef_3._state else local_t2p_l226951_e0732508ef_3.get()
        local_t2p_l226952_c3299987ba_4 = local_t2p_l226952_c3299987ba_4._value if not local_t2p_l226952_c3299987ba_4._state else local_t2p_l226952_c3299987ba_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_2888244____80f5a3e79f, unit_51fda80c043a, unit_971a4d920b70
    if not _linked_fn_resource_0_mjs_t2p_call_2888244____80f5a3e79f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_84 as unit_971a4d920b70
        _linked_fn_resource_0_mjs_t2p_call_2888244____80f5a3e79f = True
    try:
        value_6 = local_t2p_l226948_f9ab6ade56_0
        value_7 = local_t2p_l226952_c3299987ba_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l226949_fa3cc44728_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l226950_30504d94ba_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l226951_e0732508ef_3
        value_14 = local_t2p_l226952_c3299987ba_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l226952_c3299987ba_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = local_t2p_l226952_c3299987ba_4
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 2.0, True)
        value_20 = unit_971a4d920b70.fn_resource_0_mjs_t2p_fn_2888244____a2fca005de(state, value_6, value_8, value_10, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2913146____8aee6734a4 = False
def fn_resource_0_mjs_t2p_fn_2913146____8aee6734a4(state, local_t2p_l229815_295f121bde_0, local_t2p_l229816_9b02815f15_1, local_t2p_l229817_1a97f911ae_2, local_t2p_l229818_75d1b53d94_3, local_t2p_l229819_fe2e13a385_4, local_t2p_l229820_acdb1b99a0_5, local_t2p_l229821_e0dc3f6c6c_6, local_t2p_l229822_09984000a9_7, local_t2p_l229823_98bb4d31cc_8, local_t2p_l229824_64b27117bc_9, local_t2p_l229825_01dc0cbb15_10, local_t2p_l229826_0313e1af25_11, local_t2p_l229827_50a340a316_12, local_t2p_l229828_fe318d6ed2_13, local_t2p_l229829_f09202b6eb_14, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2913146____8aee6734a4"
    if not _by_value:
        local_t2p_l229815_295f121bde_0 = local_t2p_l229815_295f121bde_0._value if not local_t2p_l229815_295f121bde_0._state else local_t2p_l229815_295f121bde_0.get()
        local_t2p_l229816_9b02815f15_1 = local_t2p_l229816_9b02815f15_1._value if not local_t2p_l229816_9b02815f15_1._state else local_t2p_l229816_9b02815f15_1.get()
        local_t2p_l229817_1a97f911ae_2 = local_t2p_l229817_1a97f911ae_2._value if not local_t2p_l229817_1a97f911ae_2._state else local_t2p_l229817_1a97f911ae_2.get()
        local_t2p_l229818_75d1b53d94_3 = local_t2p_l229818_75d1b53d94_3._value if not local_t2p_l229818_75d1b53d94_3._state else local_t2p_l229818_75d1b53d94_3.get()
        local_t2p_l229819_fe2e13a385_4 = local_t2p_l229819_fe2e13a385_4._value if not local_t2p_l229819_fe2e13a385_4._state else local_t2p_l229819_fe2e13a385_4.get()
        local_t2p_l229820_acdb1b99a0_5 = local_t2p_l229820_acdb1b99a0_5._value if not local_t2p_l229820_acdb1b99a0_5._state else local_t2p_l229820_acdb1b99a0_5.get()
        local_t2p_l229821_e0dc3f6c6c_6 = local_t2p_l229821_e0dc3f6c6c_6._value if not local_t2p_l229821_e0dc3f6c6c_6._state else local_t2p_l229821_e0dc3f6c6c_6.get()
        local_t2p_l229822_09984000a9_7 = local_t2p_l229822_09984000a9_7._value if not local_t2p_l229822_09984000a9_7._state else local_t2p_l229822_09984000a9_7.get()
        local_t2p_l229823_98bb4d31cc_8 = local_t2p_l229823_98bb4d31cc_8._value if not local_t2p_l229823_98bb4d31cc_8._state else local_t2p_l229823_98bb4d31cc_8.get()
        local_t2p_l229824_64b27117bc_9 = local_t2p_l229824_64b27117bc_9._value if not local_t2p_l229824_64b27117bc_9._state else local_t2p_l229824_64b27117bc_9.get()
        local_t2p_l229829_f09202b6eb_14 = local_t2p_l229829_f09202b6eb_14._value if not local_t2p_l229829_f09202b6eb_14._state else local_t2p_l229829_f09202b6eb_14.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2913146____8aee6734a4, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_2913146____8aee6734a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_2913146____8aee6734a4 = True
    try:
        value_16 = local_t2p_l229829_f09202b6eb_14
        value_17 = 60.0
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = local_t2p_l229816_9b02815f15_1
            local_t2p_l229830_e6d1c8e914_23 = value_23
            value_25 = local_t2p_l229830_e6d1c8e914_23
            value_26 = "enter"
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
            local_t2p_l229831_ba677c929d_28 = value_28
            value_30 = local_t2p_l229830_e6d1c8e914_23
            value_31 = local_t2p_l229831_ba677c929d_28
            value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
            local_t2p_l229832_a6262b3cdc_32 = value_32
            value_34 = local_t2p_l229832_a6262b3cdc_32
            value_35 = local_t2p_l229830_e6d1c8e914_23
            value_36 = local_t2p_l229831_ba677c929d_28
            value_37 = local_t2p_l229818_75d1b53d94_3
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_38], 1)
            local_t2p_l229833_1edac2c73f_39 = _Cell(value_39)
            value_41 = local_t2p_l229833_1edac2c73f_39
            value_42 = value_41
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_42, True)
            value_44 = value_43
            value_45 = local_t2p_l229816_9b02815f15_1
            local_t2p_l229834_de0936a5d9_45 = value_45
            value_47 = local_t2p_l229834_de0936a5d9_45
            value_48 = "enter"
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
            local_t2p_l229835_1b925dc03e_50 = value_50
            value_52 = local_t2p_l229834_de0936a5d9_45
            value_53 = local_t2p_l229835_1b925dc03e_50
            value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
            local_t2p_l229836_04ee3b5cc7_54 = value_54
            value_56 = local_t2p_l229836_04ee3b5cc7_54
            value_57 = local_t2p_l229834_de0936a5d9_45
            value_58 = local_t2p_l229835_1b925dc03e_50
            value_59 = local_t2p_l229819_fe2e13a385_4
            value_60 = _Cell(value_59)
            value_61 = _Vector([value_60], 1)
            local_t2p_l229837_bf37896ec0_61 = _Cell(value_61)
            value_63 = local_t2p_l229837_bf37896ec0_61
            value_64 = value_63
            value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_64, True)
            value_66 = value_65
            value_67 = local_t2p_l229816_9b02815f15_1
            local_t2p_l229838_83789a5632_67 = value_67
            value_69 = local_t2p_l229838_83789a5632_67
            value_70 = "enter"
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_69, value_71, True)
            local_t2p_l229839_f9f6af5d5d_72 = value_72
            value_74 = local_t2p_l229838_83789a5632_67
            value_75 = local_t2p_l229839_f9f6af5d5d_72
            value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_74, value_75, True)
            local_t2p_l229840_a09845cd67_76 = value_76
            value_78 = local_t2p_l229840_a09845cd67_76
            value_79 = local_t2p_l229838_83789a5632_67
            value_80 = local_t2p_l229839_f9f6af5d5d_72
            value_81 = local_t2p_l229820_acdb1b99a0_5
            value_82 = _Cell(value_81)
            value_83 = _Vector([value_82], 1)
            local_t2p_l229841_cc138fb793_83 = _Cell(value_83)
            value_85 = local_t2p_l229841_cc138fb793_83
            value_86 = value_85
            value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_78, value_79, value_80, value_86, True)
            value_88 = value_87
            value_89 = local_t2p_l229816_9b02815f15_1
            local_t2p_l229842_348fc23f53_89 = value_89
            value_91 = local_t2p_l229842_348fc23f53_89
            value_92 = "consume"
            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
            value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_91, value_93, True)
            local_t2p_l229843_b0d180c7f7_94 = value_94
            value_96 = local_t2p_l229842_348fc23f53_89
            value_97 = local_t2p_l229843_b0d180c7f7_94
            value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_96, value_97, True)
            local_t2p_l229844_7291bf4cf0_98 = value_98
            value_100 = local_t2p_l229844_7291bf4cf0_98
            value_101 = local_t2p_l229842_348fc23f53_89
            value_102 = local_t2p_l229843_b0d180c7f7_94
            value_103 = local_t2p_l229829_f09202b6eb_14
            value_104 = _Cell(value_103)
            value_105 = _Vector([value_104], 1)
            local_t2p_l229845_9b28b554da_105 = _Cell(value_105)
            value_107 = local_t2p_l229845_9b28b554da_105
            value_108 = value_107
            value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_100, value_101, value_102, value_108, True)
            value_110 = value_109
            value_111 = local_t2p_l229816_9b02815f15_1
            local_t2p_l229846_be940ff34f_111 = value_111
            value_113 = local_t2p_l229846_be940ff34f_111
            value_114 = "exit"
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
            value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_113, value_115, True)
            local_t2p_l229847_dd99fe7945_116 = value_116
            value_118 = local_t2p_l229846_be940ff34f_111
            value_119 = local_t2p_l229847_dd99fe7945_116
            value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_118, value_119, True)
            local_t2p_l229848_dcda800ad2_120 = value_120
            value_122 = local_t2p_l229848_dcda800ad2_120
            value_123 = local_t2p_l229846_be940ff34f_111
            value_124 = local_t2p_l229847_dd99fe7945_116
            value_125 = local_t2p_l229820_acdb1b99a0_5
            value_126 = _Cell(value_125)
            value_127 = _Vector([value_126], 1)
            local_t2p_l229849_da09eaa333_127 = _Cell(value_127)
            value_129 = local_t2p_l229849_da09eaa333_127
            value_130 = value_129
            value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_122, value_123, value_124, value_130, True)
            value_132 = value_131
            value_133 = local_t2p_l229823_98bb4d31cc_8
            value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
            return value_134
        else:
            pass
        value_135 = local_t2p_l229829_f09202b6eb_14
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_137 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_135, value_136, True)
        value_138 = value_137
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
        local_t2p_l229850_025e6811e4_139 = _Cell(value_139)
        while True:
            value_141 = True
            if not value_141:
                break
            try:
                value_142 = local_t2p_l229850_025e6811e4_139._value if not local_t2p_l229850_025e6811e4_139._state else local_t2p_l229850_025e6811e4_139.get()
                value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_142, True)
                value_144 = not (value_143)
                if value_144:
                    value_145 = local_t2p_l229829_f09202b6eb_14
                    value_146 = 32.0
                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                    value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_145, value_147, True)
                    value_149 = value_148
                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                    local_t2p_l229850_025e6811e4_139._value = value_150
                    local_t2p_l229850_025e6811e4_139._state = 0
                else:
                    raise _Break()
                value_151 = local_t2p_l229850_025e6811e4_139._value if not local_t2p_l229850_025e6811e4_139._state else local_t2p_l229850_025e6811e4_139.get()
                value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_151, True)
                value_153 = not (value_152)
                if value_153:
                    value_154 = local_t2p_l229829_f09202b6eb_14
                    value_155 = 41.0
                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
                    value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_154, value_156, True)
                    value_158 = value_157
                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_158,))
                    local_t2p_l229850_025e6811e4_139._value = value_159
                    local_t2p_l229850_025e6811e4_139._state = 0
                else:
                    raise _Break()
                value_160 = local_t2p_l229850_025e6811e4_139._value if not local_t2p_l229850_025e6811e4_139._state else local_t2p_l229850_025e6811e4_139.get()
                value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
                value_162 = not (value_161)
                if value_162:
                    value_163 = local_t2p_l229815_295f121bde_0
                    value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
                    value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_166 = local_t2p_l229829_f09202b6eb_14
                    value_167 = _Cell(value_166)
                    value_168 = _Vector([value_167], 1)
                    local_t2p_l229851_8568072f0b_168 = _Cell(value_168)
                    value_170 = local_t2p_l229851_8568072f0b_168
                    value_171 = value_170
                    value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_164, value_165, value_171, "asciiControl", True, True)
                    local_t2p_l229850_025e6811e4_139._value = value_172
                    local_t2p_l229850_025e6811e4_139._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_173 = local_t2p_l229850_025e6811e4_139._value if not local_t2p_l229850_025e6811e4_139._state else local_t2p_l229850_025e6811e4_139.get()
        value_174 = value_173
        value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_174, True)
        if value_175:
            value_176 = local_t2p_l229817_1a97f911ae_2
            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_178 = local_t2p_l229829_f09202b6eb_14
            value_179 = _Cell(value_178)
            value_180 = _Vector([value_179], 1)
            local_t2p_l229852_3783a7e9a1_180 = _Cell(value_180)
            value_182 = local_t2p_l229852_3783a7e9a1_180
            value_183 = value_182
            value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_176, value_177, value_183, "nok", True, True)
            return value_184
        else:
            pass
        value_185 = local_t2p_l229816_9b02815f15_1
        local_t2p_l229853_0142dc9e77_185 = value_185
        value_187 = local_t2p_l229853_0142dc9e77_185
        value_188 = "enter"
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
        value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_187, value_189, True)
        local_t2p_l229854_b8bb4de6e1_190 = value_190
        value_192 = local_t2p_l229853_0142dc9e77_185
        value_193 = local_t2p_l229854_b8bb4de6e1_190
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_192, value_193, True)
        local_t2p_l229855_9ca31194ea_194 = value_194
        value_196 = local_t2p_l229855_9ca31194ea_194
        value_197 = local_t2p_l229853_0142dc9e77_185
        value_198 = local_t2p_l229854_b8bb4de6e1_190
        value_199 = local_t2p_l229818_75d1b53d94_3
        value_200 = _Cell(value_199)
        value_201 = _Vector([value_200], 1)
        local_t2p_l229856_292533972b_201 = _Cell(value_201)
        value_203 = local_t2p_l229856_292533972b_201
        value_204 = value_203
        value_205 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_196, value_197, value_198, value_204, True)
        value_206 = value_205
        value_207 = local_t2p_l229816_9b02815f15_1
        local_t2p_l229857_b80ce85a06_207 = value_207
        value_209 = local_t2p_l229857_b80ce85a06_207
        value_210 = "enter"
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
        value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_209, value_211, True)
        local_t2p_l229858_7f7a024270_212 = value_212
        value_214 = local_t2p_l229857_b80ce85a06_207
        value_215 = local_t2p_l229858_7f7a024270_212
        value_216 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_214, value_215, True)
        local_t2p_l229859_07b03b7b9a_216 = value_216
        value_218 = local_t2p_l229859_07b03b7b9a_216
        value_219 = local_t2p_l229857_b80ce85a06_207
        value_220 = local_t2p_l229858_7f7a024270_212
        value_221 = local_t2p_l229821_e0dc3f6c6c_6
        value_222 = _Cell(value_221)
        value_223 = _Vector([value_222], 1)
        local_t2p_l229860_aa94969d4d_223 = _Cell(value_223)
        value_225 = local_t2p_l229860_aa94969d4d_223
        value_226 = value_225
        value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_218, value_219, value_220, value_226, True)
        value_228 = value_227
        value_229 = local_t2p_l229816_9b02815f15_1
        local_t2p_l229861_3207aa67a6_229 = value_229
        value_231 = local_t2p_l229861_3207aa67a6_229
        value_232 = "enter"
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
        value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_231, value_233, True)
        local_t2p_l229862_501f60d084_234 = value_234
        value_236 = local_t2p_l229861_3207aa67a6_229
        value_237 = local_t2p_l229862_501f60d084_234
        value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_236, value_237, True)
        local_t2p_l229863_928a75381c_238 = value_238
        value_240 = local_t2p_l229863_928a75381c_238
        value_241 = local_t2p_l229861_3207aa67a6_229
        value_242 = local_t2p_l229862_501f60d084_234
        value_243 = local_t2p_l229822_09984000a9_7
        value_244 = _Cell(value_243)
        value_245 = _Vector([value_244], 1)
        local_t2p_l229864_932d03e90d_245 = _Cell(value_245)
        value_247 = local_t2p_l229864_932d03e90d_245
        value_248 = value_247
        value_249 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_240, value_241, value_242, value_248, True)
        value_250 = value_249
        value_251 = local_t2p_l229816_9b02815f15_1
        local_t2p_l229865_e2ce16b362_251 = value_251
        value_253 = local_t2p_l229865_e2ce16b362_251
        value_254 = "enter"
        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
        value_256 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_253, value_255, True)
        local_t2p_l229866_05749682e3_256 = value_256
        value_258 = local_t2p_l229865_e2ce16b362_251
        value_259 = local_t2p_l229866_05749682e3_256
        value_260 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_258, value_259, True)
        local_t2p_l229867_13a38b94d2_260 = value_260
        value_262 = local_t2p_l229867_13a38b94d2_260
        value_263 = local_t2p_l229865_e2ce16b362_251
        value_264 = local_t2p_l229866_05749682e3_256
        value_265 = "chunkString"
        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
        value_267 = _Cell(value_266)
        value_268 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l229868_5e11614602_268 = value_268
        value_270 = local_t2p_l229868_5e11614602_268
        value_271 = "string"
        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
        value_273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_270, "contentType", value_272, True)
        value_274 = local_t2p_l229868_5e11614602_268
        value_275 = value_274
        value_276 = _Cell(value_275)
        value_277 = _Vector([value_267, value_276], 2)
        local_t2p_l229869_377fb51ea9_277 = _Cell(value_277)
        value_279 = local_t2p_l229869_377fb51ea9_277
        value_280 = value_279
        value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_262, value_263, value_264, value_280, True)
        value_282 = value_281
        value_283 = local_t2p_l229824_64b27117bc_9
        value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283, True)
        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_286 = local_t2p_l229829_f09202b6eb_14
        value_287 = _Cell(value_286)
        value_288 = _Vector([value_287], 1)
        local_t2p_l229870_59d0a9065e_288 = _Cell(value_288)
        value_290 = local_t2p_l229870_59d0a9065e_288
        value_291 = value_290
        value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_284, value_285, value_291, "raw", True, True)
        return value_292
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_293
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2945488____4dc59b12ed = False
def fn_resource_0_mjs_t2p_call_2945488____4dc59b12ed(state, local_t2p_l234482_2870ff1a22_0, local_t2p_l234483_638951e3e0_1, local_t2p_l234484_dff249bb97_2, local_t2p_l234485_b9a32fe97a_3, local_t2p_l234486_0e8edc5f9f_4, local_t2p_l234487_99e5219650_5, local_t2p_l234488_870df7c053_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2945488____4dc59b12ed"
    if not _by_value:
        local_t2p_l234482_2870ff1a22_0 = local_t2p_l234482_2870ff1a22_0._value if not local_t2p_l234482_2870ff1a22_0._state else local_t2p_l234482_2870ff1a22_0.get()
        local_t2p_l234483_638951e3e0_1 = local_t2p_l234483_638951e3e0_1._value if not local_t2p_l234483_638951e3e0_1._state else local_t2p_l234483_638951e3e0_1.get()
        local_t2p_l234484_dff249bb97_2 = local_t2p_l234484_dff249bb97_2._value if not local_t2p_l234484_dff249bb97_2._state else local_t2p_l234484_dff249bb97_2.get()
        local_t2p_l234485_b9a32fe97a_3 = local_t2p_l234485_b9a32fe97a_3._value if not local_t2p_l234485_b9a32fe97a_3._state else local_t2p_l234485_b9a32fe97a_3.get()
        local_t2p_l234486_0e8edc5f9f_4 = local_t2p_l234486_0e8edc5f9f_4._value if not local_t2p_l234486_0e8edc5f9f_4._state else local_t2p_l234486_0e8edc5f9f_4.get()
        local_t2p_l234487_99e5219650_5 = local_t2p_l234487_99e5219650_5._value if not local_t2p_l234487_99e5219650_5._state else local_t2p_l234487_99e5219650_5.get()
        local_t2p_l234488_870df7c053_6 = local_t2p_l234488_870df7c053_6._value if not local_t2p_l234488_870df7c053_6._state else local_t2p_l234488_870df7c053_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_2945488____4dc59b12ed, unit_51fda80c043a, unit_93527d4c2307
    if not _linked_fn_resource_0_mjs_t2p_call_2945488____4dc59b12ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b2 as unit_93527d4c2307
        _linked_fn_resource_0_mjs_t2p_call_2945488____4dc59b12ed = True
    try:
        value_8 = local_t2p_l234482_2870ff1a22_0
        value_9 = local_t2p_l234483_638951e3e0_1
        value_10 = local_t2p_l234484_dff249bb97_2
        value_11 = local_t2p_l234488_870df7c053_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l234485_b9a32fe97a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l234486_0e8edc5f9f_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l234487_99e5219650_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l234488_870df7c053_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_93527d4c2307.fn_resource_0_mjs_t2p_fn_2945488____3e71098a56(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2982579____2314d70cf2 = False
def fn_resource_0_mjs_t2p_call_2982579____2314d70cf2(state, local_t2p_l238522_61d654ba1d_0, local_t2p_l238523_ebfd8b0f06_1, local_t2p_l238524_9af639a1f4_2, local_t2p_l238525_6e0bc9a6ac_3, local_t2p_l238526_a501b879da_4, local_t2p_l238527_ae670b822e_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2982579____2314d70cf2"
    if not _by_value:
        local_t2p_l238522_61d654ba1d_0 = local_t2p_l238522_61d654ba1d_0._value if not local_t2p_l238522_61d654ba1d_0._state else local_t2p_l238522_61d654ba1d_0.get()
        local_t2p_l238523_ebfd8b0f06_1 = local_t2p_l238523_ebfd8b0f06_1._value if not local_t2p_l238523_ebfd8b0f06_1._state else local_t2p_l238523_ebfd8b0f06_1.get()
        local_t2p_l238524_9af639a1f4_2 = local_t2p_l238524_9af639a1f4_2._value if not local_t2p_l238524_9af639a1f4_2._state else local_t2p_l238524_9af639a1f4_2.get()
        local_t2p_l238525_6e0bc9a6ac_3 = local_t2p_l238525_6e0bc9a6ac_3._value if not local_t2p_l238525_6e0bc9a6ac_3._state else local_t2p_l238525_6e0bc9a6ac_3.get()
        local_t2p_l238526_a501b879da_4 = local_t2p_l238526_a501b879da_4._value if not local_t2p_l238526_a501b879da_4._state else local_t2p_l238526_a501b879da_4.get()
        local_t2p_l238527_ae670b822e_5 = local_t2p_l238527_ae670b822e_5._value if not local_t2p_l238527_ae670b822e_5._state else local_t2p_l238527_ae670b822e_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_2982579____2314d70cf2, unit_309481777928, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_2982579____2314d70cf2:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_00 as unit_309481777928
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_2982579____2314d70cf2 = True
    try:
        value_7 = local_t2p_l238522_61d654ba1d_0
        value_8 = local_t2p_l238523_ebfd8b0f06_1
        value_9 = local_t2p_l238527_ae670b822e_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l238524_9af639a1f4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l238525_6e0bc9a6ac_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l238526_a501b879da_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l238527_ae670b822e_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l238527_ae670b822e_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = unit_309481777928.fn_resource_0_mjs_t2p_fn_2982579____a9059bedbb(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3034454____ed6161e86f = False
def fn_resource_0_mjs_t2p_call_3034454____ed6161e86f(state, local_t2p_l243994_d3c296712e_0, local_t2p_l243995_1ee51645ff_1, local_t2p_l243996_fdd8c45a55_2, local_t2p_l243997_4da1ec4afb_3, local_t2p_l243998_ce8db8d0ae_4, local_t2p_l243999_b9d8545804_5, local_t2p_l244000_727990c11b_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3034454____ed6161e86f"
    if not _by_value:
        local_t2p_l243994_d3c296712e_0 = local_t2p_l243994_d3c296712e_0._value if not local_t2p_l243994_d3c296712e_0._state else local_t2p_l243994_d3c296712e_0.get()
        local_t2p_l243995_1ee51645ff_1 = local_t2p_l243995_1ee51645ff_1._value if not local_t2p_l243995_1ee51645ff_1._state else local_t2p_l243995_1ee51645ff_1.get()
        local_t2p_l243996_fdd8c45a55_2 = local_t2p_l243996_fdd8c45a55_2._value if not local_t2p_l243996_fdd8c45a55_2._state else local_t2p_l243996_fdd8c45a55_2.get()
        local_t2p_l243997_4da1ec4afb_3 = local_t2p_l243997_4da1ec4afb_3._value if not local_t2p_l243997_4da1ec4afb_3._state else local_t2p_l243997_4da1ec4afb_3.get()
        local_t2p_l243998_ce8db8d0ae_4 = local_t2p_l243998_ce8db8d0ae_4._value if not local_t2p_l243998_ce8db8d0ae_4._state else local_t2p_l243998_ce8db8d0ae_4.get()
        local_t2p_l243999_b9d8545804_5 = local_t2p_l243999_b9d8545804_5._value if not local_t2p_l243999_b9d8545804_5._state else local_t2p_l243999_b9d8545804_5.get()
        local_t2p_l244000_727990c11b_6 = local_t2p_l244000_727990c11b_6._value if not local_t2p_l244000_727990c11b_6._state else local_t2p_l244000_727990c11b_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_3034454____ed6161e86f, unit_307ec14e26f5, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_3034454____ed6161e86f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_30 as unit_307ec14e26f5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_3034454____ed6161e86f = True
    try:
        value_8 = local_t2p_l243994_d3c296712e_0
        value_9 = local_t2p_l243995_1ee51645ff_1
        value_10 = local_t2p_l243996_fdd8c45a55_2
        value_11 = local_t2p_l244000_727990c11b_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l243997_4da1ec4afb_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l243998_ce8db8d0ae_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l243999_b9d8545804_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l244000_727990c11b_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_307ec14e26f5.fn_resource_0_mjs_t2p_fn_3034454____53aa3ed9e3(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3066158____dde13fa6c3 = False
def fn_resource_0_mjs_t2p_call_3066158____dde13fa6c3(state, local_t2p_l246738_a9b65f29fd_0, local_t2p_l246739_5921025fb5_1, local_t2p_l246740_f6a78cf8ad_2, local_t2p_l246741_1e93436b6c_3, local_t2p_l246742_06927d3664_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3066158____dde13fa6c3"
    if not _by_value:
        local_t2p_l246738_a9b65f29fd_0 = local_t2p_l246738_a9b65f29fd_0._value if not local_t2p_l246738_a9b65f29fd_0._state else local_t2p_l246738_a9b65f29fd_0.get()
        local_t2p_l246739_5921025fb5_1 = local_t2p_l246739_5921025fb5_1._value if not local_t2p_l246739_5921025fb5_1._state else local_t2p_l246739_5921025fb5_1.get()
        local_t2p_l246740_f6a78cf8ad_2 = local_t2p_l246740_f6a78cf8ad_2._value if not local_t2p_l246740_f6a78cf8ad_2._state else local_t2p_l246740_f6a78cf8ad_2.get()
        local_t2p_l246741_1e93436b6c_3 = local_t2p_l246741_1e93436b6c_3._value if not local_t2p_l246741_1e93436b6c_3._state else local_t2p_l246741_1e93436b6c_3.get()
        local_t2p_l246742_06927d3664_4 = local_t2p_l246742_06927d3664_4._value if not local_t2p_l246742_06927d3664_4._state else local_t2p_l246742_06927d3664_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_3066158____dde13fa6c3, unit_792bfed278a8
    if not _linked_fn_resource_0_mjs_t2p_call_3066158____dde13fa6c3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_fe as unit_792bfed278a8
        _linked_fn_resource_0_mjs_t2p_call_3066158____dde13fa6c3 = True
    try:
        value_6 = local_t2p_l246738_a9b65f29fd_0
        value_7 = local_t2p_l246742_06927d3664_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l246739_5921025fb5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l246740_f6a78cf8ad_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l246741_1e93436b6c_3
        value_14 = _Cell(value_13)
        value_15 = unit_792bfed278a8.fn_resource_0_mjs_t2p_fn_3066158____41ced9dd17(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2157772____acbafba95c = False
def fn_resource_0_mjs_t2p_call_2157772____acbafba95c(state, local_t2p_l257091_e052c58958_0, local_t2p_l257092_baa131948b_1, local_t2p_l257093_46064d45d1_2, local_t2p_l257094_d71ef4d94e_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2157772____acbafba95c"
    if not _by_value:
        local_t2p_l257091_e052c58958_0 = local_t2p_l257091_e052c58958_0._value if not local_t2p_l257091_e052c58958_0._state else local_t2p_l257091_e052c58958_0.get()
        local_t2p_l257092_baa131948b_1 = local_t2p_l257092_baa131948b_1._value if not local_t2p_l257092_baa131948b_1._state else local_t2p_l257092_baa131948b_1.get()
        local_t2p_l257094_d71ef4d94e_3 = local_t2p_l257094_d71ef4d94e_3._value if not local_t2p_l257094_d71ef4d94e_3._state else local_t2p_l257094_d71ef4d94e_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_2157772____acbafba95c, unit_30d09e8d5c0d, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_2157772____acbafba95c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_87 as unit_30d09e8d5c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_2157772____acbafba95c = True
    try:
        value_5 = local_t2p_l257094_d71ef4d94e_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l257091_e052c58958_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l257092_baa131948b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l257094_d71ef4d94e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_30d09e8d5c0d.fn_resource_0_mjs_t2p_fn_2157772____5dfd07cdef(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2226732____c73c66cc59 = False
def fn_resource_0_mjs_t2p_call_2226732____c73c66cc59(state, local_t2p_l257792_8302d15bff_0, local_t2p_l257793_768e719ea5_1, local_t2p_l257794_f3d3a194a1_2, local_t2p_l257795_858293d6e9_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2226732____c73c66cc59"
    if not _by_value:
        local_t2p_l257792_8302d15bff_0 = local_t2p_l257792_8302d15bff_0._value if not local_t2p_l257792_8302d15bff_0._state else local_t2p_l257792_8302d15bff_0.get()
        local_t2p_l257793_768e719ea5_1 = local_t2p_l257793_768e719ea5_1._value if not local_t2p_l257793_768e719ea5_1._state else local_t2p_l257793_768e719ea5_1.get()
        local_t2p_l257795_858293d6e9_3 = local_t2p_l257795_858293d6e9_3._value if not local_t2p_l257795_858293d6e9_3._state else local_t2p_l257795_858293d6e9_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_2226732____c73c66cc59, unit_51fda80c043a, unit_b7a8d3ab4c4e
    if not _linked_fn_resource_0_mjs_t2p_call_2226732____c73c66cc59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_02 as unit_b7a8d3ab4c4e
        _linked_fn_resource_0_mjs_t2p_call_2226732____c73c66cc59 = True
    try:
        value_5 = local_t2p_l257795_858293d6e9_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l257792_8302d15bff_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l257793_768e719ea5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l257795_858293d6e9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b7a8d3ab4c4e.fn_resource_0_mjs_t2p_fn_2226732____c0c8daf5d6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2748185____58ab98c7b8 = False
def fn_resource_0_mjs_t2p_call_2748185____58ab98c7b8(state, local_t2p_l268450_d950f2ba31_0, local_t2p_l268451_333187f25b_1, local_t2p_l268452_1ed789ba1b_2, local_t2p_l268453_d77ac7bb8a_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2748185____58ab98c7b8"
    if not _by_value:
        local_t2p_l268450_d950f2ba31_0 = local_t2p_l268450_d950f2ba31_0._value if not local_t2p_l268450_d950f2ba31_0._state else local_t2p_l268450_d950f2ba31_0.get()
        local_t2p_l268451_333187f25b_1 = local_t2p_l268451_333187f25b_1._value if not local_t2p_l268451_333187f25b_1._state else local_t2p_l268451_333187f25b_1.get()
        local_t2p_l268453_d77ac7bb8a_3 = local_t2p_l268453_d77ac7bb8a_3._value if not local_t2p_l268453_d77ac7bb8a_3._state else local_t2p_l268453_d77ac7bb8a_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_2748185____58ab98c7b8, unit_51fda80c043a, unit_fd7205e40e1c
    if not _linked_fn_resource_0_mjs_t2p_call_2748185____58ab98c7b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f9 as unit_fd7205e40e1c
        _linked_fn_resource_0_mjs_t2p_call_2748185____58ab98c7b8 = True
    try:
        value_5 = local_t2p_l268453_d77ac7bb8a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l268450_d950f2ba31_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l268451_333187f25b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l268453_d77ac7bb8a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_fd7205e40e1c.fn_resource_0_mjs_t2p_fn_2748185____5bcbe21792(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_2768648____39cf430854 = False
def fn_resource_0_mjs_t2p_call_2768648____39cf430854(state, local_t2p_l269970_b394ca42a9_0, local_t2p_l269971_9bc8dccc40_1, local_t2p_l269972_b7da4b2bcf_2, local_t2p_l269973_df9c9d8402_3, local_t2p_l269974_15f448830a_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_2768648____39cf430854"
    if not _by_value:
        local_t2p_l269970_b394ca42a9_0 = local_t2p_l269970_b394ca42a9_0._value if not local_t2p_l269970_b394ca42a9_0._state else local_t2p_l269970_b394ca42a9_0.get()
        local_t2p_l269971_9bc8dccc40_1 = local_t2p_l269971_9bc8dccc40_1._value if not local_t2p_l269971_9bc8dccc40_1._state else local_t2p_l269971_9bc8dccc40_1.get()
        local_t2p_l269972_b7da4b2bcf_2 = local_t2p_l269972_b7da4b2bcf_2._value if not local_t2p_l269972_b7da4b2bcf_2._state else local_t2p_l269972_b7da4b2bcf_2.get()
        local_t2p_l269974_15f448830a_4 = local_t2p_l269974_15f448830a_4._value if not local_t2p_l269974_15f448830a_4._state else local_t2p_l269974_15f448830a_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_2768648____39cf430854, unit_51fda80c043a, unit_553c7477aca1
    if not _linked_fn_resource_0_mjs_t2p_call_2768648____39cf430854:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d7 as unit_553c7477aca1
        _linked_fn_resource_0_mjs_t2p_call_2768648____39cf430854 = True
    try:
        value_6 = local_t2p_l269970_b394ca42a9_0
        value_7 = local_t2p_l269974_15f448830a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l269971_9bc8dccc40_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l269972_b7da4b2bcf_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l269974_15f448830a_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_553c7477aca1.fn_resource_0_mjs_t2p_fn_2768648____078536f90a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2782266____7ecd94e423 = False
def fn_resource_0_mjs_t2p_fn_2782266____7ecd94e423(state, local_t2p_l270649_9a742d102b_0, local_t2p_l270650_46e6ed54dc_1, local_t2p_l270651_bbfc8fecef_2, local_t2p_l270652_cb670a6ef5_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2782266____7ecd94e423"
    if not _by_value:
        local_t2p_l270649_9a742d102b_0 = local_t2p_l270649_9a742d102b_0._value if not local_t2p_l270649_9a742d102b_0._state else local_t2p_l270649_9a742d102b_0.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2782266____7ecd94e423, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_2782266____7ecd94e423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_2782266____7ecd94e423 = True
    try:
        value_5 = local_t2p_l270649_9a742d102b_0
        local_t2p_l270653_513de7554e_5 = value_5
        value_7 = local_t2p_l270653_513de7554e_5
        value_8 = "async"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l270654_54eae61c45_10 = value_10
        value_12 = local_t2p_l270653_513de7554e_5
        value_13 = local_t2p_l270654_54eae61c45_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l270655_e8095c4156_14 = value_14
        value_16 = local_t2p_l270655_e8095c4156_14
        value_17 = local_t2p_l270653_513de7554e_5
        value_18 = local_t2p_l270654_54eae61c45_10
        value_19 = "./client.rust.js"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l270656_83559bb5dc_22 = _Cell(value_22)
        value_24 = local_t2p_l270656_83559bb5dc_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_2825848____3e0db1fc40 = False
def fn_resource_0_mjs_t2p_fn_2825848____3e0db1fc40(state, local_t2p_l272512_9cb5aa8515_0, local_t2p_l272513_6fa8c9c76d_1, local_t2p_l272514_cb785f69b2_2, local_t2p_l272515_24c2a337f4_3, local_t2p_l272516_6a5dd3777e_4, local_t2p_l272517_f1dff5f2b9_5, local_t2p_l272518_efb35c1ec1_6, local_t2p_l272519_970244b4de_7, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_2825848____3e0db1fc40"
    if not _by_value:
        local_t2p_l272513_6fa8c9c76d_1 = local_t2p_l272513_6fa8c9c76d_1._value if not local_t2p_l272513_6fa8c9c76d_1._state else local_t2p_l272513_6fa8c9c76d_1.get()
        local_t2p_l272514_cb785f69b2_2 = local_t2p_l272514_cb785f69b2_2._value if not local_t2p_l272514_cb785f69b2_2._state else local_t2p_l272514_cb785f69b2_2.get()
        local_t2p_l272515_24c2a337f4_3 = local_t2p_l272515_24c2a337f4_3._value if not local_t2p_l272515_24c2a337f4_3._state else local_t2p_l272515_24c2a337f4_3.get()
        local_t2p_l272519_970244b4de_7 = local_t2p_l272519_970244b4de_7._value if not local_t2p_l272519_970244b4de_7._state else local_t2p_l272519_970244b4de_7.get()
    global _linked_fn_resource_0_mjs_t2p_fn_2825848____3e0db1fc40, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_2825848____3e0db1fc40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_2825848____3e0db1fc40 = True
    try:
        value_9 = local_t2p_l272513_6fa8c9c76d_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l272514_cb785f69b2_2
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
            local_t2p_l272520_c53f3debf3_13 = value_13
            value_15 = local_t2p_l272520_c53f3debf3_13
            value_16 = "push"
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
            local_t2p_l272521_053bfd1ef9_18 = value_18
            value_20 = local_t2p_l272520_c53f3debf3_13
            value_21 = local_t2p_l272521_053bfd1ef9_18
            value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
            local_t2p_l272522_b300faba7f_22 = value_22
            value_24 = local_t2p_l272522_b300faba7f_22
            value_25 = local_t2p_l272520_c53f3debf3_13
            value_26 = local_t2p_l272521_053bfd1ef9_18
            value_27 = "ansi-"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = local_t2p_l272519_970244b4de_7
            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_28, value_29, True)
            value_31 = _Cell(value_30)
            value_32 = _Vector([value_31], 1)
            local_t2p_l272523_dcea15d1e1_32 = _Cell(value_32)
            value_34 = local_t2p_l272523_dcea15d1e1_32
            value_35 = value_34
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_35, True)
            value_37 = value_36
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_38
        else:
            pass
        local_t2p_l272524_b14ff36969_38 = True
        value_40 = local_t2p_l272524_b14ff36969_38
        if value_40:
            value_41 = local_t2p_l272519_970244b4de_7
            value_42 = "bold"
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
            value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_41, value_43, True)
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
            if value_47:
                local_t2p_l272524_b14ff36969_38 = False
                value_48 = local_t2p_l272514_cb785f69b2_2
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
                local_t2p_l272525_430fbbd4c8_49 = value_49
                value_51 = local_t2p_l272525_430fbbd4c8_49
                value_52 = "push"
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
                local_t2p_l272526_a30ec8c911_54 = value_54
                value_56 = local_t2p_l272525_430fbbd4c8_49
                value_57 = local_t2p_l272526_a30ec8c911_54
                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
                local_t2p_l272527_e615bc8675_58 = value_58
                value_60 = local_t2p_l272527_e615bc8675_58
                value_61 = local_t2p_l272525_430fbbd4c8_49
                value_62 = local_t2p_l272526_a30ec8c911_54
                value_63 = "font-weight:bold"
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                value_65 = _Cell(value_64)
                value_66 = _Vector([value_65], 1)
                local_t2p_l272528_8c7a5e0d5a_66 = _Cell(value_66)
                value_68 = local_t2p_l272528_8c7a5e0d5a_66
                value_69 = value_68
                value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_69, True)
                value_71 = value_70
            else:
                pass
        else:
            pass
        value_72 = local_t2p_l272524_b14ff36969_38
        if value_72:
            value_73 = local_t2p_l272519_970244b4de_7
            value_74 = "dim"
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
            value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_73, value_75, True)
            value_77 = value_76
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_78, True)
            if value_79:
                local_t2p_l272524_b14ff36969_38 = False
                value_80 = local_t2p_l272514_cb785f69b2_2
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
                local_t2p_l272529_12cae69cfc_81 = value_81
                value_83 = local_t2p_l272529_12cae69cfc_81
                value_84 = "push"
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
                local_t2p_l272530_da69e98dd7_86 = value_86
                value_88 = local_t2p_l272529_12cae69cfc_81
                value_89 = local_t2p_l272530_da69e98dd7_86
                value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
                local_t2p_l272531_f009365112_90 = value_90
                value_92 = local_t2p_l272531_f009365112_90
                value_93 = local_t2p_l272529_12cae69cfc_81
                value_94 = local_t2p_l272530_da69e98dd7_86
                value_95 = "opacity:0.5"
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                value_97 = _Cell(value_96)
                value_98 = _Vector([value_97], 1)
                local_t2p_l272532_8301bb3ca1_98 = _Cell(value_98)
                value_100 = local_t2p_l272532_8301bb3ca1_98
                value_101 = value_100
                value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_101, True)
                value_103 = value_102
            else:
                pass
        else:
            pass
        value_104 = local_t2p_l272524_b14ff36969_38
        if value_104:
            value_105 = local_t2p_l272519_970244b4de_7
            value_106 = "italic"
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
            value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_105, value_107, True)
            value_109 = value_108
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
            if value_111:
                local_t2p_l272524_b14ff36969_38 = False
                value_112 = local_t2p_l272514_cb785f69b2_2
                value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
                local_t2p_l272533_5dda2c4f42_113 = value_113
                value_115 = local_t2p_l272533_5dda2c4f42_113
                value_116 = "push"
                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_115, value_117, True)
                local_t2p_l272534_fae8d38f52_118 = value_118
                value_120 = local_t2p_l272533_5dda2c4f42_113
                value_121 = local_t2p_l272534_fae8d38f52_118
                value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_120, value_121, True)
                local_t2p_l272535_dee8dd8943_122 = value_122
                value_124 = local_t2p_l272535_dee8dd8943_122
                value_125 = local_t2p_l272533_5dda2c4f42_113
                value_126 = local_t2p_l272534_fae8d38f52_118
                value_127 = "font-style:italic"
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                value_129 = _Cell(value_128)
                value_130 = _Vector([value_129], 1)
                local_t2p_l272536_597f56eb9e_130 = _Cell(value_130)
                value_132 = local_t2p_l272536_597f56eb9e_130
                value_133 = value_132
                value_134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_124, value_125, value_126, value_133, True)
                value_135 = value_134
            else:
                pass
        else:
            pass
        value_136 = local_t2p_l272524_b14ff36969_38
        if value_136:
            value_137 = local_t2p_l272519_970244b4de_7
            value_138 = "hidden"
            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
            value_140 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_137, value_139, True)
            value_141 = value_140
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
            value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_142, True)
            if value_143:
                local_t2p_l272524_b14ff36969_38 = False
                value_144 = local_t2p_l272514_cb785f69b2_2
                value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144, True)
                local_t2p_l272537_fcf44865eb_145 = value_145
                value_147 = local_t2p_l272537_fcf44865eb_145
                value_148 = "push"
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_147, value_149, True)
                local_t2p_l272538_6ee4f37f24_150 = value_150
                value_152 = local_t2p_l272537_fcf44865eb_145
                value_153 = local_t2p_l272538_6ee4f37f24_150
                value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_152, value_153, True)
                local_t2p_l272539_d566e42cdc_154 = value_154
                value_156 = local_t2p_l272539_d566e42cdc_154
                value_157 = local_t2p_l272537_fcf44865eb_145
                value_158 = local_t2p_l272538_6ee4f37f24_150
                value_159 = "visibility:hidden"
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                value_161 = _Cell(value_160)
                value_162 = _Vector([value_161], 1)
                local_t2p_l272540_a994662c79_162 = _Cell(value_162)
                value_164 = local_t2p_l272540_a994662c79_162
                value_165 = value_164
                value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_156, value_157, value_158, value_165, True)
                value_167 = value_166
            else:
                pass
        else:
            pass
        value_168 = local_t2p_l272524_b14ff36969_38
        if value_168:
            value_169 = local_t2p_l272519_970244b4de_7
            value_170 = "strikethrough"
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
            value_172 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_169, value_171, True)
            value_173 = value_172
            value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_173,))
            value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_174, True)
            if value_175:
                local_t2p_l272524_b14ff36969_38 = False
                value_176 = local_t2p_l272515_24c2a337f4_3
                value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
                local_t2p_l272541_4471052a7b_177 = value_177
                value_179 = local_t2p_l272541_4471052a7b_177
                value_180 = "push"
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_179, value_181, True)
                local_t2p_l272542_27d4f6b715_182 = value_182
                value_184 = local_t2p_l272541_4471052a7b_177
                value_185 = local_t2p_l272542_27d4f6b715_182
                value_186 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_184, value_185, True)
                local_t2p_l272543_e9f2bd4ec6_186 = value_186
                value_188 = local_t2p_l272543_e9f2bd4ec6_186
                value_189 = local_t2p_l272541_4471052a7b_177
                value_190 = local_t2p_l272542_27d4f6b715_182
                value_191 = "line-through"
                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                value_193 = _Cell(value_192)
                value_194 = _Vector([value_193], 1)
                local_t2p_l272544_52a7604645_194 = _Cell(value_194)
                value_196 = local_t2p_l272544_52a7604645_194
                value_197 = value_196
                value_198 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_188, value_189, value_190, value_197, True)
                value_199 = value_198
            else:
                pass
        else:
            pass
        value_200 = local_t2p_l272524_b14ff36969_38
        if value_200:
            value_201 = local_t2p_l272515_24c2a337f4_3
            value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201, True)
            local_t2p_l272545_7305a79853_202 = value_202
            value_204 = local_t2p_l272545_7305a79853_202
            value_205 = "push"
            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
            value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_204, value_206, True)
            local_t2p_l272546_c148b1011d_207 = value_207
            value_209 = local_t2p_l272545_7305a79853_202
            value_210 = local_t2p_l272546_c148b1011d_207
            value_211 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_209, value_210, True)
            local_t2p_l272547_bf1e4e4d2b_211 = value_211
            value_213 = local_t2p_l272547_bf1e4e4d2b_211
            value_214 = local_t2p_l272545_7305a79853_202
            value_215 = local_t2p_l272546_c148b1011d_207
            value_216 = local_t2p_l272519_970244b4de_7
            value_217 = _Cell(value_216)
            value_218 = _Vector([value_217], 1)
            local_t2p_l272548_41cfed2446_218 = _Cell(value_218)
            value_220 = local_t2p_l272548_41cfed2446_218
            value_221 = value_220
            value_222 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_213, value_214, value_215, value_221, True)
            value_223 = value_222
        else:
            pass
        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_224
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_class_expression_2858_92850b5c19 = False
def fn_resource_0_mjs_t2p_class_expression_2858_92850b5c19(state, local_t2p_l273885_72894d6d6a_0, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_2858_92850b5c19"
    if not _by_value:
        local_t2p_l273885_72894d6d6a_0 = local_t2p_l273885_72894d6d6a_0._value if not local_t2p_l273885_72894d6d6a_0._state else local_t2p_l273885_72894d6d6a_0.get()
    global _linked_fn_resource_0_mjs_t2p_class_expression_2858_92850b5c19, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b15ab23fd311, unit_fa6768f26563, unit_fcfe90d880ea
    if not _linked_fn_resource_0_mjs_t2p_class_expression_2858_92850b5c19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d5 as unit_b15ab23fd311
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_32 as unit_fcfe90d880ea
        _linked_fn_resource_0_mjs_t2p_class_expression_2858_92850b5c19 = True
    try:
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "CssDiff", False, True)
        local_t2p_l273886_9eac7b4df6_2 = value_2
        value_4 = local_t2p_l273885_72894d6d6a_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_4, True)
        local_t2p_l273887_8a75041660_5 = value_5
        value_7 = local_t2p_l273886_9eac7b4df6_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l273885_72894d6d6a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l273887_8a75041660_5
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5):
                return unit_fcfe90d880ea.fn_resource_0_mjs_t2p_construct_2858649____18a4b0a7ab(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                return value_13(value_15, value_17, value_20)
            return _Function(unit_fcfe90d880ea.fn_resource_0_mjs_t2p_construct_2858649____18a4b0a7ab, invoke, clone, state._function_code(unit_fcfe90d880ea.fn_resource_0_mjs_t2p_construct_2858649____18a4b0a7ab), (state, capture0, capture1, capture2,))
        value_21 = value_13(value_8, value_10, value_12)
        value_22 = local_t2p_l273887_8a75041660_5
        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "CssDiff", value_21, value_22, True)
        local_t2p_l273888_45eed45cc8_23 = value_23
        value_25 = local_t2p_l273888_45eed45cc8_23
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "prototype", True)
        local_t2p_l273889_b70970abf0_26 = value_26
        value_28 = local_t2p_l273889_b70970abf0_26
        value_29 = local_t2p_l273886_9eac7b4df6_2
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l273885_72894d6d6a_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l273887_8a75041660_5
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_b15ab23fd311.fn_resource_0_mjs_t2p_call_2858668____0f79d6e4b8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                value_38 = capture1._value if not capture1._state else capture1.get()
                value_39 = _Cell(value_38)
                value_40 = capture2._value if not capture2._state else capture2.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                return value_35(value_37, value_39, value_42)
            return _Function(unit_b15ab23fd311.fn_resource_0_mjs_t2p_call_2858668____0f79d6e4b8, invoke, clone, state._function_code(unit_b15ab23fd311.fn_resource_0_mjs_t2p_call_2858668____0f79d6e4b8), (state, capture0, capture1, capture2,))
        value_43 = value_35(value_30, value_32, value_34)
        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "tokenize", 1.0, value_43, True)
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_28, "tokenize", value_44, True)
        value_46 = local_t2p_l273886_9eac7b4df6_2
        value_47 = local_t2p_l273888_45eed45cc8_23
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_47, True)
        value_49 = local_t2p_l273888_45eed45cc8_23
        value_50 = value_49
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3348986____3e70c245cd = False
def fn_resource_0_mjs_t2p_call_3348986____3e70c245cd(state, local_t2p_l286662_59b9079786_0, local_t2p_l286663_9ca4059bb0_1, local_t2p_l286664_c38d8e0fb1_2, local_t2p_l286665_bdf3af3b71_3, local_t2p_l286666_9e9e807abc_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3348986____3e70c245cd"
    if not _by_value:
        local_t2p_l286662_59b9079786_0 = local_t2p_l286662_59b9079786_0._value if not local_t2p_l286662_59b9079786_0._state else local_t2p_l286662_59b9079786_0.get()
        local_t2p_l286663_9ca4059bb0_1 = local_t2p_l286663_9ca4059bb0_1._value if not local_t2p_l286663_9ca4059bb0_1._state else local_t2p_l286663_9ca4059bb0_1.get()
        local_t2p_l286664_c38d8e0fb1_2 = local_t2p_l286664_c38d8e0fb1_2._value if not local_t2p_l286664_c38d8e0fb1_2._state else local_t2p_l286664_c38d8e0fb1_2.get()
        local_t2p_l286666_9e9e807abc_4 = local_t2p_l286666_9e9e807abc_4._value if not local_t2p_l286666_9e9e807abc_4._state else local_t2p_l286666_9e9e807abc_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_3348986____3e70c245cd, unit_0c9ee8ede82d, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_3348986____3e70c245cd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_be as unit_0c9ee8ede82d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_3348986____3e70c245cd = True
    try:
        value_6 = local_t2p_l286662_59b9079786_0
        value_7 = local_t2p_l286666_9e9e807abc_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l286663_9ca4059bb0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l286664_c38d8e0fb1_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l286666_9e9e807abc_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l286666_9e9e807abc_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = _Cell(value_16)
        value_18 = unit_0c9ee8ede82d.fn_resource_0_mjs_t2p_fn_3348986____ce01a0f26d(state, value_6, value_8, value_10, value_12, value_14, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3360288____864db42ebd = False
def fn_resource_0_mjs_t2p_call_3360288____864db42ebd(state, local_t2p_l287467_432b9197f3_0, local_t2p_l287468_aae510e3ca_1, local_t2p_l287469_a773cb2c81_2, local_t2p_l287470_80097b1749_3, local_t2p_l287471_e27e0c3c64_4, local_t2p_l287472_8776fcc0d4_5, local_t2p_l287473_0bd9b30607_6, local_t2p_l287474_8d38a96559_7, local_t2p_l287475_dc7e566052_8, local_t2p_l287476_31b7ca8225_9, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3360288____864db42ebd"
    if not _by_value:
        local_t2p_l287467_432b9197f3_0 = local_t2p_l287467_432b9197f3_0._value if not local_t2p_l287467_432b9197f3_0._state else local_t2p_l287467_432b9197f3_0.get()
        local_t2p_l287468_aae510e3ca_1 = local_t2p_l287468_aae510e3ca_1._value if not local_t2p_l287468_aae510e3ca_1._state else local_t2p_l287468_aae510e3ca_1.get()
        local_t2p_l287469_a773cb2c81_2 = local_t2p_l287469_a773cb2c81_2._value if not local_t2p_l287469_a773cb2c81_2._state else local_t2p_l287469_a773cb2c81_2.get()
        local_t2p_l287470_80097b1749_3 = local_t2p_l287470_80097b1749_3._value if not local_t2p_l287470_80097b1749_3._state else local_t2p_l287470_80097b1749_3.get()
        local_t2p_l287471_e27e0c3c64_4 = local_t2p_l287471_e27e0c3c64_4._value if not local_t2p_l287471_e27e0c3c64_4._state else local_t2p_l287471_e27e0c3c64_4.get()
        local_t2p_l287472_8776fcc0d4_5 = local_t2p_l287472_8776fcc0d4_5._value if not local_t2p_l287472_8776fcc0d4_5._state else local_t2p_l287472_8776fcc0d4_5.get()
        local_t2p_l287473_0bd9b30607_6 = local_t2p_l287473_0bd9b30607_6._value if not local_t2p_l287473_0bd9b30607_6._state else local_t2p_l287473_0bd9b30607_6.get()
        local_t2p_l287474_8d38a96559_7 = local_t2p_l287474_8d38a96559_7._value if not local_t2p_l287474_8d38a96559_7._state else local_t2p_l287474_8d38a96559_7.get()
        local_t2p_l287475_dc7e566052_8 = local_t2p_l287475_dc7e566052_8._value if not local_t2p_l287475_dc7e566052_8._state else local_t2p_l287475_dc7e566052_8.get()
        local_t2p_l287476_31b7ca8225_9 = local_t2p_l287476_31b7ca8225_9._value if not local_t2p_l287476_31b7ca8225_9._state else local_t2p_l287476_31b7ca8225_9.get()
    global _linked_fn_resource_0_mjs_t2p_call_3360288____864db42ebd, unit_08c939eb7811, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_3360288____864db42ebd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b7 as unit_08c939eb7811
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_3360288____864db42ebd = True
    try:
        value_11 = local_t2p_l287467_432b9197f3_0
        value_12 = local_t2p_l287468_aae510e3ca_1
        value_13 = local_t2p_l287469_a773cb2c81_2
        value_14 = local_t2p_l287470_80097b1749_3
        value_15 = local_t2p_l287471_e27e0c3c64_4
        value_16 = local_t2p_l287472_8776fcc0d4_5
        value_17 = local_t2p_l287476_31b7ca8225_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l287473_0bd9b30607_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l287474_8d38a96559_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l287475_dc7e566052_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l287476_31b7ca8225_9
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 0.0, True)
        value_27 = local_t2p_l287476_31b7ca8225_9
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, 1.0, True)
        value_29 = unit_08c939eb7811.fn_resource_0_mjs_t2p_fn_3360288____3bc35e395d(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, value_26, value_28, True)
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_3583978____ce29ab816c = False
def fn_resource_0_mjs_t2p_fn_3583978____ce29ab816c(state, local_t2p_l301545_ba10f0fec3_0, local_t2p_l301546_43bb112db1_1, local_t2p_l301547_fd457c55d9_2, local_t2p_l301548_f875b3ff5f_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_3583978____ce29ab816c"
    global _linked_fn_resource_0_mjs_t2p_fn_3583978____ce29ab816c, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_3583978____ce29ab816c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_3583978____ce29ab816c = True
    _leaf_result = None
    value_5 = ".TJPKKq_plainRun{font-size:inherit;line-height:inherit}.TJPKKq_refChip{max-width:100%;color:var(--dsw-alias-state-business-primary);white-space:inherit;overflow-wrap:anywhere;text-align:inherit;margin:0 2px;font-weight:500;display:inline}.TJPKKq_slashChip{font-family:var(--dsw-font-markdown-code-font-family)}.TJPKKq_refIcon{vertical-align:-.125em;width:1em;height:1em;margin-right:4px}span.TJPKKq_refIcon{display:inline-flex}span.TJPKKq_refIcon>svg{width:100%;height:100%}"
    value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
    _leaf_result = value_6
    return _leaf_result

_linked_fn_resource_0_mjs_t2p_call_3655114____799c656c99 = False
def fn_resource_0_mjs_t2p_call_3655114____799c656c99(state, local_t2p_l302054_63a8c900c1_0, local_t2p_l302055_707aefd829_1, local_t2p_l302056_e0755b1f3d_2, local_t2p_l302057_a274f1e661_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3655114____799c656c99"
    if not _by_value:
        local_t2p_l302054_63a8c900c1_0 = local_t2p_l302054_63a8c900c1_0._value if not local_t2p_l302054_63a8c900c1_0._state else local_t2p_l302054_63a8c900c1_0.get()
        local_t2p_l302055_707aefd829_1 = local_t2p_l302055_707aefd829_1._value if not local_t2p_l302055_707aefd829_1._state else local_t2p_l302055_707aefd829_1.get()
        local_t2p_l302057_a274f1e661_3 = local_t2p_l302057_a274f1e661_3._value if not local_t2p_l302057_a274f1e661_3._state else local_t2p_l302057_a274f1e661_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_3655114____799c656c99, unit_1b504167491c, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_3655114____799c656c99:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_70 as unit_1b504167491c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_3655114____799c656c99 = True
    try:
        value_5 = local_t2p_l302057_a274f1e661_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l302054_63a8c900c1_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l302055_707aefd829_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l302057_a274f1e661_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l302057_a274f1e661_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_1b504167491c.fn_resource_0_mjs_t2p_fn_3655114____e41a79317b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3665043____b4028a7d30 = False
def fn_resource_0_mjs_t2p_call_3665043____b4028a7d30(state, local_t2p_l303034_bacfdb7407_0, local_t2p_l303035_129e37fdda_1, local_t2p_l303036_c62b5d8894_2, local_t2p_l303037_73e3ac81a3_3, local_t2p_l303038_668f19b22a_4, local_t2p_l303039_1419ce3094_5, local_t2p_l303040_b43f2065dd_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3665043____b4028a7d30"
    if not _by_value:
        local_t2p_l303034_bacfdb7407_0 = local_t2p_l303034_bacfdb7407_0._value if not local_t2p_l303034_bacfdb7407_0._state else local_t2p_l303034_bacfdb7407_0.get()
        local_t2p_l303035_129e37fdda_1 = local_t2p_l303035_129e37fdda_1._value if not local_t2p_l303035_129e37fdda_1._state else local_t2p_l303035_129e37fdda_1.get()
        local_t2p_l303036_c62b5d8894_2 = local_t2p_l303036_c62b5d8894_2._value if not local_t2p_l303036_c62b5d8894_2._state else local_t2p_l303036_c62b5d8894_2.get()
        local_t2p_l303037_73e3ac81a3_3 = local_t2p_l303037_73e3ac81a3_3._value if not local_t2p_l303037_73e3ac81a3_3._state else local_t2p_l303037_73e3ac81a3_3.get()
        local_t2p_l303038_668f19b22a_4 = local_t2p_l303038_668f19b22a_4._value if not local_t2p_l303038_668f19b22a_4._state else local_t2p_l303038_668f19b22a_4.get()
        local_t2p_l303039_1419ce3094_5 = local_t2p_l303039_1419ce3094_5._value if not local_t2p_l303039_1419ce3094_5._state else local_t2p_l303039_1419ce3094_5.get()
        local_t2p_l303040_b43f2065dd_6 = local_t2p_l303040_b43f2065dd_6._value if not local_t2p_l303040_b43f2065dd_6._state else local_t2p_l303040_b43f2065dd_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_3665043____b4028a7d30, unit_51fda80c043a, unit_84aa5337f8ce
    if not _linked_fn_resource_0_mjs_t2p_call_3665043____b4028a7d30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6a as unit_84aa5337f8ce
        _linked_fn_resource_0_mjs_t2p_call_3665043____b4028a7d30 = True
    try:
        value_8 = local_t2p_l303034_bacfdb7407_0
        value_9 = local_t2p_l303035_129e37fdda_1
        value_10 = local_t2p_l303036_c62b5d8894_2
        value_11 = local_t2p_l303040_b43f2065dd_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l303037_73e3ac81a3_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l303038_668f19b22a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l303039_1419ce3094_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l303040_b43f2065dd_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l303040_b43f2065dd_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = unit_84aa5337f8ce.fn_resource_0_mjs_t2p_fn_3665043____79d2768ad7(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_3690345____1e1f0383bd = False
def fn_resource_0_mjs_t2p_fn_3690345____1e1f0383bd(state, local_t2p_l305522_183a75df8b_0, local_t2p_l305523_2735f3dd6c_1, local_t2p_l305524_7bd1f34b1d_2, local_t2p_l305525_ef69324fbd_3, local_t2p_l305526_bb06391f7c_4, local_t2p_l305527_211983cac4_5, local_t2p_l305528_9e920f1774_6, local_t2p_l305529_cc52475b2b_7, local_t2p_l305530_b12192f9e4_8, local_t2p_l305531_62fc4715ab_9, local_t2p_l305532_38fdab921b_10, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_3690345____1e1f0383bd"
    if not _by_value:
        local_t2p_l305522_183a75df8b_0 = local_t2p_l305522_183a75df8b_0._value if not local_t2p_l305522_183a75df8b_0._state else local_t2p_l305522_183a75df8b_0.get()
        local_t2p_l305523_2735f3dd6c_1 = local_t2p_l305523_2735f3dd6c_1._value if not local_t2p_l305523_2735f3dd6c_1._state else local_t2p_l305523_2735f3dd6c_1.get()
        local_t2p_l305524_7bd1f34b1d_2 = local_t2p_l305524_7bd1f34b1d_2._value if not local_t2p_l305524_7bd1f34b1d_2._state else local_t2p_l305524_7bd1f34b1d_2.get()
        local_t2p_l305525_ef69324fbd_3 = local_t2p_l305525_ef69324fbd_3._value if not local_t2p_l305525_ef69324fbd_3._state else local_t2p_l305525_ef69324fbd_3.get()
        local_t2p_l305526_bb06391f7c_4 = local_t2p_l305526_bb06391f7c_4._value if not local_t2p_l305526_bb06391f7c_4._state else local_t2p_l305526_bb06391f7c_4.get()
        local_t2p_l305527_211983cac4_5 = local_t2p_l305527_211983cac4_5._value if not local_t2p_l305527_211983cac4_5._state else local_t2p_l305527_211983cac4_5.get()
        local_t2p_l305532_38fdab921b_10 = local_t2p_l305532_38fdab921b_10._value if not local_t2p_l305532_38fdab921b_10._state else local_t2p_l305532_38fdab921b_10.get()
    global _linked_fn_resource_0_mjs_t2p_fn_3690345____1e1f0383bd, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a5e81a2017ca, unit_a99d36a5bed2, unit_ac2a4879f67a, unit_b99f70540f1b, unit_c5fed1039dd5, unit_c8ae3ae5ee34, unit_d79bc5f7d0bd, unit_de618a50001c, unit_efd327bed87f, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_3690345____1e1f0383bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_95 as unit_a5e81a2017ca
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c1 as unit_a99d36a5bed2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_ac as unit_b99f70540f1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b6 as unit_c8ae3ae5ee34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_75 as unit_efd327bed87f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_3690345____1e1f0383bd = True
    try:
        value_12 = local_t2p_l305532_38fdab921b_10
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_12, True)
        local_t2p_l305533_cc75848ccc_13 = value_13
        value_15 = local_t2p_l305533_cc75848ccc_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "labels", True)
        local_t2p_l305534_f64182b4ab_16 = value_16
        value_18 = local_t2p_l305533_cc75848ccc_13
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "anchor", True)
        local_t2p_l305535_1ceb050858_19 = value_19
        value_21 = local_t2p_l305533_cc75848ccc_13
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "onClose", True)
        local_t2p_l305536_cd5488e5fb_22 = value_22
        value_24 = local_t2p_l305533_cc75848ccc_13
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "onDismiss", True)
        local_t2p_l305537_9e9126d467_25 = value_25
        value_27 = local_t2p_l305533_cc75848ccc_13
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "extras", True)
        local_t2p_l305538_0b5bbe754e_28 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l305539_7941a6597c_30 = value_30
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "position", False, True)
        local_t2p_l305540_998785431d_32 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "setPosition", False, True)
        local_t2p_l305541_fd1d9b6506_34 = value_34
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hasItems", False, True)
        local_t2p_l305542_6e2b812e7d_36 = value_36
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "stopPointerDown", False, True)
        local_t2p_l305543_2ce0306fb3_38 = value_38
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "stopClick", False, True)
        local_t2p_l305544_83fd59ff96_40 = value_40
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "stopAuxClick", False, True)
        local_t2p_l305545_cc6d8c33bb_42 = value_42
        value_44 = local_t2p_l305539_7941a6597c_30
        value_45 = 0.0
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
        value_47 = local_t2p_l305523_2735f3dd6c_1
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "useRef", True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l305546_3d35b32872_54 = _Cell(value_54)
        value_56 = local_t2p_l305546_3d35b32872_54
        value_57 = value_56
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_57, "", False, True)
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_58, True)
        value_60 = 0.0
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
        value_62 = local_t2p_l305523_2735f3dd6c_1
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "useState", True)
        value_65 = value_64
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = 0.0
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_67,))
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_70 = value_69
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_71], 1)
        local_t2p_l305547_30a8ea7da8_72 = _Cell(value_72)
        value_74 = local_t2p_l305547_30a8ea7da8_72
        value_75 = value_74
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_65, value_66, value_75, "", False, True)
        value_77 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_76, True)
        local_t2p_l305548_efc5e2589a_77 = value_77
        value_79 = local_t2p_l305540_998785431d_32
        local_t2p_l305549_e34562e4db_79 = _Cell(None, False)
        value_81 = None
        try:
            try:
                value_83 = local_t2p_l305548_efc5e2589a_77
                value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_83, 0.0, True)
                local_t2p_l305549_e34562e4db_79._value = value_84
                local_t2p_l305549_e34562e4db_79._state = 0
            except _Thrown as value_82:
                if value_82.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l305550_19a19bac91_84 = _Cell(value_82.value)
                    value_86 = None
                    try:
                        try:
                            def value_88():
                                nonlocal local_t2p_l305522_183a75df8b_0, local_t2p_l305523_2735f3dd6c_1, local_t2p_l305524_7bd1f34b1d_2, local_t2p_l305525_ef69324fbd_3, local_t2p_l305526_bb06391f7c_4, local_t2p_l305527_211983cac4_5, local_t2p_l305532_38fdab921b_10
                                value_89 = None
                                try:
                                    try:
                                        value_91 = local_t2p_l305548_efc5e2589a_77
                                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_91, True)
                                    except _Thrown as value_90:
                                        if value_90.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l305551_71b2cfa8e5_92 = _Cell(value_90.value)
                                        else:
                                            raise
                                except BaseException as value_90:
                                    value_89 = value_90
                                if not isinstance(value_89, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_89):
                                            pass
                                    except BaseException as value_90:
                                        value_89 = value_90
                                if value_89 is not None:
                                    raise value_89
                            value_88()
                        except _Thrown as value_87:
                            if value_87.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l305552_41c518e4bd_93 = _Cell(value_87.value)
                            else:
                                raise
                    except BaseException as value_87:
                        value_86 = value_87
                    if not isinstance(value_86, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_86):
                                pass
                        except BaseException as value_87:
                            value_86 = value_87
                    if value_86 is not None:
                        raise value_86
                    value_95 = local_t2p_l305550_19a19bac91_84._value if not local_t2p_l305550_19a19bac91_84._state else local_t2p_l305550_19a19bac91_84.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_95, True)
                else:
                    raise
        except BaseException as value_82:
            value_81 = value_82
        if not isinstance(value_81, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_81):
                    pass
            except BaseException as value_82:
                value_81 = value_82
        if value_81 is not None:
            raise value_81
        value_96 = local_t2p_l305549_e34562e4db_79._value if not local_t2p_l305549_e34562e4db_79._state else local_t2p_l305549_e34562e4db_79.get()
        value_97 = value_96
        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_97, True)
        value_99 = local_t2p_l305541_fd1d9b6506_34
        local_t2p_l305553_aa5aae426f_99 = _Cell(None, False)
        value_101 = None
        try:
            try:
                value_103 = local_t2p_l305548_efc5e2589a_77
                value_104 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_103, 1.0, True)
                local_t2p_l305553_aa5aae426f_99._value = value_104
                local_t2p_l305553_aa5aae426f_99._state = 0
            except _Thrown as value_102:
                if value_102.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l305554_38a494fc2d_104 = _Cell(value_102.value)
                    value_106 = None
                    try:
                        try:
                            def value_108():
                                nonlocal local_t2p_l305522_183a75df8b_0, local_t2p_l305523_2735f3dd6c_1, local_t2p_l305524_7bd1f34b1d_2, local_t2p_l305525_ef69324fbd_3, local_t2p_l305526_bb06391f7c_4, local_t2p_l305527_211983cac4_5, local_t2p_l305532_38fdab921b_10
                                value_109 = None
                                try:
                                    try:
                                        value_111 = local_t2p_l305548_efc5e2589a_77
                                        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_111, True)
                                    except _Thrown as value_110:
                                        if value_110.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l305555_4e89556fe0_112 = _Cell(value_110.value)
                                        else:
                                            raise
                                except BaseException as value_110:
                                    value_109 = value_110
                                if not isinstance(value_109, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_109):
                                            pass
                                    except BaseException as value_110:
                                        value_109 = value_110
                                if value_109 is not None:
                                    raise value_109
                            value_108()
                        except _Thrown as value_107:
                            if value_107.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l305556_b260f1b258_113 = _Cell(value_107.value)
                            else:
                                raise
                    except BaseException as value_107:
                        value_106 = value_107
                    if not isinstance(value_106, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_106):
                                pass
                        except BaseException as value_107:
                            value_106 = value_107
                    if value_106 is not None:
                        raise value_106
                    value_115 = local_t2p_l305554_38a494fc2d_104._value if not local_t2p_l305554_38a494fc2d_104._state else local_t2p_l305554_38a494fc2d_104.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_115, True)
                else:
                    raise
        except BaseException as value_102:
            value_101 = value_102
        if not isinstance(value_101, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_101):
                    pass
            except BaseException as value_102:
                value_101 = value_102
        if value_101 is not None:
            raise value_101
        value_116 = local_t2p_l305553_aa5aae426f_99._value if not local_t2p_l305553_aa5aae426f_99._state else local_t2p_l305553_aa5aae426f_99.get()
        value_117 = value_116
        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_117, True)
        value_119 = local_t2p_l305548_efc5e2589a_77
        value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_119, 2.0, True)
        value_121 = local_t2p_l305542_6e2b812e7d_36
        value_122 = local_t2p_l305536_cd5488e5fb_22
        value_123 = 0.0
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_123,))
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_126 = value_125
        value_127 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_122, value_126, True)
        value_128 = not (value_127)
        value_129 = value_128
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
        local_t2p_l305557_36a630bfed_130 = value_130
        value_132 = local_t2p_l305557_36a630bfed_130
        value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_132, True)
        if value_133:
            value_135 = local_t2p_l305557_36a630bfed_130
            value_134 = value_135
        else:
            value_136 = local_t2p_l305523_2735f3dd6c_1
            value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
            value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "Children", True)
            local_t2p_l305558_45943cdc8a_138 = value_138
            value_140 = local_t2p_l305558_45943cdc8a_138
            value_141 = "toArray"
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
            value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_140, value_142, True)
            local_t2p_l305559_29ed6c9850_143 = value_143
            value_145 = local_t2p_l305558_45943cdc8a_138
            value_146 = local_t2p_l305559_29ed6c9850_143
            value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_145, value_146, True)
            local_t2p_l305560_c17f867964_147 = value_147
            value_149 = local_t2p_l305560_c17f867964_147
            value_150 = local_t2p_l305558_45943cdc8a_138
            value_151 = local_t2p_l305559_29ed6c9850_143
            value_152 = local_t2p_l305538_0b5bbe754e_28
            value_153 = _Cell(value_152)
            value_154 = _Vector([value_153], 1)
            local_t2p_l305561_1eb9126206_154 = _Cell(value_154)
            value_156 = local_t2p_l305561_1eb9126206_154
            value_157 = value_156
            value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_149, value_150, value_151, value_157, True)
            value_159 = value_158
            local_t2p_l305562_1330bfee2c_159 = value_159
            value_161 = local_t2p_l305562_1330bfee2c_159
            value_162 = "some"
            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
            value_164 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_161, value_163, True)
            local_t2p_l305563_85ccf5a1e9_164 = value_164
            value_166 = local_t2p_l305562_1330bfee2c_159
            value_167 = local_t2p_l305563_85ccf5a1e9_164
            value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_166, value_167, True)
            local_t2p_l305564_08bcabac81_168 = value_168
            value_170 = local_t2p_l305564_08bcabac81_168
            value_171 = local_t2p_l305562_1330bfee2c_159
            value_172 = local_t2p_l305563_85ccf5a1e9_164
            def value_173():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c8ae3ae5ee34.fn_resource_0_mjs_t2p_call_3690562____952507fbc8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_173()
                return _Function(unit_c8ae3ae5ee34.fn_resource_0_mjs_t2p_call_3690562____952507fbc8, invoke, clone, state._function_code(unit_c8ae3ae5ee34.fn_resource_0_mjs_t2p_call_3690562____952507fbc8), (state, ))
            value_174 = value_173()
            value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "item=>item!==``", False, True, value_174, True)
            value_176 = _Cell(value_175)
            value_177 = _Vector([value_176], 1)
            local_t2p_l305565_cbeeebffb9_177 = _Cell(value_177)
            value_179 = local_t2p_l305565_cbeeebffb9_177
            value_180 = value_179
            value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_170, value_171, value_172, value_180, True)
            value_182 = value_181
            value_134 = value_182
        value_183 = value_134
        value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_183, True)
        value_185 = local_t2p_l305543_2ce0306fb3_38
        value_186 = 0.0
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_186,))
        value_188 = local_t2p_l305523_2735f3dd6c_1
        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
        value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_189, "useCallback", True)
        value_191 = value_190
        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_193():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b99f70540f1b.fn_resource_0_mjs_t2p_call_3690623____d99c26a810(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_193()
            return _Function(unit_b99f70540f1b.fn_resource_0_mjs_t2p_call_3690623____d99c26a810, invoke, clone, state._function_code(unit_b99f70540f1b.fn_resource_0_mjs_t2p_call_3690623____d99c26a810), (state, ))
        value_194 = value_193()
        value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "event=>{event.stopPropagation()}", False, True, value_194, True)
        value_196 = _Cell(value_195)
        value_197 = _Vector([], 0)
        local_t2p_l305566_5b0a57d30a_197 = _Cell(value_197)
        value_199 = local_t2p_l305566_5b0a57d30a_197
        value_200 = value_199
        value_201 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_200, True)
        value_202 = _Cell(value_201)
        value_203 = _Vector([value_196, value_202], 2)
        local_t2p_l305567_7e68ec5476_203 = _Cell(value_203)
        value_205 = local_t2p_l305567_7e68ec5476_203
        value_206 = value_205
        value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_191, value_192, value_206, "", False, True)
        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_207, True)
        value_209 = local_t2p_l305544_83fd59ff96_40
        value_210 = 0.0
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_210,))
        value_212 = local_t2p_l305523_2735f3dd6c_1
        value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
        value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_213, "useCallback", True)
        value_215 = value_214
        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_217():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a5e81a2017ca.fn_resource_0_mjs_t2p_call_3690698____53ceb856b2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_217()
            return _Function(unit_a5e81a2017ca.fn_resource_0_mjs_t2p_call_3690698____53ceb856b2, invoke, clone, state._function_code(unit_a5e81a2017ca.fn_resource_0_mjs_t2p_call_3690698____53ceb856b2), (state, ))
        value_218 = value_217()
        value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "event=>{event.stopPropagation()}", False, True, value_218, True)
        value_220 = _Cell(value_219)
        value_221 = _Vector([], 0)
        local_t2p_l305568_ba32f1e99d_221 = _Cell(value_221)
        value_223 = local_t2p_l305568_ba32f1e99d_221
        value_224 = value_223
        value_225 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_224, True)
        value_226 = _Cell(value_225)
        value_227 = _Vector([value_220, value_226], 2)
        local_t2p_l305569_72feb06cd8_227 = _Cell(value_227)
        value_229 = local_t2p_l305569_72feb06cd8_227
        value_230 = value_229
        value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_215, value_216, value_230, "", False, True)
        value_232 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_231, True)
        value_233 = local_t2p_l305545_cc6d8c33bb_42
        value_234 = 0.0
        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_234,))
        value_236 = local_t2p_l305523_2735f3dd6c_1
        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_237, "useCallback", True)
        value_239 = value_238
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_241():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3690776____b6c6a09c40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_241()
            return _Function(unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3690776____b6c6a09c40, invoke, clone, state._function_code(unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3690776____b6c6a09c40), (state, ))
        value_242 = value_241()
        value_243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "event=>{event.stopPropagation()}", False, True, value_242, True)
        value_244 = _Cell(value_243)
        value_245 = _Vector([], 0)
        local_t2p_l305570_2f4e55faa7_245 = _Cell(value_245)
        value_247 = local_t2p_l305570_2f4e55faa7_245
        value_248 = value_247
        value_249 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_248, True)
        value_250 = _Cell(value_249)
        value_251 = _Vector([value_244, value_250], 2)
        local_t2p_l305571_e4afc8bc69_251 = _Cell(value_251)
        value_253 = local_t2p_l305571_e4afc8bc69_251
        value_254 = value_253
        value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_239, value_240, value_254, "", False, True)
        value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_233, value_255, True)
        value_257 = 0.0
        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_257,))
        value_259 = local_t2p_l305523_2735f3dd6c_1
        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259, True)
        value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_260, "useLayoutEffect", True)
        value_262 = value_261
        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_264 = local_t2p_l305527_211983cac4_5
        value_265 = _Cell(value_264)
        value_266 = local_t2p_l305535_1ceb050858_19
        value_267 = _Cell(value_266)
        value_268 = local_t2p_l305539_7941a6597c_30
        value_269 = _Cell(value_268)
        value_270 = local_t2p_l305541_fd1d9b6506_34
        value_271 = _Cell(value_270)
        def value_272(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3690839____0bbee50578(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_273 = capture0._value if not capture0._state else capture0.get()
                value_274 = _Cell(value_273)
                value_275 = capture1._value if not capture1._state else capture1.get()
                value_276 = _storage._copy_e18b50ad06c684(value_275, True)
                value_277 = _Cell(value_276)
                value_278 = capture2._value if not capture2._state else capture2.get()
                value_279 = _Cell(value_278)
                value_280 = capture3._value if not capture3._state else capture3.get()
                value_281 = _Cell(value_280)
                return value_272(value_274, value_277, value_279, value_281)
            return _Function(unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3690839____0bbee50578, invoke, clone, state._function_code(unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3690839____0bbee50578), (state, capture0, capture1, capture2, capture3,))
        value_282 = value_272(value_265, value_267, value_269, value_271)
        value_283 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{if(self.current===null)return;setPosition(placeMenu(anchor,self.current))}", False, True, value_282, True)
        value_284 = _Cell(value_283)
        value_285 = local_t2p_l305535_1ceb050858_19
        value_286 = _Cell(value_285)
        value_287 = local_t2p_l305542_6e2b812e7d_36
        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287, True)
        value_289 = _Cell(value_288)
        value_290 = _Vector([value_286, value_289], 2)
        local_t2p_l305572_e3b665fdc6_290 = _Cell(value_290)
        value_292 = local_t2p_l305572_e3b665fdc6_290
        value_293 = value_292
        value_294 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_293, True)
        value_295 = _Cell(value_294)
        value_296 = _Vector([value_284, value_295], 2)
        local_t2p_l305573_d631b23eb0_296 = _Cell(value_296)
        value_298 = local_t2p_l305573_d631b23eb0_296
        value_299 = value_298
        value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_262, value_263, value_299, "", False, True)
        value_301 = 0.0
        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_301,))
        value_303 = local_t2p_l305523_2735f3dd6c_1
        value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303, True)
        value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_304, "useEffect", True)
        value_306 = value_305
        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_308 = local_t2p_l305524_7bd1f34b1d_2
        value_309 = _Cell(value_308)
        value_310 = local_t2p_l305535_1ceb050858_19
        value_311 = _Cell(value_310)
        value_312 = local_t2p_l305537_9e9126d467_25
        value_313 = _Cell(value_312)
        value_314 = local_t2p_l305539_7941a6597c_30
        value_315 = _Cell(value_314)
        def value_316(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_efd327bed87f.fn_resource_0_mjs_t2p_call_3690958____a5e9648cac(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_317 = capture0._value if not capture0._state else capture0.get()
                value_318 = _Cell(value_317)
                value_319 = capture1._value if not capture1._state else capture1.get()
                value_320 = _storage._copy_e18b50ad06c684(value_319, True)
                value_321 = _Cell(value_320)
                value_322 = capture2._value if not capture2._state else capture2.get()
                value_323 = _storage._copy_e18b50ad06c684(value_322, True)
                value_324 = _Cell(value_323)
                value_325 = capture3._value if not capture3._state else capture3.get()
                value_326 = _Cell(value_325)
                return value_316(value_318, value_321, value_324, value_326)
            return _Function(unit_efd327bed87f.fn_resource_0_mjs_t2p_call_3690958____a5e9648cac, invoke, clone, state._function_code(unit_efd327bed87f.fn_resource_0_mjs_t2p_call_3690958____a5e9648cac), (state, capture0, capture1, capture2, capture3,))
        value_327 = value_316(value_309, value_311, value_313, value_315)
        value_328 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{const menu=self.current;if(menu===null)return void 0;const document=menu.ownerDocument;const composition=(0,_deepseek_ai_dsh_client_ui_primitives_client.observeComposition)(document);const onKeyDown=event=>{if(composition.guards(event)||event.defaultPrevented||event.key!==`Escape`||event.ctrlKey||event.altKey||event.metaKey||event.shiftKey)return;if([...document.querySelectorAll(_deepseek_ai_dsh_client_ui_primitives_client.modalSelector)].at(-1)!==menu)return;event.preventDefault();if(event.repeat)return;const restoreFocus=menu.contains(document.activeElement);onDismiss();if(restoreFocus)(0,_deepseek_ai_dsh_client_ui_primitives_client.focusWithoutRing)(anchor)};document.addEventListener(`keydown`,onKeyDown,true);const onPointerDown=event=>{if(event.target instanceof Node&&menu.contains(event.target))return;onDismiss()};window.addEventListener(`pointerdown`,onPointerDown,true);return()=>{composition.dispose();document.removeEventListener(`keydown`,onKeyDown,true);window.removeEventListener(`pointerdown`,onPointerDown,true)}}", False, True, value_327, True)
        value_329 = _Cell(value_328)
        value_330 = local_t2p_l305535_1ceb050858_19
        value_331 = _Cell(value_330)
        value_332 = local_t2p_l305537_9e9126d467_25
        value_333 = _Cell(value_332)
        value_334 = local_t2p_l305542_6e2b812e7d_36
        value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334, True)
        value_336 = _Cell(value_335)
        value_337 = _Vector([value_331, value_333, value_336], 3)
        local_t2p_l305574_047fcdcd1b_337 = _Cell(value_337)
        value_339 = local_t2p_l305574_047fcdcd1b_337
        value_340 = value_339
        value_341 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_340, True)
        value_342 = _Cell(value_341)
        value_343 = _Vector([value_329, value_342], 2)
        local_t2p_l305575_32935b3cb8_343 = _Cell(value_343)
        value_345 = local_t2p_l305575_32935b3cb8_343
        value_346 = value_345
        value_347 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_306, value_307, value_346, "", False, True)
        value_348 = local_t2p_l305542_6e2b812e7d_36
        value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348, True)
        value_350 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_349, True)
        value_351 = not (value_350)
        value_352 = value_351
        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_352,))
        value_354 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_353, True)
        if value_354:
            value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            raise _Return(value_355)
        else:
            pass
        value_356 = 0.0
        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_356,))
        value_358 = local_t2p_l305525_ef69324fbd_3
        value_359 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_358, True)
        value_360 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_359, "createPortal", True)
        value_361 = value_360
        value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_363 = 0.0
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_363,))
        value_365 = local_t2p_l305522_183a75df8b_0
        value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365, True)
        value_367 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_366, "jsxs", True)
        value_368 = value_367
        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_370 = local_t2p_l305524_7bd1f34b1d_2
        value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370, True)
        value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_371, "MenuSurface", True)
        value_373 = _Cell(value_372)
        value_374 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l305576_9234399aaa_374 = value_374
        value_376 = local_t2p_l305576_9234399aaa_374
        value_377 = local_t2p_l305526_bb06391f7c_4
        value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377, True)
        value_379 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_378, "menu", True)
        value_380 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_376, "className", value_379, True)
        value_381 = local_t2p_l305576_9234399aaa_374
        value_382 = local_t2p_l305539_7941a6597c_30
        value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382, True)
        value_384 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_381, "ref", value_383, True)
        value_385 = local_t2p_l305576_9234399aaa_374
        value_386 = "menu"
        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
        value_388 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_385, "role", value_387, True)
        value_389 = local_t2p_l305576_9234399aaa_374
        value_390 = True
        value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_390,))
        value_392 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_389, "data-dockkit-tab-menu", value_391, True)
        value_393 = local_t2p_l305576_9234399aaa_374
        def value_394():
            nonlocal local_t2p_l305522_183a75df8b_0, local_t2p_l305523_2735f3dd6c_1, local_t2p_l305524_7bd1f34b1d_2, local_t2p_l305525_ef69324fbd_3, local_t2p_l305526_bb06391f7c_4, local_t2p_l305527_211983cac4_5, local_t2p_l305532_38fdab921b_10
            value_395 = local_t2p_l305540_998785431d_32
            value_396 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_395, True)
            local_t2p_l305577_b967c164e9_396 = value_396
            value_398 = local_t2p_l305577_b967c164e9_396
            value_399 = value_398.tag
            value_400 = value_399 == 0
            value_401 = value_400
            if not value_400:
                value_402 = local_t2p_l305577_b967c164e9_396
                value_403 = value_402.tag
                value_404 = value_403 == 1
                value_401 = value_404
            if value_401:
                value_406 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l305578_fa991f3d9e_406 = value_406
                value_408 = local_t2p_l305578_fa991f3d9e_406
                value_409 = "hidden"
                value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                value_411 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_408, "visibility", value_410, True)
                value_412 = local_t2p_l305578_fa991f3d9e_406
                value_413 = 0.0
                value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_413,))
                value_415 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_412, "top", value_414, True)
                value_416 = local_t2p_l305578_fa991f3d9e_406
                value_417 = 0.0
                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_417,))
                value_419 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_416, "left", value_418, True)
                value_420 = local_t2p_l305578_fa991f3d9e_406
                value_421 = value_420
                value_405 = value_421
            else:
                value_422 = local_t2p_l305577_b967c164e9_396
                value_405 = value_422
            value_423 = value_405
            return value_423
        value_424 = value_394()
        value_425 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_393, "style", value_424, True)
        value_426 = local_t2p_l305576_9234399aaa_374
        value_427 = local_t2p_l305543_2ce0306fb3_38
        value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427, True)
        value_429 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_426, "onPointerDown", value_428, True)
        value_430 = local_t2p_l305576_9234399aaa_374
        value_431 = local_t2p_l305544_83fd59ff96_40
        value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431, True)
        value_433 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_430, "onClick", value_432, True)
        value_434 = local_t2p_l305576_9234399aaa_374
        value_435 = local_t2p_l305545_cc6d8c33bb_42
        value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_435, True)
        value_437 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_434, "onAuxClick", value_436, True)
        value_438 = local_t2p_l305576_9234399aaa_374
        def value_439():
            nonlocal local_t2p_l305522_183a75df8b_0, local_t2p_l305523_2735f3dd6c_1, local_t2p_l305524_7bd1f34b1d_2, local_t2p_l305525_ef69324fbd_3, local_t2p_l305526_bb06391f7c_4, local_t2p_l305527_211983cac4_5, local_t2p_l305532_38fdab921b_10
            value_440 = local_t2p_l305536_cd5488e5fb_22
            value_441 = 0.0
            value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_441,))
            value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_444 = value_443
            value_445 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_440, value_444, True)
            value_446 = not (value_445)
            value_447 = value_446
            value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_447,))
            local_t2p_l305579_328e484988_448 = value_448
            value_450 = local_t2p_l305579_328e484988_448
            value_451 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_450, True)
            if value_451:
                value_453 = 0.0
                value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_453,))
                value_455 = local_t2p_l305522_183a75df8b_0
                value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455, True)
                value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_456, "jsx", True)
                value_458 = value_457
                value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_460 = "button"
                value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                value_462 = _Cell(value_461)
                value_463 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l305580_1fd0fb81ed_463 = value_463
                value_465 = local_t2p_l305580_1fd0fb81ed_463
                value_466 = "button"
                value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_466,))
                value_468 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_465, "type", value_467, True)
                value_469 = local_t2p_l305580_1fd0fb81ed_463
                value_470 = "menuitem"
                value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_470,))
                value_472 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_469, "role", value_471, True)
                value_473 = local_t2p_l305580_1fd0fb81ed_463
                value_474 = local_t2p_l305526_bb06391f7c_4
                value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_474, True)
                value_476 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_475, "menuItem", True)
                value_477 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_473, "className", value_476, True)
                value_478 = local_t2p_l305580_1fd0fb81ed_463
                value_479 = True
                value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_479,))
                value_481 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_478, "data-dockkit-menu-close", value_480, True)
                value_482 = local_t2p_l305580_1fd0fb81ed_463
                value_483 = local_t2p_l305536_cd5488e5fb_22
                value_484 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_482, "onClick", value_483, True)
                value_485 = local_t2p_l305580_1fd0fb81ed_463
                value_486 = local_t2p_l305534_f64182b4ab_16
                value_487 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_486, "closeTab", True)
                value_488 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_485, "children", value_487, True)
                value_489 = local_t2p_l305580_1fd0fb81ed_463
                value_490 = value_489
                value_491 = _Cell(value_490)
                value_492 = _Vector([value_462, value_491], 2)
                local_t2p_l305581_a606f3d383_492 = _Cell(value_492)
                value_494 = local_t2p_l305581_a606f3d383_492
                value_495 = value_494
                value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_458, value_459, value_495, "", False, True)
                value_452 = value_496
            else:
                value_497 = local_t2p_l305579_328e484988_448
                value_452 = value_497
            value_498 = value_452
            value_499 = _Cell(value_498)
            value_500 = local_t2p_l305538_0b5bbe754e_28
            value_501 = _Cell(value_500)
            value_502 = _Vector([value_499, value_501], 2)
            local_t2p_l305582_37599f4eb9_502 = _Cell(value_502)
            value_504 = local_t2p_l305582_37599f4eb9_502
            value_505 = value_504
            return value_505
        value_506 = value_439()
        value_507 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_506, True)
        value_508 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_438, "children", value_507, True)
        value_509 = local_t2p_l305576_9234399aaa_374
        value_510 = value_509
        value_511 = _Cell(value_510)
        value_512 = _Vector([value_373, value_511], 2)
        local_t2p_l305583_885d8cc29f_512 = _Cell(value_512)
        value_514 = local_t2p_l305583_885d8cc29f_512
        value_515 = value_514
        value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_368, value_369, value_515, "", False, True)
        value_517 = _Cell(value_516)
        value_518 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        value_519 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_518, "body", True)
        value_520 = _Cell(value_519)
        value_521 = _Vector([value_517, value_520], 2)
        local_t2p_l305584_544ae5e79f_521 = _Cell(value_521)
        value_523 = local_t2p_l305584_544ae5e79f_521
        value_524 = value_523
        value_525 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_361, value_362, value_524, "", False, True)
        raise _Return(value_525)
        value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_526)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_3753070____3ae5a1f689 = False
def fn_resource_0_mjs_t2p_fn_3753070____3ae5a1f689(state, local_t2p_l311711_7b34ebe7d3_0, local_t2p_l311712_349636a637_1, local_t2p_l311713_784c5f48f8_2, local_t2p_l311714_44cc11225a_3, local_t2p_l311715_46543e2980_4, local_t2p_l311716_d99f2dad96_5, local_t2p_l311717_ac93624a75_6, local_t2p_l311718_5cbf7c4799_7, local_t2p_l311719_8a2d11efd0_8, local_t2p_l311720_0c1368e5e0_9, local_t2p_l311721_5d42779381_10, local_t2p_l311722_64dfe0fe99_11, local_t2p_l311723_69490a2db0_12, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_3753070____3ae5a1f689"
    if not _by_value:
        local_t2p_l311711_7b34ebe7d3_0 = local_t2p_l311711_7b34ebe7d3_0._value if not local_t2p_l311711_7b34ebe7d3_0._state else local_t2p_l311711_7b34ebe7d3_0.get()
        local_t2p_l311712_349636a637_1 = local_t2p_l311712_349636a637_1._value if not local_t2p_l311712_349636a637_1._state else local_t2p_l311712_349636a637_1.get()
        local_t2p_l311713_784c5f48f8_2 = local_t2p_l311713_784c5f48f8_2._value if not local_t2p_l311713_784c5f48f8_2._state else local_t2p_l311713_784c5f48f8_2.get()
        local_t2p_l311714_44cc11225a_3 = local_t2p_l311714_44cc11225a_3._value if not local_t2p_l311714_44cc11225a_3._state else local_t2p_l311714_44cc11225a_3.get()
        local_t2p_l311715_46543e2980_4 = local_t2p_l311715_46543e2980_4._value if not local_t2p_l311715_46543e2980_4._state else local_t2p_l311715_46543e2980_4.get()
        local_t2p_l311716_d99f2dad96_5 = local_t2p_l311716_d99f2dad96_5._value if not local_t2p_l311716_d99f2dad96_5._state else local_t2p_l311716_d99f2dad96_5.get()
        local_t2p_l311717_ac93624a75_6 = local_t2p_l311717_ac93624a75_6._value if not local_t2p_l311717_ac93624a75_6._state else local_t2p_l311717_ac93624a75_6.get()
        local_t2p_l311721_5d42779381_10 = local_t2p_l311721_5d42779381_10._value if not local_t2p_l311721_5d42779381_10._state else local_t2p_l311721_5d42779381_10.get()
        local_t2p_l311722_64dfe0fe99_11 = local_t2p_l311722_64dfe0fe99_11._value if not local_t2p_l311722_64dfe0fe99_11._state else local_t2p_l311722_64dfe0fe99_11.get()
        local_t2p_l311723_69490a2db0_12 = local_t2p_l311723_69490a2db0_12._value if not local_t2p_l311723_69490a2db0_12._state else local_t2p_l311723_69490a2db0_12.get()
    global _linked_fn_resource_0_mjs_t2p_fn_3753070____3ae5a1f689, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_3753070____3ae5a1f689:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_3753070____3ae5a1f689 = True
    try:
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "declared", False, True)
        local_t2p_l311724_fe7d01bc8b_14 = value_14
        value_16 = local_t2p_l311713_784c5f48f8_2
        local_t2p_l311725_7cd315bc35_16 = value_16
        value_18 = local_t2p_l311725_7cd315bc35_16
        value_19 = "isFactoryLive"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l311726_e835752d7d_21 = value_21
        value_23 = local_t2p_l311725_7cd315bc35_16
        value_24 = local_t2p_l311726_e835752d7d_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l311727_50f479c16d_25 = value_25
        value_27 = local_t2p_l311727_50f479c16d_25
        value_28 = local_t2p_l311725_7cd315bc35_16
        value_29 = local_t2p_l311726_e835752d7d_21
        value_30 = local_t2p_l311714_44cc11225a_3
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l311728_036fa67191_32 = _Cell(value_32)
        value_34 = local_t2p_l311728_036fa67191_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_35, True)
        value_37 = value_36
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        value_39 = not (value_38)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_43 = local_t2p_l311712_349636a637_1
            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "StaleAuthorizationError", True)
            value_46 = "renderSlot('"
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            value_48 = local_t2p_l311721_5d42779381_10
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_48, True)
            value_50 = "') from a disposed Factory"
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_51, True)
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_47, value_52, True)
            value_54 = _Cell(value_53)
            value_55 = _Vector([value_54], 1)
            local_t2p_l311729_024a283f35_55 = _Cell(value_55)
            value_57 = local_t2p_l311729_024a283f35_55
            value_58 = value_57
            value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_45, value_58, True)
            raise _Thrown("_exception_e18b50ad06c684", value_59, True)
        else:
            pass
        value_60 = local_t2p_l311724_fe7d01bc8b_14
        value_61 = local_t2p_l311715_46543e2980_4
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
        value_63 = local_t2p_l311721_5d42779381_10
        value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_62, value_63, True)
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_64, True)
        value_66 = local_t2p_l311724_fe7d01bc8b_14
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = 0.0
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_71 = value_70
        value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_67, value_71, True)
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
        if value_75:
            value_76 = local_t2p_l311712_349636a637_1
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "SlotOwnershipError", True)
            value_79 = "slot '"
            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
            value_81 = local_t2p_l311721_5d42779381_10
            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_81, True)
            value_83 = "' is not declared by this Factory"
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_84, True)
            value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_85, True)
            value_87 = _Cell(value_86)
            value_88 = _Vector([value_87], 1)
            local_t2p_l311730_1a4266b49e_88 = _Cell(value_88)
            value_90 = local_t2p_l311730_1a4266b49e_88
            value_91 = value_90
            value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_78, value_91, True)
            raise _Thrown("_exception_e18b50ad06c684", value_92, True)
        else:
            pass
        value_93 = local_t2p_l311724_fe7d01bc8b_14
        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
        value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_94, "kind", True)
        value_96 = "chain"
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
        value_98 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_95, value_97, True)
        value_99 = value_98
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
        value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_100, True)
        if value_101:
            value_102 = local_t2p_l311712_349636a637_1
            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "SlotOwnershipError", True)
            value_105 = "slot '"
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
            value_107 = local_t2p_l311721_5d42779381_10
            value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_107, True)
            value_109 = "' is declared 'chain' — use renderSlotChain"
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
            value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_110, True)
            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_106, value_111, True)
            value_113 = _Cell(value_112)
            value_114 = _Vector([value_113], 1)
            local_t2p_l311731_08e33c8fef_114 = _Cell(value_114)
            value_116 = local_t2p_l311731_08e33c8fef_114
            value_117 = value_116
            value_118 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_104, value_117, True)
            raise _Thrown("_exception_e18b50ad06c684", value_118, True)
        else:
            pass
        value_119 = 0.0
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_119,))
        value_121 = local_t2p_l311711_7b34ebe7d3_0
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, "jsx", True)
        value_124 = value_123
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_126 = local_t2p_l311717_ac93624a75_6
        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
        value_128 = _Cell(value_127)
        value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l311732_b059fcbfcb_129 = value_129
        value_131 = local_t2p_l311732_b059fcbfcb_129
        value_132 = local_t2p_l311721_5d42779381_10
        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "slotKey", value_132, True)
        value_134 = local_t2p_l311732_b059fcbfcb_129
        value_135 = local_t2p_l311722_64dfe0fe99_11
        value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, "ownerProps", value_135, True)
        value_137 = local_t2p_l311732_b059fcbfcb_129
        value_138 = local_t2p_l311723_69490a2db0_12
        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_137, "opts", value_138, True)
        value_140 = local_t2p_l311732_b059fcbfcb_129
        value_141 = local_t2p_l311724_fe7d01bc8b_14
        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
        value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_142, "inline", True)
        value_144 = True
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
        value_146 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_143, value_145, True)
        value_147 = value_146
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
        value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_140, "declaredInline", value_148, True)
        value_150 = local_t2p_l311732_b059fcbfcb_129
        value_151 = local_t2p_l311716_d99f2dad96_5
        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
        value_153 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_150, "moduleName", value_152, True)
        value_154 = local_t2p_l311732_b059fcbfcb_129
        value_155 = value_154
        value_156 = _Cell(value_155)
        value_157 = _Vector([value_128, value_156], 2)
        local_t2p_l311733_57c812de07_157 = _Cell(value_157)
        value_159 = local_t2p_l311733_57c812de07_157
        value_160 = value_159
        value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_124, value_125, value_160, "", False, True)
        raise _Return(value_161)
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_162)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3772813____bcfff7818f = False
def fn_resource_0_mjs_t2p_call_3772813____bcfff7818f(state, local_t2p_l313364_98a00f8262_0, local_t2p_l313365_f83b399d3f_1, local_t2p_l313366_47fe304d2e_2, local_t2p_l313367_60c0446c3c_3, local_t2p_l313368_5d5aaf1078_4, local_t2p_l313369_11b77753a0_5, local_t2p_l313370_5b3750bdff_6, local_t2p_l313371_932cee4219_7, local_t2p_l313372_7f77f38837_8, local_t2p_l313373_e4448cd6af_9, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3772813____bcfff7818f"
    if not _by_value:
        local_t2p_l313364_98a00f8262_0 = local_t2p_l313364_98a00f8262_0._value if not local_t2p_l313364_98a00f8262_0._state else local_t2p_l313364_98a00f8262_0.get()
        local_t2p_l313365_f83b399d3f_1 = local_t2p_l313365_f83b399d3f_1._value if not local_t2p_l313365_f83b399d3f_1._state else local_t2p_l313365_f83b399d3f_1.get()
        local_t2p_l313366_47fe304d2e_2 = local_t2p_l313366_47fe304d2e_2._value if not local_t2p_l313366_47fe304d2e_2._state else local_t2p_l313366_47fe304d2e_2.get()
        local_t2p_l313367_60c0446c3c_3 = local_t2p_l313367_60c0446c3c_3._value if not local_t2p_l313367_60c0446c3c_3._state else local_t2p_l313367_60c0446c3c_3.get()
        local_t2p_l313368_5d5aaf1078_4 = local_t2p_l313368_5d5aaf1078_4._value if not local_t2p_l313368_5d5aaf1078_4._state else local_t2p_l313368_5d5aaf1078_4.get()
        local_t2p_l313369_11b77753a0_5 = local_t2p_l313369_11b77753a0_5._value if not local_t2p_l313369_11b77753a0_5._state else local_t2p_l313369_11b77753a0_5.get()
        local_t2p_l313370_5b3750bdff_6 = local_t2p_l313370_5b3750bdff_6._value if not local_t2p_l313370_5b3750bdff_6._state else local_t2p_l313370_5b3750bdff_6.get()
        local_t2p_l313371_932cee4219_7 = local_t2p_l313371_932cee4219_7._value if not local_t2p_l313371_932cee4219_7._state else local_t2p_l313371_932cee4219_7.get()
        local_t2p_l313373_e4448cd6af_9 = local_t2p_l313373_e4448cd6af_9._value if not local_t2p_l313373_e4448cd6af_9._state else local_t2p_l313373_e4448cd6af_9.get()
    global _linked_fn_resource_0_mjs_t2p_call_3772813____bcfff7818f, unit_9b189956d706
    if not _linked_fn_resource_0_mjs_t2p_call_3772813____bcfff7818f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3d as unit_9b189956d706
        _linked_fn_resource_0_mjs_t2p_call_3772813____bcfff7818f = True
    try:
        value_11 = local_t2p_l313364_98a00f8262_0
        value_12 = local_t2p_l313365_f83b399d3f_1
        value_13 = local_t2p_l313366_47fe304d2e_2
        value_14 = local_t2p_l313367_60c0446c3c_3
        value_15 = local_t2p_l313368_5d5aaf1078_4
        value_16 = local_t2p_l313369_11b77753a0_5
        value_17 = local_t2p_l313373_e4448cd6af_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l313370_5b3750bdff_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l313371_932cee4219_7
        value_22 = _Cell(value_21)
        value_23 = unit_9b189956d706.fn_resource_0_mjs_t2p_fn_3772813____f1d650d135(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3746589____66bd7dada7 = False
def fn_resource_0_mjs_t2p_call_3746589____66bd7dada7(state, local_t2p_l315835_2e3db0a90e_0, local_t2p_l315836_60e4727fde_1, local_t2p_l315837_3a17ade988_2, local_t2p_l315838_54dded1fe6_3, local_t2p_l315839_779e85bef0_4, local_t2p_l315840_18caa26877_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3746589____66bd7dada7"
    if not _by_value:
        local_t2p_l315835_2e3db0a90e_0 = local_t2p_l315835_2e3db0a90e_0._value if not local_t2p_l315835_2e3db0a90e_0._state else local_t2p_l315835_2e3db0a90e_0.get()
        local_t2p_l315836_60e4727fde_1 = local_t2p_l315836_60e4727fde_1._value if not local_t2p_l315836_60e4727fde_1._state else local_t2p_l315836_60e4727fde_1.get()
        local_t2p_l315837_3a17ade988_2 = local_t2p_l315837_3a17ade988_2._value if not local_t2p_l315837_3a17ade988_2._state else local_t2p_l315837_3a17ade988_2.get()
        local_t2p_l315838_54dded1fe6_3 = local_t2p_l315838_54dded1fe6_3._value if not local_t2p_l315838_54dded1fe6_3._state else local_t2p_l315838_54dded1fe6_3.get()
        local_t2p_l315839_779e85bef0_4 = local_t2p_l315839_779e85bef0_4._value if not local_t2p_l315839_779e85bef0_4._state else local_t2p_l315839_779e85bef0_4.get()
        local_t2p_l315840_18caa26877_5 = local_t2p_l315840_18caa26877_5._value if not local_t2p_l315840_18caa26877_5._state else local_t2p_l315840_18caa26877_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_3746589____66bd7dada7, unit_efd327bed87f
    if not _linked_fn_resource_0_mjs_t2p_call_3746589____66bd7dada7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_75 as unit_efd327bed87f
        _linked_fn_resource_0_mjs_t2p_call_3746589____66bd7dada7 = True
    try:
        value_7 = local_t2p_l315835_2e3db0a90e_0
        value_8 = local_t2p_l315836_60e4727fde_1
        value_9 = local_t2p_l315840_18caa26877_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l315837_3a17ade988_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l315838_54dded1fe6_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l315839_779e85bef0_4
        value_16 = _Cell(value_15)
        value_17 = unit_efd327bed87f.fn_resource_0_mjs_t2p_fn_3746589____20270a5296(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3746677____f10540c174 = False
def fn_resource_0_mjs_t2p_call_3746677____f10540c174(state, local_t2p_l315849_5ecda928d3_0, local_t2p_l315850_226223b877_1, local_t2p_l315851_7c8d133ceb_2, local_t2p_l315852_a95c671225_3, local_t2p_l315853_bdba360cf3_4, local_t2p_l315854_39da620176_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3746677____f10540c174"
    if not _by_value:
        local_t2p_l315849_5ecda928d3_0 = local_t2p_l315849_5ecda928d3_0._value if not local_t2p_l315849_5ecda928d3_0._state else local_t2p_l315849_5ecda928d3_0.get()
        local_t2p_l315850_226223b877_1 = local_t2p_l315850_226223b877_1._value if not local_t2p_l315850_226223b877_1._state else local_t2p_l315850_226223b877_1.get()
        local_t2p_l315851_7c8d133ceb_2 = local_t2p_l315851_7c8d133ceb_2._value if not local_t2p_l315851_7c8d133ceb_2._state else local_t2p_l315851_7c8d133ceb_2.get()
        local_t2p_l315852_a95c671225_3 = local_t2p_l315852_a95c671225_3._value if not local_t2p_l315852_a95c671225_3._state else local_t2p_l315852_a95c671225_3.get()
        local_t2p_l315853_bdba360cf3_4 = local_t2p_l315853_bdba360cf3_4._value if not local_t2p_l315853_bdba360cf3_4._state else local_t2p_l315853_bdba360cf3_4.get()
        local_t2p_l315854_39da620176_5 = local_t2p_l315854_39da620176_5._value if not local_t2p_l315854_39da620176_5._state else local_t2p_l315854_39da620176_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_3746677____f10540c174, unit_b0201f0a4ab8
    if not _linked_fn_resource_0_mjs_t2p_call_3746677____f10540c174:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e5 as unit_b0201f0a4ab8
        _linked_fn_resource_0_mjs_t2p_call_3746677____f10540c174 = True
    try:
        value_7 = local_t2p_l315849_5ecda928d3_0
        value_8 = local_t2p_l315850_226223b877_1
        value_9 = local_t2p_l315854_39da620176_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l315851_7c8d133ceb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l315852_a95c671225_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l315853_bdba360cf3_4
        value_16 = _Cell(value_15)
        value_17 = unit_b0201f0a4ab8.fn_resource_0_mjs_t2p_fn_3746677____ceb30813d8(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_3797838____bc14c2fb62 = False
def fn_resource_0_mjs_t2p_fn_3797838____bc14c2fb62(state, local_t2p_l318285_b00639983b_0, local_t2p_l318286_63ba4b7894_1, local_t2p_l318287_38d3f9b126_2, local_t2p_l318288_abf079739a_3, local_t2p_l318289_11be160f54_4, local_t2p_l318290_f9d7c971dd_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_3797838____bc14c2fb62"
    if not _by_value:
        local_t2p_l318286_63ba4b7894_1 = local_t2p_l318286_63ba4b7894_1._value if not local_t2p_l318286_63ba4b7894_1._state else local_t2p_l318286_63ba4b7894_1.get()
        local_t2p_l318288_abf079739a_3 = local_t2p_l318288_abf079739a_3._value if not local_t2p_l318288_abf079739a_3._state else local_t2p_l318288_abf079739a_3.get()
        local_t2p_l318289_11be160f54_4 = local_t2p_l318289_11be160f54_4._value if not local_t2p_l318289_11be160f54_4._state else local_t2p_l318289_11be160f54_4.get()
        local_t2p_l318290_f9d7c971dd_5 = local_t2p_l318290_f9d7c971dd_5._value if not local_t2p_l318290_f9d7c971dd_5._state else local_t2p_l318290_f9d7c971dd_5.get()
    global _linked_fn_resource_0_mjs_t2p_fn_3797838____bc14c2fb62, unit_07ca74ef2e24, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_3797838____bc14c2fb62:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_08 as unit_07ca74ef2e24
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_3797838____bc14c2fb62 = True
    try:
        value_7 = local_t2p_l318286_63ba4b7894_1
        local_t2p_l318291_d9d2e8ffe5_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "options", False, True)
        local_t2p_l318292_627f19231a_9 = value_9
        value_11 = local_t2p_l318292_627f19231a_9
        value_12 = local_t2p_l318289_11be160f54_4
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = local_t2p_l318288_abf079739a_3
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "ctx", True)
        local_t2p_l318293_2475335d10_15 = value_15
        value_17 = local_t2p_l318293_2475335d10_15
        value_18 = "effect"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l318294_1f5c50b53e_20 = value_20
        value_22 = local_t2p_l318293_2475335d10_15
        value_23 = local_t2p_l318294_1f5c50b53e_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l318295_99c2e8ead4_24 = value_24
        value_26 = local_t2p_l318295_99c2e8ead4_24
        value_27 = local_t2p_l318293_2475335d10_15
        value_28 = local_t2p_l318294_1f5c50b53e_20
        value_29 = local_t2p_l318288_abf079739a_3
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l318290_f9d7c971dd_5
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l318292_627f19231a_9
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_07ca74ef2e24.fn_resource_0_mjs_t2p_call_3797933____58800a9e47(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                value_41 = _Cell(value_40)
                value_42 = capture2._value if not capture2._state else capture2.get()
                value_43 = _Cell(value_42)
                return value_35(value_38, value_41, value_43)
            return _Function(unit_07ca74ef2e24.fn_resource_0_mjs_t2p_call_3797933____58800a9e47, invoke, clone, state._function_code(unit_07ca74ef2e24.fn_resource_0_mjs_t2p_call_3797933____58800a9e47), (state, capture0, capture1, capture2,))
        value_44 = value_35(value_30, value_32, value_34)
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>this[`_registerFactory`](options,component)", False, True, value_44, True)
        value_46 = _Cell(value_45)
        value_47 = "slots.registerFactory()"
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_46, value_49], 2)
        local_t2p_l318296_6e98cfed51_50 = _Cell(value_50)
        value_52 = local_t2p_l318296_6e98cfed51_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_53, True)
        value_55 = value_54
        return value_55
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_56
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3824979____9a036281e3 = False
def fn_resource_0_mjs_t2p_call_3824979____9a036281e3(state, local_t2p_l321890_26102b6c65_0, local_t2p_l321891_e0db0c739e_1, local_t2p_l321892_68d738d043_2, local_t2p_l321893_611ca191b4_3, local_t2p_l321894_a214fb1ca2_4, local_t2p_l321895_1589219d6b_5, local_t2p_l321896_ac5d852a29_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3824979____9a036281e3"
    if not _by_value:
        local_t2p_l321890_26102b6c65_0 = local_t2p_l321890_26102b6c65_0._value if not local_t2p_l321890_26102b6c65_0._state else local_t2p_l321890_26102b6c65_0.get()
        local_t2p_l321891_e0db0c739e_1 = local_t2p_l321891_e0db0c739e_1._value if not local_t2p_l321891_e0db0c739e_1._state else local_t2p_l321891_e0db0c739e_1.get()
        local_t2p_l321892_68d738d043_2 = local_t2p_l321892_68d738d043_2._value if not local_t2p_l321892_68d738d043_2._state else local_t2p_l321892_68d738d043_2.get()
        local_t2p_l321893_611ca191b4_3 = local_t2p_l321893_611ca191b4_3._value if not local_t2p_l321893_611ca191b4_3._state else local_t2p_l321893_611ca191b4_3.get()
        local_t2p_l321894_a214fb1ca2_4 = local_t2p_l321894_a214fb1ca2_4._value if not local_t2p_l321894_a214fb1ca2_4._state else local_t2p_l321894_a214fb1ca2_4.get()
        local_t2p_l321896_ac5d852a29_6 = local_t2p_l321896_ac5d852a29_6._value if not local_t2p_l321896_ac5d852a29_6._state else local_t2p_l321896_ac5d852a29_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_3824979____9a036281e3, unit_9373022d1182
    if not _linked_fn_resource_0_mjs_t2p_call_3824979____9a036281e3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5f as unit_9373022d1182
        _linked_fn_resource_0_mjs_t2p_call_3824979____9a036281e3 = True
    try:
        value_8 = local_t2p_l321890_26102b6c65_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l321891_e0db0c739e_1
        value_11 = local_t2p_l321892_68d738d043_2
        value_12 = local_t2p_l321896_ac5d852a29_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l321893_611ca191b4_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l321894_a214fb1ca2_4
        value_17 = _Cell(value_16)
        value_18 = unit_9373022d1182.fn_resource_0_mjs_t2p_fn_3824979____61ae237e56(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_method_3829081____67d70dc873 = False
def fn_resource_0_mjs_t2p_method_3829081____67d70dc873(state, local_t2p_l322707_01b3ab305d_0, local_t2p_l322708_3779617330_1, local_t2p_l322709_2108d9fbff_2, local_t2p_l322710_a33de68b40_3, local_t2p_l322711_179abd2de4_4, local_t2p_l322712_e31b8e1b0a_5, local_t2p_l322713_2ae39ba3f5_6, local_t2p_l322714_4a6cd01369_7, local_t2p_l322715_c3f9ba960f_8, local_t2p_l322716_b72ccca7a5_9, local_t2p_l322717_f44fa99726_10, local_t2p_l322718_8702b72668_11, local_t2p_l322719_7f27fe9cd6_12, local_t2p_l322720_0ad3d84d1c_13, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_method_3829081____67d70dc873"
    if not _by_value:
        local_t2p_l322717_f44fa99726_10 = local_t2p_l322717_f44fa99726_10._value if not local_t2p_l322717_f44fa99726_10._state else local_t2p_l322717_f44fa99726_10.get()
        local_t2p_l322719_7f27fe9cd6_12 = local_t2p_l322719_7f27fe9cd6_12._value if not local_t2p_l322719_7f27fe9cd6_12._state else local_t2p_l322719_7f27fe9cd6_12.get()
    global _linked_fn_resource_0_mjs_t2p_method_3829081____67d70dc873, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_3829081____67d70dc873:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_3829081____67d70dc873 = True
    try:
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l322721_a6293a9494_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyedHooks", False, True)
        local_t2p_l322722_f242c5a883_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "props", False, True)
        local_t2p_l322723_2839115f5d_19 = value_19
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "finalProps", False, True)
        local_t2p_l322724_44c607bd9e_21 = value_21
        value_23 = local_t2p_l322721_a6293a9494_15
        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l322725_0299f764a1_24 = value_24
        value_26 = local_t2p_l322725_0299f764a1_24
        value_27 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_27, True)
        value_29 = local_t2p_l322722_f242c5a883_17
        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l322726_a2c67fe132_30 = value_30
        value_32 = local_t2p_l322726_a2c67fe132_30
        value_33 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_33, True)
        value_35 = local_t2p_l322723_2839115f5d_19
        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l322727_ef9287e1ff_36 = value_36
        value_38 = local_t2p_l322727_ef9287e1ff_36
        value_39 = value_38
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_39, True)
        value_41 = local_t2p_l322724_44c607bd9e_21
        value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_43 = _Vector([], 0)
        local_t2p_l322728_15276aad70_43 = _Cell(value_43)
        value_45 = local_t2p_l322728_15276aad70_43
        value_46 = value_45
        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_42, value_46, True)
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_47, True)
        value_49 = local_t2p_l322719_7f27fe9cd6_12
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "descriptors", True)
        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_50, True)
        local_t2p_l322729_6158c440e7_51 = value_51
        value_53 = local_t2p_l322729_6158c440e7_51
        value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_53, 0.0, True)
        local_t2p_l322730_f9e507c8e6_54 = value_54
        value_56 = None
        try:
            try:
                while True:
                    value_58 = local_t2p_l322730_f9e507c8e6_54
                    value_59 = value_58 >= 0.0
                    value_60 = value_59
                    if not value_60:
                        break
                    try:
                        def value_61():
                            nonlocal local_t2p_l322717_f44fa99726_10, local_t2p_l322719_7f27fe9cd6_12, local_t2p_l322730_f9e507c8e6_54
                            value_62 = local_t2p_l322729_6158c440e7_51
                            value_63 = local_t2p_l322730_f9e507c8e6_54
                            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_62, value_63, True)
                            local_t2p_l322731_3e7c1a07a8_64 = value_64
                            value_66 = local_t2p_l322717_f44fa99726_10
                            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_69 = "hook"
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                            value_71 = _Cell(value_70)
                            value_72 = local_t2p_l322721_a6293a9494_15
                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
                            value_74 = _Cell(value_73)
                            value_75 = local_t2p_l322731_3e7c1a07a8_64
                            value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "hooks", True)
                            value_77 = _Cell(value_76)
                            value_78 = local_t2p_l322724_44c607bd9e_21
                            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
                            value_80 = _Cell(value_79)
                            value_81 = _Vector([value_71, value_74, value_77, value_80], 4)
                            local_t2p_l322732_ae8926bae3_81 = _Cell(value_81)
                            value_83 = local_t2p_l322732_ae8926bae3_81
                            value_84 = value_83
                            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_67, value_68, value_84, "declareAbsent", True, True)
                            value_86 = local_t2p_l322717_f44fa99726_10
                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_89 = "keyed hook"
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                            value_91 = _Cell(value_90)
                            value_92 = local_t2p_l322722_f242c5a883_17
                            value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
                            value_94 = _Cell(value_93)
                            value_95 = local_t2p_l322731_3e7c1a07a8_64
                            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "keyedHooks", True)
                            value_97 = _Cell(value_96)
                            value_98 = local_t2p_l322724_44c607bd9e_21
                            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
                            value_100 = _Cell(value_99)
                            value_101 = _Vector([value_91, value_94, value_97, value_100], 4)
                            local_t2p_l322733_379208bac0_101 = _Cell(value_101)
                            value_103 = local_t2p_l322733_379208bac0_101
                            value_104 = value_103
                            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_87, value_88, value_104, "declareAbsent", True, True)
                            value_106 = local_t2p_l322717_f44fa99726_10
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
                            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_109 = "prop"
                            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                            value_111 = _Cell(value_110)
                            value_112 = local_t2p_l322723_2839115f5d_19
                            value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
                            value_114 = _Cell(value_113)
                            value_115 = local_t2p_l322731_3e7c1a07a8_64
                            value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "props", True)
                            value_117 = _Cell(value_116)
                            value_118 = local_t2p_l322724_44c607bd9e_21
                            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
                            value_120 = _Cell(value_119)
                            value_121 = _Vector([value_111, value_114, value_117, value_120], 4)
                            local_t2p_l322734_f4cfe26058_121 = _Cell(value_121)
                            value_123 = local_t2p_l322734_f4cfe26058_121
                            value_124 = value_123
                            value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_107, value_108, value_124, "declareAbsent", True, True)
                        value_61()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_126():
                            nonlocal local_t2p_l322717_f44fa99726_10, local_t2p_l322719_7f27fe9cd6_12, local_t2p_l322730_f9e507c8e6_54
                            value_127 = local_t2p_l322729_6158c440e7_51
                            value_128 = local_t2p_l322730_f9e507c8e6_54
                            value_129 = value_128 + 1.0
                            value_130 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_127, value_129, True)
                            local_t2p_l322730_f9e507c8e6_54 = value_130
                        value_126()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_57:
                if value_57.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l322735_6d918eface_130 = _Cell(value_57.value)
                    value_132 = None
                    try:
                        try:
                            def value_134():
                                nonlocal local_t2p_l322717_f44fa99726_10, local_t2p_l322719_7f27fe9cd6_12, local_t2p_l322730_f9e507c8e6_54
                                value_135 = local_t2p_l322729_6158c440e7_51
                                value_136 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_135, True)
                            value_134()
                        except _Thrown as value_133:
                            if value_133.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l322736_fc961d51af_136 = _Cell(value_133.value)
                            else:
                                raise
                    except BaseException as value_133:
                        value_132 = value_133
                    if not isinstance(value_132, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_132):
                                pass
                        except BaseException as value_133:
                            value_132 = value_133
                    if value_132 is not None:
                        raise value_132
                    value_138 = local_t2p_l322735_6d918eface_130._value if not local_t2p_l322735_6d918eface_130._state else local_t2p_l322735_6d918eface_130.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_138, True)
                else:
                    raise
        except BaseException as value_57:
            value_56 = value_57
        if not isinstance(value_56, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_56):
                    value_139 = local_t2p_l322729_6158c440e7_51
                    value_140 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_139, True)
            except BaseException as value_57:
                value_56 = value_57
        if value_56 is not None:
            raise value_56
        value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l322737_2405b6fa78_141 = value_141
        value_143 = local_t2p_l322737_2405b6fa78_141
        value_144 = 0.0
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_144,))
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_147 = value_146
        value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, "key", value_147, True)
        value_149 = local_t2p_l322737_2405b6fa78_141
        value_150 = local_t2p_l322721_a6293a9494_15
        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
        value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_149, "hooks", value_151, True)
        value_153 = local_t2p_l322737_2405b6fa78_141
        value_154 = local_t2p_l322722_f242c5a883_17
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_153, "keyedHooks", value_155, True)
        value_157 = local_t2p_l322737_2405b6fa78_141
        value_158 = local_t2p_l322723_2839115f5d_19
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_157, "props", value_159, True)
        value_161 = local_t2p_l322737_2405b6fa78_141
        value_162 = value_161
        raise _Return(value_162)
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_163)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_3834817____d72c0815cf = False
def fn_resource_0_mjs_t2p_fn_3834817____d72c0815cf(state, local_t2p_l323783_0fdfc5df9d_0, local_t2p_l323784_8d7544fcf5_1, local_t2p_l323785_fae917529a_2, local_t2p_l323786_e8138ad018_3, local_t2p_l323787_42f0b0a610_4, local_t2p_l323788_98527e1946_5, local_t2p_l323789_2231e2eaa5_6, local_t2p_l323790_d2dd895f44_7, local_t2p_l323791_cb58140b67_8, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_3834817____d72c0815cf"
    if not _by_value:
        local_t2p_l323783_0fdfc5df9d_0 = local_t2p_l323783_0fdfc5df9d_0._value if not local_t2p_l323783_0fdfc5df9d_0._state else local_t2p_l323783_0fdfc5df9d_0.get()
        local_t2p_l323784_8d7544fcf5_1 = local_t2p_l323784_8d7544fcf5_1._value if not local_t2p_l323784_8d7544fcf5_1._state else local_t2p_l323784_8d7544fcf5_1.get()
        local_t2p_l323785_fae917529a_2 = local_t2p_l323785_fae917529a_2._value if not local_t2p_l323785_fae917529a_2._state else local_t2p_l323785_fae917529a_2.get()
        local_t2p_l323790_d2dd895f44_7 = local_t2p_l323790_d2dd895f44_7._value if not local_t2p_l323790_d2dd895f44_7._state else local_t2p_l323790_d2dd895f44_7.get()
        local_t2p_l323791_cb58140b67_8 = local_t2p_l323791_cb58140b67_8._value if not local_t2p_l323791_cb58140b67_8._state else local_t2p_l323791_cb58140b67_8.get()
    global _linked_fn_resource_0_mjs_t2p_fn_3834817____d72c0815cf, unit_51fda80c043a, unit_7b3fe7ddb961, unit_85f56318c721, unit_978244ecfe9e, unit_9c1b629d12e9, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d64db348eb79, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_3834817____d72c0815cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_54 as unit_85f56318c721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4d as unit_d64db348eb79
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_3834817____d72c0815cf = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "reading", False, True)
        local_t2p_l323792_686a5806b5_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "active", True, True)
        local_t2p_l323793_a5112b435e_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "granted", False, True)
        local_t2p_l323794_13e53e24b0_14 = value_14
        value_16 = local_t2p_l323792_686a5806b5_10
        value_17 = local_t2p_l323791_cb58140b67_8
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "reading", True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_18, True)
        value_20 = local_t2p_l323784_8d7544fcf5_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = local_t2p_l323790_d2dd895f44_7
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l323790_d2dd895f44_7
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "sessions", True)
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l323792_686a5806b5_10
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_24, value_27, value_30], 3)
        local_t2p_l323795_163112b30f_31 = _Cell(value_31)
        value_33 = local_t2p_l323795_163112b30f_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_34, "installReadingAcknowledgements", True, True)
        value_36 = local_t2p_l323793_a5112b435e_12
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_37, True)
        value_39 = local_t2p_l323794_13e53e24b0_14
        value_40 = local_t2p_l323793_a5112b435e_12
        value_41 = _Cell(value_40)
        def value_42(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_85f56318c721.fn_resource_0_mjs_t2p_call_3834964____5296359273(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _Cell(value_43)
                return value_42(value_44)
            return _Function(unit_85f56318c721.fn_resource_0_mjs_t2p_call_3834964____5296359273, invoke, clone, state._function_code(unit_85f56318c721.fn_resource_0_mjs_t2p_call_3834964____5296359273), (state, capture0,))
        value_45 = value_42(value_41)
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "granted", 0.0, "()=>active!==void 0", False, True, value_45, True)
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_46, True)
        value_48 = local_t2p_l323790_d2dd895f44_7
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "remoteAccess", True)
        local_t2p_l323796_5b5a935c93_49 = value_49
        value_51 = local_t2p_l323796_5b5a935c93_49
        value_52 = "whenAccess"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l323797_f5d89b6509_54 = value_54
        value_56 = local_t2p_l323796_5b5a935c93_49
        value_57 = local_t2p_l323797_f5d89b6509_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l323798_79899b4f5e_58 = value_58
        value_60 = local_t2p_l323798_79899b4f5e_58
        value_61 = local_t2p_l323796_5b5a935c93_49
        value_62 = local_t2p_l323797_f5d89b6509_54
        value_63 = "sessionStatus/follow"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l323783_0fdfc5df9d_0
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l323785_fae917529a_2
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l323790_d2dd895f44_7
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l323792_686a5806b5_10
        value_73 = _Cell(value_72)
        value_74 = local_t2p_l323793_a5112b435e_12
        value_75 = _Cell(value_74)
        value_76 = local_t2p_l323794_13e53e24b0_14
        value_77 = _Cell(value_76)
        def value_78(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8):
                return unit_d64db348eb79.fn_resource_0_mjs_t2p_generator_3835035____97460fce9e(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_79 = capture0._value if not capture0._state else capture0.get()
                value_80 = _Cell(value_79)
                value_81 = capture1._value if not capture1._state else capture1.get()
                value_82 = _Cell(value_81)
                value_83 = capture2._value if not capture2._state else capture2.get()
                value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                value_85 = _Cell(value_84)
                value_86 = capture3._value if not capture3._state else capture3.get()
                value_87 = _Cell(value_86)
                value_88 = capture4._value if not capture4._state else capture4.get()
                value_89 = _Cell(value_88)
                value_90 = capture5._value if not capture5._state else capture5.get()
                value_91 = _Cell(value_90)
                return value_78(value_80, value_82, value_85, value_87, value_89, value_91)
            return _Function(unit_d64db348eb79.fn_resource_0_mjs_t2p_generator_3835035____97460fce9e, invoke, clone, state._function_code(unit_d64db348eb79.fn_resource_0_mjs_t2p_generator_3835035____97460fce9e), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_92 = value_78(value_67, value_69, value_71, value_73, value_75, value_77)
        value_93 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, "", "function*(){const token={};active=token;const current=()=>active===token;const control=new _deepseek_ai_dsh_api_gateway_client.RemoteSnapshotStream(ctx.remote.$stream({name:`Session reading state`,open:signal=>ctx.remote.sessionStatus.follow(signal),carrierFailed:()=>{reading.disconnected()},ended:()=>Object.assign(new Error(`Session reading state stream ended`),{code:CARRIER_LOST})}),{name:`Session reading state`,isSnapshot:frame=>frame.type===`baseline`,replace:frame=>{if(current())reading.replace(frame.items)},update:frame=>{if(current())reading.accept(frame.state)},failed:error=>{reading.disconnected();console.error(`[session-status] Reminders could not be synchronized. Reload the page to reconnect:`,error)}});control.start();yield async()=>{active=void 0;reading.disconnected();await control.dispose();if(!granted())reading.disconnected()}}", value_92, True)
        value_94 = _Cell(value_93)
        value_95 = _Vector([value_65, value_94], 2)
        local_t2p_l323799_dbafd3332c_95 = _Cell(value_95)
        value_97 = local_t2p_l323799_dbafd3332c_95
        value_98 = value_97
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_98, True)
        value_100 = value_99
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3981770____e178593e57 = False
def fn_resource_0_mjs_t2p_call_3981770____e178593e57(state, local_t2p_l331927_857fe6d729_0, local_t2p_l331928_1205370f68_1, local_t2p_l331929_ea7736258d_2, local_t2p_l331930_9ef1f5f046_3, local_t2p_l331931_d8778d86a8_4, local_t2p_l331932_19adeb70b8_5, local_t2p_l331933_9ed0f50b0c_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3981770____e178593e57"
    if not _by_value:
        local_t2p_l331927_857fe6d729_0 = local_t2p_l331927_857fe6d729_0._value if not local_t2p_l331927_857fe6d729_0._state else local_t2p_l331927_857fe6d729_0.get()
        local_t2p_l331928_1205370f68_1 = local_t2p_l331928_1205370f68_1._value if not local_t2p_l331928_1205370f68_1._state else local_t2p_l331928_1205370f68_1.get()
        local_t2p_l331929_ea7736258d_2 = local_t2p_l331929_ea7736258d_2._value if not local_t2p_l331929_ea7736258d_2._state else local_t2p_l331929_ea7736258d_2.get()
        local_t2p_l331930_9ef1f5f046_3 = local_t2p_l331930_9ef1f5f046_3._value if not local_t2p_l331930_9ef1f5f046_3._state else local_t2p_l331930_9ef1f5f046_3.get()
        local_t2p_l331931_d8778d86a8_4 = local_t2p_l331931_d8778d86a8_4._value if not local_t2p_l331931_d8778d86a8_4._state else local_t2p_l331931_d8778d86a8_4.get()
        local_t2p_l331933_9ed0f50b0c_6 = local_t2p_l331933_9ed0f50b0c_6._value if not local_t2p_l331933_9ed0f50b0c_6._state else local_t2p_l331933_9ed0f50b0c_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_3981770____e178593e57, unit_92b827fabbf0
    if not _linked_fn_resource_0_mjs_t2p_call_3981770____e178593e57:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_98 as unit_92b827fabbf0
        _linked_fn_resource_0_mjs_t2p_call_3981770____e178593e57 = True
    try:
        value_8 = local_t2p_l331927_857fe6d729_0
        value_9 = local_t2p_l331928_1205370f68_1
        value_10 = local_t2p_l331929_ea7736258d_2
        value_11 = local_t2p_l331933_9ed0f50b0c_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l331930_9ef1f5f046_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l331931_d8778d86a8_4
        value_16 = _Cell(value_15)
        value_17 = unit_92b827fabbf0.fn_resource_0_mjs_t2p_fn_3981770____c0d1b54286(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3986022____3d385b9bda = False
def fn_resource_0_mjs_t2p_call_3986022____3d385b9bda(state, local_t2p_l332660_d5c59e8a43_0, local_t2p_l332661_2c268ff073_1, local_t2p_l332662_9baa2c12ad_2, local_t2p_l332663_0bfeb5a457_3, local_t2p_l332664_606b6061c5_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3986022____3d385b9bda"
    if not _by_value:
        local_t2p_l332660_d5c59e8a43_0 = local_t2p_l332660_d5c59e8a43_0._value if not local_t2p_l332660_d5c59e8a43_0._state else local_t2p_l332660_d5c59e8a43_0.get()
        local_t2p_l332661_2c268ff073_1 = local_t2p_l332661_2c268ff073_1._value if not local_t2p_l332661_2c268ff073_1._state else local_t2p_l332661_2c268ff073_1.get()
        local_t2p_l332662_9baa2c12ad_2 = local_t2p_l332662_9baa2c12ad_2._value if not local_t2p_l332662_9baa2c12ad_2._state else local_t2p_l332662_9baa2c12ad_2.get()
        local_t2p_l332664_606b6061c5_4 = local_t2p_l332664_606b6061c5_4._value if not local_t2p_l332664_606b6061c5_4._state else local_t2p_l332664_606b6061c5_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_3986022____3d385b9bda, unit_1472a30accd5, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_3986022____3d385b9bda:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_15 as unit_1472a30accd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_3986022____3d385b9bda = True
    try:
        value_6 = local_t2p_l332660_d5c59e8a43_0
        value_7 = local_t2p_l332664_606b6061c5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l332661_2c268ff073_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l332662_9baa2c12ad_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l332664_606b6061c5_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_1472a30accd5.fn_resource_0_mjs_t2p_fn_3986022____9dd07d6f39(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_3960000____a92a2d8a94 = False
def fn_resource_0_mjs_t2p_call_3960000____a92a2d8a94(state, local_t2p_l340674_cb5cc37b7a_0, local_t2p_l340675_81b7e9467b_1, local_t2p_l340676_45c71d288b_2, local_t2p_l340677_ac02487a5e_3, local_t2p_l340678_de81918852_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_3960000____a92a2d8a94"
    if not _by_value:
        local_t2p_l340674_cb5cc37b7a_0 = local_t2p_l340674_cb5cc37b7a_0._value if not local_t2p_l340674_cb5cc37b7a_0._state else local_t2p_l340674_cb5cc37b7a_0.get()
        local_t2p_l340675_81b7e9467b_1 = local_t2p_l340675_81b7e9467b_1._value if not local_t2p_l340675_81b7e9467b_1._state else local_t2p_l340675_81b7e9467b_1.get()
        local_t2p_l340676_45c71d288b_2 = local_t2p_l340676_45c71d288b_2._value if not local_t2p_l340676_45c71d288b_2._state else local_t2p_l340676_45c71d288b_2.get()
        local_t2p_l340678_de81918852_4 = local_t2p_l340678_de81918852_4._value if not local_t2p_l340678_de81918852_4._state else local_t2p_l340678_de81918852_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_3960000____a92a2d8a94, unit_51fda80c043a, unit_7e039de3f9e5
    if not _linked_fn_resource_0_mjs_t2p_call_3960000____a92a2d8a94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7a as unit_7e039de3f9e5
        _linked_fn_resource_0_mjs_t2p_call_3960000____a92a2d8a94 = True
    try:
        value_6 = local_t2p_l340674_cb5cc37b7a_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l340678_de81918852_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l340675_81b7e9467b_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l340676_45c71d288b_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l340678_de81918852_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_7e039de3f9e5.fn_resource_0_mjs_t2p_fn_3960000____6feae2baaf(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_3979032____5863fc0ac2 = False
def fn_resource_0_mjs_t2p_fn_3979032____5863fc0ac2(state, local_t2p_l341310_32f79f06a6_0, local_t2p_l341311_6b54bb58eb_1, local_t2p_l341312_3131450c0c_2, local_t2p_l341313_4072bcf06f_3, local_t2p_l341314_ef1a491039_4, local_t2p_l341315_31de8951c8_5, local_t2p_l341316_db85ee4db4_6, local_t2p_l341317_c65ef24a04_7, local_t2p_l341318_56b7faa1c7_8, local_t2p_l341319_f38d606802_9, local_t2p_l341320_b664967349_10, local_t2p_l341321_baa4bf4e39_11, local_t2p_l341322_f95756bf43_12, local_t2p_l341323_c6f2c6662a_13, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_3979032____5863fc0ac2"
    if not _by_value:
        local_t2p_l341310_32f79f06a6_0 = local_t2p_l341310_32f79f06a6_0._value if not local_t2p_l341310_32f79f06a6_0._state else local_t2p_l341310_32f79f06a6_0.get()
        local_t2p_l341311_6b54bb58eb_1 = local_t2p_l341311_6b54bb58eb_1._value if not local_t2p_l341311_6b54bb58eb_1._state else local_t2p_l341311_6b54bb58eb_1.get()
        local_t2p_l341312_3131450c0c_2 = local_t2p_l341312_3131450c0c_2._value if not local_t2p_l341312_3131450c0c_2._state else local_t2p_l341312_3131450c0c_2.get()
        local_t2p_l341313_4072bcf06f_3 = local_t2p_l341313_4072bcf06f_3._value if not local_t2p_l341313_4072bcf06f_3._state else local_t2p_l341313_4072bcf06f_3.get()
        local_t2p_l341314_ef1a491039_4 = local_t2p_l341314_ef1a491039_4._value if not local_t2p_l341314_ef1a491039_4._state else local_t2p_l341314_ef1a491039_4.get()
        local_t2p_l341315_31de8951c8_5 = local_t2p_l341315_31de8951c8_5._value if not local_t2p_l341315_31de8951c8_5._state else local_t2p_l341315_31de8951c8_5.get()
        local_t2p_l341316_db85ee4db4_6 = local_t2p_l341316_db85ee4db4_6._value if not local_t2p_l341316_db85ee4db4_6._state else local_t2p_l341316_db85ee4db4_6.get()
        local_t2p_l341317_c65ef24a04_7 = local_t2p_l341317_c65ef24a04_7._value if not local_t2p_l341317_c65ef24a04_7._state else local_t2p_l341317_c65ef24a04_7.get()
        local_t2p_l341318_56b7faa1c7_8 = local_t2p_l341318_56b7faa1c7_8._value if not local_t2p_l341318_56b7faa1c7_8._state else local_t2p_l341318_56b7faa1c7_8.get()
        local_t2p_l341319_f38d606802_9 = local_t2p_l341319_f38d606802_9._value if not local_t2p_l341319_f38d606802_9._state else local_t2p_l341319_f38d606802_9.get()
        local_t2p_l341320_b664967349_10 = local_t2p_l341320_b664967349_10._value if not local_t2p_l341320_b664967349_10._state else local_t2p_l341320_b664967349_10.get()
    global _linked_fn_resource_0_mjs_t2p_fn_3979032____5863fc0ac2, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a99d36a5bed2, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_3979032____5863fc0ac2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c1 as unit_a99d36a5bed2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_3979032____5863fc0ac2 = True
    try:
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tab", False, True)
        local_t2p_l341324_b5b5c0cbca_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pane", False, True)
        local_t2p_l341325_a396a4c5e5_17 = value_17
        value_19 = local_t2p_l341324_b5b5c0cbca_15
        value_20 = local_t2p_l341319_f38d606802_9
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        local_t2p_l341326_a7d8c1e1ef_21 = value_21
        value_23 = local_t2p_l341326_a7d8c1e1ef_21
        value_24 = value_23.tag
        value_25 = value_24 == 0
        value_26 = value_25
        if not value_25:
            value_27 = local_t2p_l341326_a7d8c1e1ef_21
            value_28 = value_27.tag
            value_29 = value_28 == 1
            value_26 = value_29
        if value_26:
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_30 = value_31
        else:
            value_32 = local_t2p_l341326_a7d8c1e1ef_21
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "tabs", True)
            value_34 = local_t2p_l341312_3131450c0c_2
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_33, value_35, True)
            value_30 = value_36
        value_37 = value_30
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_37, True)
        value_39 = local_t2p_l341319_f38d606802_9
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
        value_41 = 0.0
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_44 = value_43
        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_44, True)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
        local_t2p_l341327_f74150d51f_47 = _Cell(value_47)
        while True:
            value_49 = True
            if not value_49:
                break
            try:
                value_50 = local_t2p_l341327_f74150d51f_47._value if not local_t2p_l341327_f74150d51f_47._state else local_t2p_l341327_f74150d51f_47.get()
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
                value_52 = not (value_51)
                if value_52:
                    def value_53():
                        nonlocal local_t2p_l341310_32f79f06a6_0, local_t2p_l341311_6b54bb58eb_1, local_t2p_l341312_3131450c0c_2, local_t2p_l341313_4072bcf06f_3, local_t2p_l341314_ef1a491039_4, local_t2p_l341315_31de8951c8_5, local_t2p_l341316_db85ee4db4_6, local_t2p_l341317_c65ef24a04_7, local_t2p_l341318_56b7faa1c7_8, local_t2p_l341319_f38d606802_9, local_t2p_l341320_b664967349_10
                        value_54 = local_t2p_l341324_b5b5c0cbca_15
                        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
                        value_56 = 0.0
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_59 = value_58
                        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_55, value_59, True)
                        value_61 = value_60
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                        local_t2p_l341327_f74150d51f_47._value = value_62
                        local_t2p_l341327_f74150d51f_47._state = 0
                    value_53()
                else:
                    def value_63():
                        nonlocal local_t2p_l341310_32f79f06a6_0, local_t2p_l341311_6b54bb58eb_1, local_t2p_l341312_3131450c0c_2, local_t2p_l341313_4072bcf06f_3, local_t2p_l341314_ef1a491039_4, local_t2p_l341315_31de8951c8_5, local_t2p_l341316_db85ee4db4_6, local_t2p_l341317_c65ef24a04_7, local_t2p_l341318_56b7faa1c7_8, local_t2p_l341319_f38d606802_9, local_t2p_l341320_b664967349_10
                        raise _Break()
                    value_63()
                value_64 = local_t2p_l341327_f74150d51f_47._value if not local_t2p_l341327_f74150d51f_47._state else local_t2p_l341327_f74150d51f_47.get()
                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
                value_66 = not (value_65)
                if value_66:
                    def value_67():
                        nonlocal local_t2p_l341310_32f79f06a6_0, local_t2p_l341311_6b54bb58eb_1, local_t2p_l341312_3131450c0c_2, local_t2p_l341313_4072bcf06f_3, local_t2p_l341314_ef1a491039_4, local_t2p_l341315_31de8951c8_5, local_t2p_l341316_db85ee4db4_6, local_t2p_l341317_c65ef24a04_7, local_t2p_l341318_56b7faa1c7_8, local_t2p_l341319_f38d606802_9, local_t2p_l341320_b664967349_10
                        value_68 = local_t2p_l341320_b664967349_10
                        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
                        value_70 = 0.0
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_73 = value_72
                        value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_69, value_73, True)
                        value_75 = value_74
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                        local_t2p_l341327_f74150d51f_47._value = value_76
                        local_t2p_l341327_f74150d51f_47._state = 0
                    value_67()
                else:
                    def value_77():
                        nonlocal local_t2p_l341310_32f79f06a6_0, local_t2p_l341311_6b54bb58eb_1, local_t2p_l341312_3131450c0c_2, local_t2p_l341313_4072bcf06f_3, local_t2p_l341314_ef1a491039_4, local_t2p_l341315_31de8951c8_5, local_t2p_l341316_db85ee4db4_6, local_t2p_l341317_c65ef24a04_7, local_t2p_l341318_56b7faa1c7_8, local_t2p_l341319_f38d606802_9, local_t2p_l341320_b664967349_10
                        raise _Break()
                    value_77()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_78 = local_t2p_l341327_f74150d51f_47._value if not local_t2p_l341327_f74150d51f_47._state else local_t2p_l341327_f74150d51f_47.get()
        value_79 = value_78
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
        if value_80:
            value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_82 = "sidebarRight: tab \""
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
            value_84 = local_t2p_l341312_3131450c0c_2
            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
            value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_85, True)
            value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_83, value_86, True)
            value_88 = "\" is not committed in session \""
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
            value_90 = local_t2p_l341311_6b54bb58eb_1
            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_91, True)
            value_93 = "\""
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
            value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_92, value_94, True)
            value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_89, value_95, True)
            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_87, value_96, True)
            value_98 = _Cell(value_97)
            value_99 = _Vector([value_98], 1)
            local_t2p_l341328_25cb9ccb47_99 = _Cell(value_99)
            value_101 = local_t2p_l341328_25cb9ccb47_99
            value_102 = value_101
            value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_81, value_102, True)
            raise _Thrown("_exception_e18b50ad06c684", value_103, True)
        else:
            pass
        value_104 = local_t2p_l341325_a396a4c5e5_17
        value_105 = 0.0
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_105,))
        value_107 = local_t2p_l341310_32f79f06a6_0
        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "findTabPane", True)
        value_110 = value_109
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_112 = local_t2p_l341319_f38d606802_9
        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
        value_114 = _Cell(value_113)
        value_115 = local_t2p_l341312_3131450c0c_2
        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
        value_117 = _Cell(value_116)
        value_118 = _Vector([value_114, value_117], 2)
        local_t2p_l341329_6092c4442b_118 = _Cell(value_118)
        value_120 = local_t2p_l341329_6092c4442b_118
        value_121 = value_120
        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_110, value_111, value_121, "", False, True)
        value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_122, True)
        value_124 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l341330_936d8edfe3_124 = value_124
        value_126 = local_t2p_l341330_936d8edfe3_124
        value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l341331_0b62b63ac6_127 = value_127
        value_129 = local_t2p_l341331_0b62b63ac6_127
        value_130 = local_t2p_l341319_f38d606802_9
        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "expanded", True)
        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_129, "expanded", value_132, True)
        value_134 = local_t2p_l341331_0b62b63ac6_127
        value_135 = local_t2p_l341314_ef1a491039_4
        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135, True)
        value_137 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, "fullscreen", value_136, True)
        value_138 = local_t2p_l341331_0b62b63ac6_127
        value_139 = value_138
        value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_126, "sidebar", value_139, True)
        value_141 = local_t2p_l341330_936d8edfe3_124
        value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l341332_aa6e3d9568_142 = value_142
        value_144 = local_t2p_l341332_aa6e3d9568_142
        value_145 = local_t2p_l341325_a396a4c5e5_17
        value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
        value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_146, "id", True)
        value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_144, "id", value_147, True)
        value_149 = local_t2p_l341332_aa6e3d9568_142
        value_150 = local_t2p_l341325_a396a4c5e5_17
        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "host", True)
        value_153 = "float"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_152, value_154, True)
        value_156 = value_155
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_149, "isFloating", value_157, True)
        value_159 = local_t2p_l341332_aa6e3d9568_142
        value_160 = value_159
        value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_141, "panel", value_160, True)
        value_162 = local_t2p_l341330_936d8edfe3_124
        value_163 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l341333_4a29dde064_163 = value_163
        value_165 = local_t2p_l341333_4a29dde064_163
        value_166 = local_t2p_l341324_b5b5c0cbca_15
        value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166, True)
        value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_165, value_167, True)
        value_169 = local_t2p_l341333_4a29dde064_163
        value_170 = local_t2p_l341315_31de8951c8_5
        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
        local_t2p_l341334_f56e4b680e_171 = value_171
        value_173 = local_t2p_l341334_f56e4b680e_171
        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_173, True)
        if value_174:
            def value_176():
                nonlocal local_t2p_l341310_32f79f06a6_0, local_t2p_l341311_6b54bb58eb_1, local_t2p_l341312_3131450c0c_2, local_t2p_l341313_4072bcf06f_3, local_t2p_l341314_ef1a491039_4, local_t2p_l341315_31de8951c8_5, local_t2p_l341316_db85ee4db4_6, local_t2p_l341317_c65ef24a04_7, local_t2p_l341318_56b7faa1c7_8, local_t2p_l341319_f38d606802_9, local_t2p_l341320_b664967349_10
                value_177 = local_t2p_l341325_a396a4c5e5_17
                value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
                value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "host", True)
                value_180 = "float"
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                value_182 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_179, value_181, True)
                value_183 = value_182
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
                local_t2p_l341335_385e164181_184 = value_184
                value_186 = local_t2p_l341335_385e164181_184
                value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_186, True)
                if value_187:
                    value_189 = local_t2p_l341335_385e164181_184
                    value_188 = value_189
                else:
                    value_190 = local_t2p_l341319_f38d606802_9
                    value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190, True)
                    value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_191, "expanded", True)
                    local_t2p_l341336_fa108fa387_192 = value_192
                    value_194 = local_t2p_l341336_fa108fa387_192
                    value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
                    if value_195:
                        value_197 = local_t2p_l341313_4072bcf06f_3
                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197, True)
                        local_t2p_l341337_638b6c0512_198 = value_198
                        value_200 = local_t2p_l341337_638b6c0512_198
                        value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_200, True)
                        if value_201:
                            value_203 = local_t2p_l341337_638b6c0512_198
                            value_202 = value_203
                        else:
                            value_204 = local_t2p_l341325_a396a4c5e5_17
                            value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204, True)
                            value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_205, "activeTabId", True)
                            value_207 = local_t2p_l341312_3131450c0c_2
                            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207, True)
                            value_209 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_206, value_208, True)
                            value_210 = value_209
                            value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_210,))
                            value_202 = value_211
                        value_212 = value_202
                        value_196 = value_212
                    else:
                        value_213 = local_t2p_l341336_fa108fa387_192
                        value_196 = value_213
                    value_214 = value_196
                    value_188 = value_214
                value_215 = value_188
                return value_215
            value_216 = value_176()
            value_175 = value_216
        else:
            value_217 = local_t2p_l341334_f56e4b680e_171
            value_175 = value_217
        value_218 = value_175
        value_219 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_169, "visible", value_218, True)
        value_220 = local_t2p_l341333_4a29dde064_163
        value_221 = local_t2p_l341320_b664967349_10
        value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221, True)
        value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_220, "navigation", value_222, True)
        value_224 = local_t2p_l341333_4a29dde064_163
        value_225 = local_t2p_l341316_db85ee4db4_6
        value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225, True)
        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, "signal", value_226, True)
        value_228 = local_t2p_l341333_4a29dde064_163
        value_229 = local_t2p_l341317_c65ef24a04_7
        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
        value_231 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, "actions", value_230, True)
        value_232 = local_t2p_l341333_4a29dde064_163
        value_233 = local_t2p_l341318_56b7faa1c7_8
        value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233, True)
        local_t2p_l341338_de487ad1ab_234 = value_234
        value_236 = local_t2p_l341338_de487ad1ab_234
        value_237 = "find"
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
        value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_236, value_238, True)
        local_t2p_l341339_44b3a68331_239 = value_239
        value_241 = local_t2p_l341338_de487ad1ab_234
        value_242 = local_t2p_l341339_44b3a68331_239
        value_243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_241, value_242, True)
        local_t2p_l341340_2f77d13d27_243 = value_243
        value_245 = local_t2p_l341340_2f77d13d27_243
        value_246 = local_t2p_l341338_de487ad1ab_234
        value_247 = local_t2p_l341339_44b3a68331_239
        def value_248():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3979557____d34073a3c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_248()
            return _Function(unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3979557____d34073a3c1, invoke, clone, state._function_code(unit_a99d36a5bed2.fn_resource_0_mjs_t2p_call_3979557____d34073a3c1), (state, ))
        value_249 = value_248()
        value_250 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "row=>row.id===`page.refresh`", False, True, value_249, True)
        value_251 = _Cell(value_250)
        value_252 = _Vector([value_251], 1)
        local_t2p_l341341_24540ffece_252 = _Cell(value_252)
        value_254 = local_t2p_l341341_24540ffece_252
        value_255 = value_254
        value_256 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_245, value_246, value_247, value_255, True)
        value_257 = value_256
        value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_232, "refreshShortcut", value_257, True)
        value_259 = local_t2p_l341333_4a29dde064_163
        value_260 = value_259
        value_261 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_162, "tab", value_260, True)
        value_262 = local_t2p_l341330_936d8edfe3_124
        value_263 = value_262
        raise _Return(value_263)
        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_264)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_4032412____003556b3ff = False
def fn_resource_0_mjs_t2p_fn_4032412____003556b3ff(state, local_t2p_l343114_ddb911524b_0, local_t2p_l343115_3e0c8bccba_1, local_t2p_l343116_a87e90211d_2, local_t2p_l343117_86eb5f0314_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_4032412____003556b3ff"
    if not _by_value:
        local_t2p_l343114_ddb911524b_0 = local_t2p_l343114_ddb911524b_0._value if not local_t2p_l343114_ddb911524b_0._state else local_t2p_l343114_ddb911524b_0.get()
    global _linked_fn_resource_0_mjs_t2p_fn_4032412____003556b3ff, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_4032412____003556b3ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_4032412____003556b3ff = True
    try:
        value_5 = local_t2p_l343114_ddb911524b_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        local_t2p_l343118_c8402113eb_6 = value_6
        value_8 = local_t2p_l343118_c8402113eb_6
        value_9 = "load"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l343119_172da8ffaf_11 = value_11
        value_13 = local_t2p_l343118_c8402113eb_6
        value_14 = local_t2p_l343119_172da8ffaf_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l343120_65654e0437_15 = value_15
        value_17 = local_t2p_l343120_65654e0437_15
        value_18 = local_t2p_l343118_c8402113eb_6
        value_19 = local_t2p_l343119_172da8ffaf_11
        value_20 = _Vector([], 0)
        local_t2p_l343121_c36c2285b6_20 = _Cell(value_20)
        value_22 = local_t2p_l343121_c36c2285b6_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_4031430_4031481_4307299097 = False
def fn_resource_0_mjs_t2p_async_4031430_4031481_4307299097(state, local_t2p_l347358_e1caa72ef6_0, local_t2p_l347359_63a7bffc42_1, local_t2p_l347360_4b00485952_2, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_4031430_4031481_4307299097"
    if not _by_value:
        local_t2p_l347358_e1caa72ef6_0 = local_t2p_l347358_e1caa72ef6_0._value if not local_t2p_l347358_e1caa72ef6_0._state else local_t2p_l347358_e1caa72ef6_0.get()
        local_t2p_l347359_63a7bffc42_1 = local_t2p_l347359_63a7bffc42_1._value if not local_t2p_l347359_63a7bffc42_1._state else local_t2p_l347359_63a7bffc42_1.get()
        local_t2p_l347360_4b00485952_2 = local_t2p_l347360_4b00485952_2._value if not local_t2p_l347360_4b00485952_2._state else local_t2p_l347360_4b00485952_2.get()
    global _linked_fn_resource_0_mjs_t2p_async_4031430_4031481_4307299097, unit_740e80ea0cc3, unit_a28d0c353178, unit_a3f5c78ce292, unit_bcf58d8c5deb
    if not _linked_fn_resource_0_mjs_t2p_async_4031430_4031481_4307299097:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3f as unit_740e80ea0cc3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a4 as unit_bcf58d8c5deb
        _linked_fn_resource_0_mjs_t2p_async_4031430_4031481_4307299097 = True
    try:
        value_4 = local_t2p_l347360_4b00485952_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l347360_4b00485952_2
            value_8 = local_t2p_l347358_e1caa72ef6_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l347359_63a7bffc42_1
            value_11 = _Cell(value_10)
            def value_12(capture0, capture1):
                def invoke(argument2):
                    return unit_740e80ea0cc3.fn_resource_0_mjs_t2p_async_4031430_4031507_9537f32b76(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_13 = capture0._value if not capture0._state else capture0.get()
                    value_14 = _Cell(value_13)
                    value_15 = capture1._value if not capture1._state else capture1.get()
                    value_16 = _Cell(value_15)
                    return value_12(value_14, value_16)
                return _Function(unit_740e80ea0cc3.fn_resource_0_mjs_t2p_async_4031430_4031507_9537f32b76, invoke, clone, state._function_code(unit_740e80ea0cc3.fn_resource_0_mjs_t2p_async_4031430_4031507_9537f32b76), (state, capture0, capture1,))
            value_17 = value_12(value_9, value_11)
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_17, True)
        else:
            value_19 = local_t2p_l347360_4b00485952_2
            value_20 = local_t2p_l347358_e1caa72ef6_0
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l347359_63a7bffc42_1
            value_23 = _Cell(value_22)
            def value_24(capture0, capture1):
                def invoke(argument2):
                    return unit_bcf58d8c5deb.fn_resource_0_mjs_t2p_async_4031430_4031552_55189aa647(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_25 = capture0._value if not capture0._state else capture0.get()
                    value_26 = _Cell(value_25)
                    value_27 = capture1._value if not capture1._state else capture1.get()
                    value_28 = _Cell(value_27)
                    return value_24(value_26, value_28)
                return _Function(unit_bcf58d8c5deb.fn_resource_0_mjs_t2p_async_4031430_4031552_55189aa647, invoke, clone, state._function_code(unit_bcf58d8c5deb.fn_resource_0_mjs_t2p_async_4031430_4031552_55189aa647), (state, capture0, capture1,))
            value_29 = value_24(value_21, value_23)
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_29, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_4083795____410f2ab7b5 = False
def fn_resource_0_mjs_t2p_fn_4083795____410f2ab7b5(state, local_t2p_l352611_ac65e82957_0, local_t2p_l352612_5c24ac8398_1, local_t2p_l352613_d27fbc77ac_2, local_t2p_l352614_0aa36bfa1e_3, local_t2p_l352615_d25cd4b9a8_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_4083795____410f2ab7b5"
    if not _by_value:
        local_t2p_l352611_ac65e82957_0 = local_t2p_l352611_ac65e82957_0._value if not local_t2p_l352611_ac65e82957_0._state else local_t2p_l352611_ac65e82957_0.get()
        local_t2p_l352615_d25cd4b9a8_4 = local_t2p_l352615_d25cd4b9a8_4._value if not local_t2p_l352615_d25cd4b9a8_4._state else local_t2p_l352615_d25cd4b9a8_4.get()
    global _linked_fn_resource_0_mjs_t2p_fn_4083795____410f2ab7b5, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_4083795____410f2ab7b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_4083795____410f2ab7b5 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "failures", False, True)
        local_t2p_l352616_5666ad66ad_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", False, True)
        local_t2p_l352617_5453b6cf7e_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "trimmed", False, True)
        local_t2p_l352618_c812d13330_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", False, True)
        local_t2p_l352619_a33d8f44a9_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "contextWindow", False, True)
        local_t2p_l352620_8dca4cc71f_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maxTokens", False, True)
        local_t2p_l352621_82958afa8a_16 = value_16
        value_18 = local_t2p_l352616_5666ad66ad_6
        value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_20 = _Vector([], 0)
        local_t2p_l352622_4c86b60b51_20 = _Cell(value_20)
        value_22 = local_t2p_l352622_4c86b60b51_20
        value_23 = value_22
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_19, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_24, True)
        value_26 = local_t2p_l352617_5453b6cf7e_8
        value_27 = local_t2p_l352615_d25cd4b9a8_4
        value_28 = "id"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_27, value_29, True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_30, True)
        value_32 = local_t2p_l352618_c812d13330_10
        value_33 = local_t2p_l352617_5453b6cf7e_8
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_34, True)
        value_36 = value_35
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = "string"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_37, value_39, True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_45 = local_t2p_l352617_5453b6cf7e_8
            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
            local_t2p_l352623_5037167ad0_46 = value_46
            value_48 = local_t2p_l352623_5037167ad0_46
            value_49 = "trim"
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
            local_t2p_l352624_ebd380f256_51 = value_51
            value_53 = local_t2p_l352623_5037167ad0_46
            value_54 = local_t2p_l352624_ebd380f256_51
            value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
            local_t2p_l352625_c881bbd00e_55 = value_55
            value_57 = local_t2p_l352625_c881bbd00e_55
            value_58 = local_t2p_l352623_5037167ad0_46
            value_59 = local_t2p_l352624_ebd380f256_51
            value_60 = _Vector([], 0)
            local_t2p_l352626_023eda6611_60 = _Cell(value_60)
            value_62 = local_t2p_l352626_023eda6611_60
            value_63 = value_62
            value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_63, True)
            value_65 = value_64
            value_44 = value_65
        else:
            value_66 = ""
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
            value_44 = value_67
        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_44, True)
        value_69 = local_t2p_l352618_c812d13330_10
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "length", True)
        value_72 = 0.0
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_72,))
        value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_71, value_73, True)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
        if value_77:
            value_78 = local_t2p_l352616_5666ad66ad_6
            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
            local_t2p_l352627_a2984dee10_79 = value_79
            value_81 = local_t2p_l352627_a2984dee10_79
            value_82 = "set"
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
            value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_81, value_83, True)
            local_t2p_l352628_622360d67f_84 = value_84
            value_86 = local_t2p_l352627_a2984dee10_79
            value_87 = local_t2p_l352628_622360d67f_84
            value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_86, value_87, True)
            local_t2p_l352629_1dd0b79b2b_88 = value_88
            value_90 = local_t2p_l352629_1dd0b79b2b_88
            value_91 = local_t2p_l352627_a2984dee10_79
            value_92 = local_t2p_l352628_622360d67f_84
            value_93 = "id"
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
            value_95 = _Cell(value_94)
            value_96 = "modelIdRequired"
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
            value_98 = _Cell(value_97)
            value_99 = _Vector([value_95, value_98], 2)
            local_t2p_l352630_08ff5c7358_99 = _Cell(value_99)
            value_101 = local_t2p_l352630_08ff5c7358_99
            value_102 = value_101
            value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_90, value_91, value_92, value_102, True)
            value_104 = value_103
        else:
            value_105 = local_t2p_l352611_ac65e82957_0
            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
            local_t2p_l352631_be951f6724_106 = value_106
            value_108 = local_t2p_l352631_be951f6724_106
            value_109 = "has"
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
            value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_108, value_110, True)
            local_t2p_l352632_8b1a4d9293_111 = value_111
            value_113 = local_t2p_l352631_be951f6724_106
            value_114 = local_t2p_l352632_8b1a4d9293_111
            value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_113, value_114, True)
            local_t2p_l352633_387fc6bd63_115 = value_115
            value_117 = local_t2p_l352633_387fc6bd63_115
            value_118 = local_t2p_l352631_be951f6724_106
            value_119 = local_t2p_l352632_8b1a4d9293_111
            value_120 = local_t2p_l352618_c812d13330_10
            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
            value_122 = _Cell(value_121)
            value_123 = _Vector([value_122], 1)
            local_t2p_l352634_f12a077a6b_123 = _Cell(value_123)
            value_125 = local_t2p_l352634_f12a077a6b_123
            value_126 = value_125
            value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_117, value_118, value_119, value_126, True)
            value_128 = value_127
            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_128, True)
            if value_129:
                value_130 = local_t2p_l352616_5666ad66ad_6
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
                local_t2p_l352635_ed57edcd03_131 = value_131
                value_133 = local_t2p_l352635_ed57edcd03_131
                value_134 = "set"
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_133, value_135, True)
                local_t2p_l352636_802174a228_136 = value_136
                value_138 = local_t2p_l352635_ed57edcd03_131
                value_139 = local_t2p_l352636_802174a228_136
                value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_139, True)
                local_t2p_l352637_0a77a894ff_140 = value_140
                value_142 = local_t2p_l352637_0a77a894ff_140
                value_143 = local_t2p_l352635_ed57edcd03_131
                value_144 = local_t2p_l352636_802174a228_136
                value_145 = "id"
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                value_147 = _Cell(value_146)
                value_148 = "modelIdDuplicate"
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                value_150 = _Cell(value_149)
                value_151 = _Vector([value_147, value_150], 2)
                local_t2p_l352638_4bfa623c4c_151 = _Cell(value_151)
                value_153 = local_t2p_l352638_4bfa623c4c_151
                value_154 = value_153
                value_155 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_142, value_143, value_144, value_154, True)
                value_156 = value_155
            else:
                value_157 = local_t2p_l352611_ac65e82957_0
                value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
                local_t2p_l352639_cbeb016230_158 = value_158
                value_160 = local_t2p_l352639_cbeb016230_158
                value_161 = "add"
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_160, value_162, True)
                local_t2p_l352640_0d7ac247d9_163 = value_163
                value_165 = local_t2p_l352639_cbeb016230_158
                value_166 = local_t2p_l352640_0d7ac247d9_163
                value_167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_165, value_166, True)
                local_t2p_l352641_b7765152d8_167 = value_167
                value_169 = local_t2p_l352641_b7765152d8_167
                value_170 = local_t2p_l352639_cbeb016230_158
                value_171 = local_t2p_l352640_0d7ac247d9_163
                value_172 = local_t2p_l352618_c812d13330_10
                value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172, True)
                value_174 = _Cell(value_173)
                value_175 = _Vector([value_174], 1)
                local_t2p_l352642_0861315aeb_175 = _Cell(value_175)
                value_177 = local_t2p_l352642_0861315aeb_175
                value_178 = value_177
                value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_169, value_170, value_171, value_178, True)
                value_180 = value_179
        value_181 = local_t2p_l352619_a33d8f44a9_12
        value_182 = local_t2p_l352615_d25cd4b9a8_4
        value_183 = "name"
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
        value_185 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_182, value_184, True)
        value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_185, True)
        value_187 = local_t2p_l352619_a33d8f44a9_12
        value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187, True)
        value_189 = 0.0
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_189,))
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_192 = value_191
        value_193 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_188, value_192, True)
        value_194 = not (value_193)
        value_195 = value_194
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_195,))
        local_t2p_l352643_6e044d7ce2_196 = value_196
        value_198 = local_t2p_l352643_6e044d7ce2_196
        value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_198, True)
        if value_199:
            value_201 = local_t2p_l352619_a33d8f44a9_12
            value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201, True)
            value_203 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_202, True)
            value_204 = value_203
            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
            value_206 = "string"
            value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
            value_208 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_205, value_207, True)
            value_209 = not (value_208)
            value_210 = value_209
            value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_210,))
            local_t2p_l352644_26bf3a3b1c_211 = value_211
            value_213 = local_t2p_l352644_26bf3a3b1c_211
            value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_213, True)
            if value_214:
                value_216 = local_t2p_l352644_26bf3a3b1c_211
                value_215 = value_216
            else:
                value_217 = local_t2p_l352619_a33d8f44a9_12
                value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_217, True)
                value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_218, "length", True)
                value_220 = 0.0
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_220,))
                value_222 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_219, value_221, True)
                value_223 = value_222
                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_223,))
                value_215 = value_224
            value_225 = value_215
            value_200 = value_225
        else:
            value_226 = local_t2p_l352643_6e044d7ce2_196
            value_200 = value_226
        value_227 = value_200
        value_228 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_227, True)
        if value_228:
            value_229 = local_t2p_l352616_5666ad66ad_6
            value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
            local_t2p_l352645_155a17ebc4_230 = value_230
            value_232 = local_t2p_l352645_155a17ebc4_230
            value_233 = "set"
            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
            value_235 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_232, value_234, True)
            local_t2p_l352646_b22472c774_235 = value_235
            value_237 = local_t2p_l352645_155a17ebc4_230
            value_238 = local_t2p_l352646_b22472c774_235
            value_239 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_237, value_238, True)
            local_t2p_l352647_0ae077c01c_239 = value_239
            value_241 = local_t2p_l352647_0ae077c01c_239
            value_242 = local_t2p_l352645_155a17ebc4_230
            value_243 = local_t2p_l352646_b22472c774_235
            value_244 = "name"
            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
            value_246 = _Cell(value_245)
            value_247 = "modelNameInvalid"
            value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
            value_249 = _Cell(value_248)
            value_250 = _Vector([value_246, value_249], 2)
            local_t2p_l352648_7349d9c62f_250 = _Cell(value_250)
            value_252 = local_t2p_l352648_7349d9c62f_250
            value_253 = value_252
            value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_241, value_242, value_243, value_253, True)
            value_255 = value_254
        else:
            pass
        value_256 = local_t2p_l352620_8dca4cc71f_14
        value_257 = local_t2p_l352615_d25cd4b9a8_4
        value_258 = "contextWindow"
        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
        value_260 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_257, value_259, True)
        value_261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_256, value_260, True)
        value_262 = local_t2p_l352620_8dca4cc71f_14
        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262, True)
        value_264 = 0.0
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_264,))
        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_267 = value_266
        value_268 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_263, value_267, True)
        value_269 = not (value_268)
        value_270 = value_269
        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
        local_t2p_l352649_f1604057f6_271 = value_271
        value_273 = local_t2p_l352649_f1604057f6_271
        value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_273, True)
        if value_274:
            value_276 = local_t2p_l352620_8dca4cc71f_14
            value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276, True)
            value_278 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_277, True)
            value_279 = value_278
            value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
            value_281 = "number"
            value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
            value_283 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_280, value_282, True)
            value_284 = not (value_283)
            value_285 = value_284
            value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_285,))
            local_t2p_l352650_e77114dc1d_286 = _Cell(value_286)
            while True:
                value_288 = True
                if not value_288:
                    break
                try:
                    value_289 = local_t2p_l352650_e77114dc1d_286._value if not local_t2p_l352650_e77114dc1d_286._state else local_t2p_l352650_e77114dc1d_286.get()
                    value_290 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_289, True)
                    value_291 = not (value_290)
                    if value_291:
                        value_292 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                        local_t2p_l352651_e552504bcf_292 = value_292
                        value_294 = local_t2p_l352651_e552504bcf_292
                        value_295 = "isInteger"
                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                        value_297 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_294, value_296, True)
                        local_t2p_l352652_cd33b74123_297 = value_297
                        value_299 = local_t2p_l352651_e552504bcf_292
                        value_300 = local_t2p_l352652_cd33b74123_297
                        value_301 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_299, value_300, True)
                        local_t2p_l352653_76d57ff6ee_301 = value_301
                        value_303 = local_t2p_l352653_76d57ff6ee_301
                        value_304 = local_t2p_l352651_e552504bcf_292
                        value_305 = local_t2p_l352652_cd33b74123_297
                        value_306 = local_t2p_l352620_8dca4cc71f_14
                        value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306, True)
                        value_308 = _Cell(value_307)
                        value_309 = _Vector([value_308], 1)
                        local_t2p_l352654_30828856cc_309 = _Cell(value_309)
                        value_311 = local_t2p_l352654_30828856cc_309
                        value_312 = value_311
                        value_313 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_303, value_304, value_305, value_312, True)
                        value_314 = value_313
                        value_315 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_314, True)
                        value_316 = not (value_315)
                        value_317 = value_316
                        value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                        local_t2p_l352650_e77114dc1d_286._value = value_318
                        local_t2p_l352650_e77114dc1d_286._state = 0
                    else:
                        raise _Break()
                    value_319 = local_t2p_l352650_e77114dc1d_286._value if not local_t2p_l352650_e77114dc1d_286._state else local_t2p_l352650_e77114dc1d_286.get()
                    value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_319, True)
                    value_321 = not (value_320)
                    if value_321:
                        value_322 = local_t2p_l352620_8dca4cc71f_14
                        value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322, True)
                        value_324 = 0.0
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_324,))
                        value_326 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_323, value_325, "Le", True)
                        value_327 = value_326
                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                        local_t2p_l352650_e77114dc1d_286._value = value_328
                        local_t2p_l352650_e77114dc1d_286._state = 0
                    else:
                        raise _Break()
                    raise _Break()
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
            value_329 = local_t2p_l352650_e77114dc1d_286._value if not local_t2p_l352650_e77114dc1d_286._state else local_t2p_l352650_e77114dc1d_286.get()
            value_330 = value_329
            value_275 = value_330
        else:
            value_331 = local_t2p_l352649_f1604057f6_271
            value_275 = value_331
        value_332 = value_275
        value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_332, True)
        if value_333:
            value_334 = local_t2p_l352616_5666ad66ad_6
            value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334, True)
            local_t2p_l352655_929ce6f358_335 = value_335
            value_337 = local_t2p_l352655_929ce6f358_335
            value_338 = "set"
            value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_338,))
            value_340 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_337, value_339, True)
            local_t2p_l352656_25fcc07848_340 = value_340
            value_342 = local_t2p_l352655_929ce6f358_335
            value_343 = local_t2p_l352656_25fcc07848_340
            value_344 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_342, value_343, True)
            local_t2p_l352657_7b20177005_344 = value_344
            value_346 = local_t2p_l352657_7b20177005_344
            value_347 = local_t2p_l352655_929ce6f358_335
            value_348 = local_t2p_l352656_25fcc07848_340
            value_349 = "contextWindow"
            value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
            value_351 = _Cell(value_350)
            value_352 = "modelContextInvalid"
            value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_352,))
            value_354 = _Cell(value_353)
            value_355 = _Vector([value_351, value_354], 2)
            local_t2p_l352658_5cb42027e3_355 = _Cell(value_355)
            value_357 = local_t2p_l352658_5cb42027e3_355
            value_358 = value_357
            value_359 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_346, value_347, value_348, value_358, True)
            value_360 = value_359
        else:
            pass
        value_361 = local_t2p_l352621_82958afa8a_16
        value_362 = local_t2p_l352615_d25cd4b9a8_4
        value_363 = "maxTokens"
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_363,))
        value_365 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_362, value_364, True)
        value_366 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_361, value_365, True)
        value_367 = local_t2p_l352621_82958afa8a_16
        value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367, True)
        value_369 = 0.0
        value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_369,))
        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_372 = value_371
        value_373 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_368, value_372, True)
        value_374 = not (value_373)
        value_375 = value_374
        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_375,))
        local_t2p_l352659_d43c0f8175_376 = value_376
        value_378 = local_t2p_l352659_d43c0f8175_376
        value_379 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_378, True)
        if value_379:
            value_381 = local_t2p_l352621_82958afa8a_16
            value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381, True)
            value_383 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_382, True)
            value_384 = value_383
            value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_384,))
            value_386 = "number"
            value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
            value_388 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_385, value_387, True)
            value_389 = not (value_388)
            value_390 = value_389
            value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_390,))
            local_t2p_l352660_c888b77927_391 = _Cell(value_391)
            while True:
                value_393 = True
                if not value_393:
                    break
                try:
                    value_394 = local_t2p_l352660_c888b77927_391._value if not local_t2p_l352660_c888b77927_391._state else local_t2p_l352660_c888b77927_391.get()
                    value_395 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_394, True)
                    value_396 = not (value_395)
                    if value_396:
                        value_397 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                        local_t2p_l352661_c71b97be2d_397 = value_397
                        value_399 = local_t2p_l352661_c71b97be2d_397
                        value_400 = "isInteger"
                        value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_400,))
                        value_402 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_399, value_401, True)
                        local_t2p_l352662_14a0976468_402 = value_402
                        value_404 = local_t2p_l352661_c71b97be2d_397
                        value_405 = local_t2p_l352662_14a0976468_402
                        value_406 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_404, value_405, True)
                        local_t2p_l352663_8b8940a677_406 = value_406
                        value_408 = local_t2p_l352663_8b8940a677_406
                        value_409 = local_t2p_l352661_c71b97be2d_397
                        value_410 = local_t2p_l352662_14a0976468_402
                        value_411 = local_t2p_l352621_82958afa8a_16
                        value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411, True)
                        value_413 = _Cell(value_412)
                        value_414 = _Vector([value_413], 1)
                        local_t2p_l352664_72a105b7a9_414 = _Cell(value_414)
                        value_416 = local_t2p_l352664_72a105b7a9_414
                        value_417 = value_416
                        value_418 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_408, value_409, value_410, value_417, True)
                        value_419 = value_418
                        value_420 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_419, True)
                        value_421 = not (value_420)
                        value_422 = value_421
                        value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_422,))
                        local_t2p_l352660_c888b77927_391._value = value_423
                        local_t2p_l352660_c888b77927_391._state = 0
                    else:
                        raise _Break()
                    value_424 = local_t2p_l352660_c888b77927_391._value if not local_t2p_l352660_c888b77927_391._state else local_t2p_l352660_c888b77927_391.get()
                    value_425 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_424, True)
                    value_426 = not (value_425)
                    if value_426:
                        value_427 = local_t2p_l352621_82958afa8a_16
                        value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427, True)
                        value_429 = 0.0
                        value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_429,))
                        value_431 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_428, value_430, "Le", True)
                        value_432 = value_431
                        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_432,))
                        local_t2p_l352660_c888b77927_391._value = value_433
                        local_t2p_l352660_c888b77927_391._state = 0
                    else:
                        raise _Break()
                    raise _Break()
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
            value_434 = local_t2p_l352660_c888b77927_391._value if not local_t2p_l352660_c888b77927_391._state else local_t2p_l352660_c888b77927_391.get()
            value_435 = value_434
            value_380 = value_435
        else:
            value_436 = local_t2p_l352659_d43c0f8175_376
            value_380 = value_436
        value_437 = value_380
        value_438 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_437, True)
        if value_438:
            value_439 = local_t2p_l352616_5666ad66ad_6
            value_440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_439, True)
            local_t2p_l352665_1c9c95410b_440 = value_440
            value_442 = local_t2p_l352665_1c9c95410b_440
            value_443 = "set"
            value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
            value_445 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_442, value_444, True)
            local_t2p_l352666_be97b31238_445 = value_445
            value_447 = local_t2p_l352665_1c9c95410b_440
            value_448 = local_t2p_l352666_be97b31238_445
            value_449 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_447, value_448, True)
            local_t2p_l352667_e588a66595_449 = value_449
            value_451 = local_t2p_l352667_e588a66595_449
            value_452 = local_t2p_l352665_1c9c95410b_440
            value_453 = local_t2p_l352666_be97b31238_445
            value_454 = "maxTokens"
            value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
            value_456 = _Cell(value_455)
            value_457 = "modelMaxTokensInvalid"
            value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
            value_459 = _Cell(value_458)
            value_460 = _Vector([value_456, value_459], 2)
            local_t2p_l352668_3e2dbbc400_460 = _Cell(value_460)
            value_462 = local_t2p_l352668_3e2dbbc400_460
            value_463 = value_462
            value_464 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_451, value_452, value_453, value_463, True)
            value_465 = value_464
        else:
            pass
        value_466 = local_t2p_l352616_5666ad66ad_6
        value_467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_466, True)
        return value_467
        value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_468
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4087805____fc468078dc = False
def fn_resource_0_mjs_t2p_call_4087805____fc468078dc(state, local_t2p_l353121_4cdd563ce2_0, local_t2p_l353122_113e640f5f_1, local_t2p_l353123_00405e49a4_2, local_t2p_l353124_a4e364ade3_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4087805____fc468078dc"
    if not _by_value:
        local_t2p_l353121_4cdd563ce2_0 = local_t2p_l353121_4cdd563ce2_0._value if not local_t2p_l353121_4cdd563ce2_0._state else local_t2p_l353121_4cdd563ce2_0.get()
        local_t2p_l353122_113e640f5f_1 = local_t2p_l353122_113e640f5f_1._value if not local_t2p_l353122_113e640f5f_1._state else local_t2p_l353122_113e640f5f_1.get()
        local_t2p_l353124_a4e364ade3_3 = local_t2p_l353124_a4e364ade3_3._value if not local_t2p_l353124_a4e364ade3_3._state else local_t2p_l353124_a4e364ade3_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_4087805____fc468078dc, unit_51fda80c043a, unit_68fbe26ca340
    if not _linked_fn_resource_0_mjs_t2p_call_4087805____fc468078dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b8 as unit_68fbe26ca340
        _linked_fn_resource_0_mjs_t2p_call_4087805____fc468078dc = True
    try:
        value_5 = local_t2p_l353124_a4e364ade3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l353121_4cdd563ce2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l353122_113e640f5f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l353124_a4e364ade3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_68fbe26ca340.fn_resource_0_mjs_t2p_fn_4087805____da98ae27d9(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4132456____f67f640fdf = False
def fn_resource_0_mjs_t2p_call_4132456____f67f640fdf(state, local_t2p_l356604_b9f1cb917e_0, local_t2p_l356605_e36bbff25b_1, local_t2p_l356606_f4956671d1_2, local_t2p_l356607_d64b70700a_3, local_t2p_l356608_0aca4b30cc_4, local_t2p_l356609_ebd4612ef7_5, local_t2p_l356610_e2b12de24e_6, local_t2p_l356611_1c48ba229d_7, local_t2p_l356612_dc92646640_8, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4132456____f67f640fdf"
    if not _by_value:
        local_t2p_l356604_b9f1cb917e_0 = local_t2p_l356604_b9f1cb917e_0._value if not local_t2p_l356604_b9f1cb917e_0._state else local_t2p_l356604_b9f1cb917e_0.get()
        local_t2p_l356605_e36bbff25b_1 = local_t2p_l356605_e36bbff25b_1._value if not local_t2p_l356605_e36bbff25b_1._state else local_t2p_l356605_e36bbff25b_1.get()
        local_t2p_l356606_f4956671d1_2 = local_t2p_l356606_f4956671d1_2._value if not local_t2p_l356606_f4956671d1_2._state else local_t2p_l356606_f4956671d1_2.get()
        local_t2p_l356607_d64b70700a_3 = local_t2p_l356607_d64b70700a_3._value if not local_t2p_l356607_d64b70700a_3._state else local_t2p_l356607_d64b70700a_3.get()
        local_t2p_l356608_0aca4b30cc_4 = local_t2p_l356608_0aca4b30cc_4._value if not local_t2p_l356608_0aca4b30cc_4._state else local_t2p_l356608_0aca4b30cc_4.get()
        local_t2p_l356609_ebd4612ef7_5 = local_t2p_l356609_ebd4612ef7_5._value if not local_t2p_l356609_ebd4612ef7_5._state else local_t2p_l356609_ebd4612ef7_5.get()
        local_t2p_l356610_e2b12de24e_6 = local_t2p_l356610_e2b12de24e_6._value if not local_t2p_l356610_e2b12de24e_6._state else local_t2p_l356610_e2b12de24e_6.get()
        local_t2p_l356612_dc92646640_8 = local_t2p_l356612_dc92646640_8._value if not local_t2p_l356612_dc92646640_8._state else local_t2p_l356612_dc92646640_8.get()
    global _linked_fn_resource_0_mjs_t2p_call_4132456____f67f640fdf, unit_48f407abe492, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_4132456____f67f640fdf:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d4 as unit_48f407abe492
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_4132456____f67f640fdf = True
    try:
        value_10 = local_t2p_l356604_b9f1cb917e_0
        value_11 = local_t2p_l356605_e36bbff25b_1
        value_12 = local_t2p_l356606_f4956671d1_2
        value_13 = local_t2p_l356607_d64b70700a_3
        value_14 = local_t2p_l356608_0aca4b30cc_4
        value_15 = local_t2p_l356612_dc92646640_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l356609_ebd4612ef7_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l356610_e2b12de24e_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l356612_dc92646640_8
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = unit_48f407abe492.fn_resource_0_mjs_t2p_fn_4132456____e5472dce69(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_4165390____0e08d3bb8c = False
def fn_resource_0_mjs_t2p_fn_4165390____0e08d3bb8c(state, local_t2p_l361021_eb1ec26be3_0, local_t2p_l361022_00f15851a1_1, local_t2p_l361023_4fcf805f16_2, local_t2p_l361024_7b262834d7_3, local_t2p_l361025_b8d13107ee_4, local_t2p_l361026_69aeb55bbf_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_4165390____0e08d3bb8c"
    if not _by_value:
        local_t2p_l361021_eb1ec26be3_0 = local_t2p_l361021_eb1ec26be3_0._value if not local_t2p_l361021_eb1ec26be3_0._state else local_t2p_l361021_eb1ec26be3_0.get()
        local_t2p_l361022_00f15851a1_1 = local_t2p_l361022_00f15851a1_1._value if not local_t2p_l361022_00f15851a1_1._state else local_t2p_l361022_00f15851a1_1.get()
        local_t2p_l361023_4fcf805f16_2 = local_t2p_l361023_4fcf805f16_2._value if not local_t2p_l361023_4fcf805f16_2._state else local_t2p_l361023_4fcf805f16_2.get()
    global _linked_fn_resource_0_mjs_t2p_fn_4165390____0e08d3bb8c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_4165390____0e08d3bb8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_4165390____0e08d3bb8c = True
    try:
        value_7 = local_t2p_l361022_00f15851a1_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        local_t2p_l361027_17262da794_8 = value_8
        value_10 = local_t2p_l361027_17262da794_8
        value_11 = "getPath"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l361028_26467dca9f_13 = value_13
        value_15 = local_t2p_l361027_17262da794_8
        value_16 = local_t2p_l361028_26467dca9f_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l361029_3eb41fbba0_17 = value_17
        value_19 = local_t2p_l361029_3eb41fbba0_17
        value_20 = local_t2p_l361027_17262da794_8
        value_21 = local_t2p_l361028_26467dca9f_13
        value_22 = local_t2p_l361021_eb1ec26be3_0
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "user", True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l361023_4fcf805f16_2
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_25, value_28], 2)
        local_t2p_l361030_65c6b9a192_29 = _Cell(value_29)
        value_31 = local_t2p_l361030_65c6b9a192_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_32, True)
        value_34 = value_33
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_4182121_4182472_05e86255d8 = False
def fn_resource_0_mjs_t2p_async_4182121_4182472_05e86255d8(state, local_t2p_l364270_748e1a3c2c_0, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_4182121_4182472_05e86255d8"
    if not _by_value:
        local_t2p_l364270_748e1a3c2c_0 = local_t2p_l364270_748e1a3c2c_0._value if not local_t2p_l364270_748e1a3c2c_0._state else local_t2p_l364270_748e1a3c2c_0.get()
    global _linked_fn_resource_0_mjs_t2p_async_4182121_4182472_05e86255d8, unit_40218571e7d5, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_resource_0_mjs_t2p_async_4182121_4182472_05e86255d8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1c as unit_40218571e7d5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_resource_0_mjs_t2p_async_4182121_4182472_05e86255d8 = True
    try:
        value_2 = local_t2p_l364270_748e1a3c2c_0
        value_3 = local_t2p_l364270_748e1a3c2c_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "written_4182327", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "message", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_5, True)
        value_7 = local_t2p_l364270_748e1a3c2c_0
        def value_8():
            def invoke(argument0):
                return unit_40218571e7d5.fn_resource_0_mjs_t2p_async_4182121_4182465_11df01677b(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(unit_40218571e7d5.fn_resource_0_mjs_t2p_async_4182121_4182465_11df01677b, invoke, clone, state._function_code(unit_40218571e7d5.fn_resource_0_mjs_t2p_async_4182121_4182465_11df01677b), (state, ))
        value_9 = value_8()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4203820____15a5e59753 = False
def fn_resource_0_mjs_t2p_call_4203820____15a5e59753(state, local_t2p_l365980_b22d34f647_0, local_t2p_l365981_f8db534c27_1, local_t2p_l365982_9c0ab87182_2, local_t2p_l365983_e1a06763f2_3, local_t2p_l365984_3591460867_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4203820____15a5e59753"
    if not _by_value:
        local_t2p_l365980_b22d34f647_0 = local_t2p_l365980_b22d34f647_0._value if not local_t2p_l365980_b22d34f647_0._state else local_t2p_l365980_b22d34f647_0.get()
        local_t2p_l365981_f8db534c27_1 = local_t2p_l365981_f8db534c27_1._value if not local_t2p_l365981_f8db534c27_1._state else local_t2p_l365981_f8db534c27_1.get()
        local_t2p_l365982_9c0ab87182_2 = local_t2p_l365982_9c0ab87182_2._value if not local_t2p_l365982_9c0ab87182_2._state else local_t2p_l365982_9c0ab87182_2.get()
        local_t2p_l365984_3591460867_4 = local_t2p_l365984_3591460867_4._value if not local_t2p_l365984_3591460867_4._state else local_t2p_l365984_3591460867_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_4203820____15a5e59753, unit_3de8a598c301
    if not _linked_fn_resource_0_mjs_t2p_call_4203820____15a5e59753:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_cf as unit_3de8a598c301
        _linked_fn_resource_0_mjs_t2p_call_4203820____15a5e59753 = True
    try:
        value_6 = local_t2p_l365980_b22d34f647_0
        value_7 = local_t2p_l365984_3591460867_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l365981_f8db534c27_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l365982_9c0ab87182_2
        value_12 = _Cell(value_11)
        value_13 = unit_3de8a598c301.fn_resource_0_mjs_t2p_fn_4203820____dbcde59927(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4503502____c46e18a058 = False
def fn_resource_0_mjs_t2p_call_4503502____c46e18a058(state, local_t2p_l379221_fb1aeb4a36_0, local_t2p_l379222_2713b4d6a3_1, local_t2p_l379223_12e5af4f4f_2, local_t2p_l379224_9308bc607e_3, local_t2p_l379225_40f7bbf0a6_4, local_t2p_l379226_b5b3cc9211_5, local_t2p_l379227_59664536d1_6, local_t2p_l379228_9331c565b8_7, local_t2p_l379229_d352af0173_8, local_t2p_l379230_9eb7b5dacb_9, local_t2p_l379231_6325b8d46c_10, local_t2p_l379232_570ed3f78a_11, local_t2p_l379233_398f2f1b67_12, local_t2p_l379234_dde74ad910_13, local_t2p_l379235_086f680e8c_14, local_t2p_l379236_3cacf2f8f7_15, local_t2p_l379237_fcb14956f6_16, local_t2p_l379238_d2a3dcf3d3_17, local_t2p_l379239_11d4d9608b_18, local_t2p_l379240_46a7c41b86_19, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4503502____c46e18a058"
    if not _by_value:
        local_t2p_l379221_fb1aeb4a36_0 = local_t2p_l379221_fb1aeb4a36_0._value if not local_t2p_l379221_fb1aeb4a36_0._state else local_t2p_l379221_fb1aeb4a36_0.get()
        local_t2p_l379222_2713b4d6a3_1 = local_t2p_l379222_2713b4d6a3_1._value if not local_t2p_l379222_2713b4d6a3_1._state else local_t2p_l379222_2713b4d6a3_1.get()
        local_t2p_l379223_12e5af4f4f_2 = local_t2p_l379223_12e5af4f4f_2._value if not local_t2p_l379223_12e5af4f4f_2._state else local_t2p_l379223_12e5af4f4f_2.get()
        local_t2p_l379224_9308bc607e_3 = local_t2p_l379224_9308bc607e_3._value if not local_t2p_l379224_9308bc607e_3._state else local_t2p_l379224_9308bc607e_3.get()
        local_t2p_l379225_40f7bbf0a6_4 = local_t2p_l379225_40f7bbf0a6_4._value if not local_t2p_l379225_40f7bbf0a6_4._state else local_t2p_l379225_40f7bbf0a6_4.get()
        local_t2p_l379226_b5b3cc9211_5 = local_t2p_l379226_b5b3cc9211_5._value if not local_t2p_l379226_b5b3cc9211_5._state else local_t2p_l379226_b5b3cc9211_5.get()
        local_t2p_l379227_59664536d1_6 = local_t2p_l379227_59664536d1_6._value if not local_t2p_l379227_59664536d1_6._state else local_t2p_l379227_59664536d1_6.get()
        local_t2p_l379228_9331c565b8_7 = local_t2p_l379228_9331c565b8_7._value if not local_t2p_l379228_9331c565b8_7._state else local_t2p_l379228_9331c565b8_7.get()
        local_t2p_l379229_d352af0173_8 = local_t2p_l379229_d352af0173_8._value if not local_t2p_l379229_d352af0173_8._state else local_t2p_l379229_d352af0173_8.get()
        local_t2p_l379230_9eb7b5dacb_9 = local_t2p_l379230_9eb7b5dacb_9._value if not local_t2p_l379230_9eb7b5dacb_9._state else local_t2p_l379230_9eb7b5dacb_9.get()
        local_t2p_l379231_6325b8d46c_10 = local_t2p_l379231_6325b8d46c_10._value if not local_t2p_l379231_6325b8d46c_10._state else local_t2p_l379231_6325b8d46c_10.get()
        local_t2p_l379232_570ed3f78a_11 = local_t2p_l379232_570ed3f78a_11._value if not local_t2p_l379232_570ed3f78a_11._state else local_t2p_l379232_570ed3f78a_11.get()
        local_t2p_l379233_398f2f1b67_12 = local_t2p_l379233_398f2f1b67_12._value if not local_t2p_l379233_398f2f1b67_12._state else local_t2p_l379233_398f2f1b67_12.get()
        local_t2p_l379234_dde74ad910_13 = local_t2p_l379234_dde74ad910_13._value if not local_t2p_l379234_dde74ad910_13._state else local_t2p_l379234_dde74ad910_13.get()
        local_t2p_l379235_086f680e8c_14 = local_t2p_l379235_086f680e8c_14._value if not local_t2p_l379235_086f680e8c_14._state else local_t2p_l379235_086f680e8c_14.get()
        local_t2p_l379236_3cacf2f8f7_15 = local_t2p_l379236_3cacf2f8f7_15._value if not local_t2p_l379236_3cacf2f8f7_15._state else local_t2p_l379236_3cacf2f8f7_15.get()
        local_t2p_l379237_fcb14956f6_16 = local_t2p_l379237_fcb14956f6_16._value if not local_t2p_l379237_fcb14956f6_16._state else local_t2p_l379237_fcb14956f6_16.get()
        local_t2p_l379238_d2a3dcf3d3_17 = local_t2p_l379238_d2a3dcf3d3_17._value if not local_t2p_l379238_d2a3dcf3d3_17._state else local_t2p_l379238_d2a3dcf3d3_17.get()
        local_t2p_l379239_11d4d9608b_18 = local_t2p_l379239_11d4d9608b_18._value if not local_t2p_l379239_11d4d9608b_18._state else local_t2p_l379239_11d4d9608b_18.get()
        local_t2p_l379240_46a7c41b86_19 = local_t2p_l379240_46a7c41b86_19._value if not local_t2p_l379240_46a7c41b86_19._state else local_t2p_l379240_46a7c41b86_19.get()
    global _linked_fn_resource_0_mjs_t2p_call_4503502____c46e18a058, unit_51fda80c043a, unit_f1afcf88e19e
    if not _linked_fn_resource_0_mjs_t2p_call_4503502____c46e18a058:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d6 as unit_f1afcf88e19e
        _linked_fn_resource_0_mjs_t2p_call_4503502____c46e18a058 = True
    try:
        value_21 = local_t2p_l379221_fb1aeb4a36_0
        value_22 = local_t2p_l379222_2713b4d6a3_1
        value_23 = local_t2p_l379223_12e5af4f4f_2
        value_24 = local_t2p_l379224_9308bc607e_3
        value_25 = local_t2p_l379225_40f7bbf0a6_4
        value_26 = local_t2p_l379226_b5b3cc9211_5
        value_27 = local_t2p_l379227_59664536d1_6
        value_28 = local_t2p_l379228_9331c565b8_7
        value_29 = local_t2p_l379229_d352af0173_8
        value_30 = local_t2p_l379230_9eb7b5dacb_9
        value_31 = local_t2p_l379231_6325b8d46c_10
        value_32 = local_t2p_l379232_570ed3f78a_11
        value_33 = local_t2p_l379233_398f2f1b67_12
        value_34 = local_t2p_l379234_dde74ad910_13
        value_35 = local_t2p_l379235_086f680e8c_14
        value_36 = local_t2p_l379236_3cacf2f8f7_15
        value_37 = local_t2p_l379240_46a7c41b86_19
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l379237_fcb14956f6_16
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l379238_d2a3dcf3d3_17
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l379239_11d4d9608b_18
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l379240_46a7c41b86_19
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_45, 0.0, True)
        value_47 = local_t2p_l379240_46a7c41b86_19
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_47, 1.0, True)
        value_49 = unit_f1afcf88e19e.fn_resource_0_mjs_t2p_fn_4503502____136a3dfb0b(state, value_21, value_22, value_23, value_24, value_25, value_26, value_27, value_28, value_29, value_30, value_31, value_32, value_33, value_34, value_35, value_36, value_38, value_40, value_42, value_44, value_46, value_48, True)
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4677036____eec211f424 = False
def fn_resource_0_mjs_t2p_call_4677036____eec211f424(state, local_t2p_l399764_09debd8e44_0, local_t2p_l399765_5a560ff370_1, local_t2p_l399766_99784385f0_2, local_t2p_l399767_bc02cf4b0c_3, local_t2p_l399768_52db6b866a_4, local_t2p_l399769_dd207ebbaa_5, local_t2p_l399770_0835e9ef59_6, local_t2p_l399771_55c56badc3_7, local_t2p_l399772_dfad30e02a_8, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4677036____eec211f424"
    if not _by_value:
        local_t2p_l399764_09debd8e44_0 = local_t2p_l399764_09debd8e44_0._value if not local_t2p_l399764_09debd8e44_0._state else local_t2p_l399764_09debd8e44_0.get()
        local_t2p_l399765_5a560ff370_1 = local_t2p_l399765_5a560ff370_1._value if not local_t2p_l399765_5a560ff370_1._state else local_t2p_l399765_5a560ff370_1.get()
        local_t2p_l399766_99784385f0_2 = local_t2p_l399766_99784385f0_2._value if not local_t2p_l399766_99784385f0_2._state else local_t2p_l399766_99784385f0_2.get()
        local_t2p_l399767_bc02cf4b0c_3 = local_t2p_l399767_bc02cf4b0c_3._value if not local_t2p_l399767_bc02cf4b0c_3._state else local_t2p_l399767_bc02cf4b0c_3.get()
        local_t2p_l399768_52db6b866a_4 = local_t2p_l399768_52db6b866a_4._value if not local_t2p_l399768_52db6b866a_4._state else local_t2p_l399768_52db6b866a_4.get()
        local_t2p_l399769_dd207ebbaa_5 = local_t2p_l399769_dd207ebbaa_5._value if not local_t2p_l399769_dd207ebbaa_5._state else local_t2p_l399769_dd207ebbaa_5.get()
        local_t2p_l399770_0835e9ef59_6 = local_t2p_l399770_0835e9ef59_6._value if not local_t2p_l399770_0835e9ef59_6._state else local_t2p_l399770_0835e9ef59_6.get()
        local_t2p_l399772_dfad30e02a_8 = local_t2p_l399772_dfad30e02a_8._value if not local_t2p_l399772_dfad30e02a_8._state else local_t2p_l399772_dfad30e02a_8.get()
    global _linked_fn_resource_0_mjs_t2p_call_4677036____eec211f424, unit_861d2611dfcd
    if not _linked_fn_resource_0_mjs_t2p_call_4677036____eec211f424:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_83 as unit_861d2611dfcd
        _linked_fn_resource_0_mjs_t2p_call_4677036____eec211f424 = True
    try:
        value_10 = local_t2p_l399764_09debd8e44_0
        value_11 = local_t2p_l399765_5a560ff370_1
        value_12 = local_t2p_l399766_99784385f0_2
        value_13 = local_t2p_l399767_bc02cf4b0c_3
        value_14 = local_t2p_l399768_52db6b866a_4
        value_15 = local_t2p_l399772_dfad30e02a_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l399769_dd207ebbaa_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l399770_0835e9ef59_6
        value_20 = _Cell(value_19)
        value_21 = unit_861d2611dfcd.fn_resource_0_mjs_t2p_fn_4677036____be4e40d607(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4377886____961619a745 = False
def fn_resource_0_mjs_t2p_call_4377886____961619a745(state, local_t2p_l416254_d9f4d2d313_0, local_t2p_l416255_ca4cea0e66_1, local_t2p_l416256_9cba99374b_2, local_t2p_l416257_69fca0ff7d_3, local_t2p_l416258_e3deb11895_4, local_t2p_l416259_82639a44e1_5, local_t2p_l416260_dac1102c6b_6, local_t2p_l416261_3c83bf8819_7, local_t2p_l416262_eb0be2a6e5_8, local_t2p_l416263_705226cd6d_9, local_t2p_l416264_1010aa63a5_10, local_t2p_l416265_e1b56d4d1b_11, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4377886____961619a745"
    if not _by_value:
        local_t2p_l416254_d9f4d2d313_0 = local_t2p_l416254_d9f4d2d313_0._value if not local_t2p_l416254_d9f4d2d313_0._state else local_t2p_l416254_d9f4d2d313_0.get()
        local_t2p_l416255_ca4cea0e66_1 = local_t2p_l416255_ca4cea0e66_1._value if not local_t2p_l416255_ca4cea0e66_1._state else local_t2p_l416255_ca4cea0e66_1.get()
        local_t2p_l416256_9cba99374b_2 = local_t2p_l416256_9cba99374b_2._value if not local_t2p_l416256_9cba99374b_2._state else local_t2p_l416256_9cba99374b_2.get()
        local_t2p_l416257_69fca0ff7d_3 = local_t2p_l416257_69fca0ff7d_3._value if not local_t2p_l416257_69fca0ff7d_3._state else local_t2p_l416257_69fca0ff7d_3.get()
        local_t2p_l416258_e3deb11895_4 = local_t2p_l416258_e3deb11895_4._value if not local_t2p_l416258_e3deb11895_4._state else local_t2p_l416258_e3deb11895_4.get()
        local_t2p_l416259_82639a44e1_5 = local_t2p_l416259_82639a44e1_5._value if not local_t2p_l416259_82639a44e1_5._state else local_t2p_l416259_82639a44e1_5.get()
        local_t2p_l416260_dac1102c6b_6 = local_t2p_l416260_dac1102c6b_6._value if not local_t2p_l416260_dac1102c6b_6._state else local_t2p_l416260_dac1102c6b_6.get()
        local_t2p_l416261_3c83bf8819_7 = local_t2p_l416261_3c83bf8819_7._value if not local_t2p_l416261_3c83bf8819_7._state else local_t2p_l416261_3c83bf8819_7.get()
        local_t2p_l416262_eb0be2a6e5_8 = local_t2p_l416262_eb0be2a6e5_8._value if not local_t2p_l416262_eb0be2a6e5_8._state else local_t2p_l416262_eb0be2a6e5_8.get()
        local_t2p_l416263_705226cd6d_9 = local_t2p_l416263_705226cd6d_9._value if not local_t2p_l416263_705226cd6d_9._state else local_t2p_l416263_705226cd6d_9.get()
        local_t2p_l416264_1010aa63a5_10 = local_t2p_l416264_1010aa63a5_10._value if not local_t2p_l416264_1010aa63a5_10._state else local_t2p_l416264_1010aa63a5_10.get()
        local_t2p_l416265_e1b56d4d1b_11 = local_t2p_l416265_e1b56d4d1b_11._value if not local_t2p_l416265_e1b56d4d1b_11._state else local_t2p_l416265_e1b56d4d1b_11.get()
    global _linked_fn_resource_0_mjs_t2p_call_4377886____961619a745, unit_112fd33baa15, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_4377886____961619a745:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7f as unit_112fd33baa15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_4377886____961619a745 = True
    try:
        value_13 = local_t2p_l416254_d9f4d2d313_0
        value_14 = local_t2p_l416255_ca4cea0e66_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l416256_9cba99374b_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l416257_69fca0ff7d_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l416258_e3deb11895_4
        value_21 = local_t2p_l416259_82639a44e1_5
        value_22 = local_t2p_l416260_dac1102c6b_6
        value_23 = local_t2p_l416261_3c83bf8819_7
        value_24 = local_t2p_l416262_eb0be2a6e5_8
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l416263_705226cd6d_9
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l416264_1010aa63a5_10
        value_29 = local_t2p_l416265_e1b56d4d1b_11
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 0.0, True)
        value_31 = unit_112fd33baa15.fn_resource_0_mjs_t2p_method_4377886____4c4d126eb6(state, value_13, value_15, value_17, value_19, value_20, value_21, value_22, value_23, value_25, value_27, value_28, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4416338____204889b994 = False
def fn_resource_0_mjs_t2p_call_4416338____204889b994(state, local_t2p_l421805_1046ac6f59_0, local_t2p_l421806_df79084b21_1, local_t2p_l421807_9ce341bcfe_2, local_t2p_l421808_9475ceeb39_3, local_t2p_l421809_dc71738928_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4416338____204889b994"
    if not _by_value:
        local_t2p_l421805_1046ac6f59_0 = local_t2p_l421805_1046ac6f59_0._value if not local_t2p_l421805_1046ac6f59_0._state else local_t2p_l421805_1046ac6f59_0.get()
        local_t2p_l421806_df79084b21_1 = local_t2p_l421806_df79084b21_1._value if not local_t2p_l421806_df79084b21_1._state else local_t2p_l421806_df79084b21_1.get()
        local_t2p_l421807_9ce341bcfe_2 = local_t2p_l421807_9ce341bcfe_2._value if not local_t2p_l421807_9ce341bcfe_2._state else local_t2p_l421807_9ce341bcfe_2.get()
        local_t2p_l421808_9475ceeb39_3 = local_t2p_l421808_9475ceeb39_3._value if not local_t2p_l421808_9475ceeb39_3._state else local_t2p_l421808_9475ceeb39_3.get()
        local_t2p_l421809_dc71738928_4 = local_t2p_l421809_dc71738928_4._value if not local_t2p_l421809_dc71738928_4._state else local_t2p_l421809_dc71738928_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_4416338____204889b994, unit_51fda80c043a, unit_535acd01ab22
    if not _linked_fn_resource_0_mjs_t2p_call_4416338____204889b994:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4a as unit_535acd01ab22
        _linked_fn_resource_0_mjs_t2p_call_4416338____204889b994 = True
    try:
        value_6 = local_t2p_l421805_1046ac6f59_0
        value_7 = local_t2p_l421806_df79084b21_1
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l421808_9475ceeb39_3
        value_10 = local_t2p_l421807_9ce341bcfe_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l421809_dc71738928_4
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = unit_535acd01ab22.fn_resource_0_mjs_t2p_method_4416338____2805e2082f(state, value_6, value_8, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4447362____0244d485d6 = False
def fn_resource_0_mjs_t2p_call_4447362____0244d485d6(state, local_t2p_l425650_eb89755479_0, local_t2p_l425651_a01c2858f7_1, local_t2p_l425652_f526c0aa97_2, local_t2p_l425653_6db0bcb268_3, local_t2p_l425654_536f0c760c_4, local_t2p_l425655_330f38390c_5, local_t2p_l425656_9f2ce5432a_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4447362____0244d485d6"
    if not _by_value:
        local_t2p_l425650_eb89755479_0 = local_t2p_l425650_eb89755479_0._value if not local_t2p_l425650_eb89755479_0._state else local_t2p_l425650_eb89755479_0.get()
        local_t2p_l425651_a01c2858f7_1 = local_t2p_l425651_a01c2858f7_1._value if not local_t2p_l425651_a01c2858f7_1._state else local_t2p_l425651_a01c2858f7_1.get()
        local_t2p_l425652_f526c0aa97_2 = local_t2p_l425652_f526c0aa97_2._value if not local_t2p_l425652_f526c0aa97_2._state else local_t2p_l425652_f526c0aa97_2.get()
        local_t2p_l425653_6db0bcb268_3 = local_t2p_l425653_6db0bcb268_3._value if not local_t2p_l425653_6db0bcb268_3._state else local_t2p_l425653_6db0bcb268_3.get()
        local_t2p_l425654_536f0c760c_4 = local_t2p_l425654_536f0c760c_4._value if not local_t2p_l425654_536f0c760c_4._state else local_t2p_l425654_536f0c760c_4.get()
        local_t2p_l425656_9f2ce5432a_6 = local_t2p_l425656_9f2ce5432a_6._value if not local_t2p_l425656_9f2ce5432a_6._state else local_t2p_l425656_9f2ce5432a_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_4447362____0244d485d6, unit_9ea4d4b126bd
    if not _linked_fn_resource_0_mjs_t2p_call_4447362____0244d485d6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_47 as unit_9ea4d4b126bd
        _linked_fn_resource_0_mjs_t2p_call_4447362____0244d485d6 = True
    try:
        value_8 = local_t2p_l425650_eb89755479_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l425651_a01c2858f7_1
        value_11 = local_t2p_l425652_f526c0aa97_2
        value_12 = local_t2p_l425656_9f2ce5432a_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l425653_6db0bcb268_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l425654_536f0c760c_4
        value_17 = _Cell(value_16)
        value_18 = unit_9ea4d4b126bd.fn_resource_0_mjs_t2p_fn_4447362____82bb8aabfe(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4447488____c2887796be = False
def fn_resource_0_mjs_t2p_call_4447488____c2887796be(state, local_t2p_l425694_716921bd68_0, local_t2p_l425695_7625417cd3_1, local_t2p_l425696_0167de0e00_2, local_t2p_l425697_f67060b3c5_3, local_t2p_l425698_623cf72f15_4, local_t2p_l425699_d1ec172886_5, local_t2p_l425700_28b16febed_6, local_t2p_l425701_9060cf1d95_7, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4447488____c2887796be"
    if not _by_value:
        local_t2p_l425694_716921bd68_0 = local_t2p_l425694_716921bd68_0._value if not local_t2p_l425694_716921bd68_0._state else local_t2p_l425694_716921bd68_0.get()
        local_t2p_l425695_7625417cd3_1 = local_t2p_l425695_7625417cd3_1._value if not local_t2p_l425695_7625417cd3_1._state else local_t2p_l425695_7625417cd3_1.get()
        local_t2p_l425696_0167de0e00_2 = local_t2p_l425696_0167de0e00_2._value if not local_t2p_l425696_0167de0e00_2._state else local_t2p_l425696_0167de0e00_2.get()
        local_t2p_l425697_f67060b3c5_3 = local_t2p_l425697_f67060b3c5_3._value if not local_t2p_l425697_f67060b3c5_3._state else local_t2p_l425697_f67060b3c5_3.get()
        local_t2p_l425698_623cf72f15_4 = local_t2p_l425698_623cf72f15_4._value if not local_t2p_l425698_623cf72f15_4._state else local_t2p_l425698_623cf72f15_4.get()
        local_t2p_l425699_d1ec172886_5 = local_t2p_l425699_d1ec172886_5._value if not local_t2p_l425699_d1ec172886_5._state else local_t2p_l425699_d1ec172886_5.get()
        local_t2p_l425701_9060cf1d95_7 = local_t2p_l425701_9060cf1d95_7._value if not local_t2p_l425701_9060cf1d95_7._state else local_t2p_l425701_9060cf1d95_7.get()
    global _linked_fn_resource_0_mjs_t2p_call_4447488____c2887796be, unit_38d8c8f68913, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_4447488____c2887796be:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b9 as unit_38d8c8f68913
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_4447488____c2887796be = True
    try:
        value_9 = local_t2p_l425694_716921bd68_0
        value_10 = local_t2p_l425695_7625417cd3_1
        value_11 = local_t2p_l425696_0167de0e00_2
        value_12 = local_t2p_l425697_f67060b3c5_3
        value_13 = local_t2p_l425701_9060cf1d95_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l425698_623cf72f15_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l425699_d1ec172886_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l425701_9060cf1d95_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_38d8c8f68913.fn_resource_0_mjs_t2p_fn_4447488____66baffc09e(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_4450041_4450159_86f092f17f = False
def fn_resource_0_mjs_t2p_async_4450041_4450159_86f092f17f(state, local_t2p_l426387_c849ba3aaa_0, local_t2p_l426388_4250c066f9_1, local_t2p_l426389_2ff67ba42e_2, local_t2p_l426390_cdc67c6440_3, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_4450041_4450159_86f092f17f"
    if not _by_value:
        local_t2p_l426387_c849ba3aaa_0 = local_t2p_l426387_c849ba3aaa_0._value if not local_t2p_l426387_c849ba3aaa_0._state else local_t2p_l426387_c849ba3aaa_0.get()
        local_t2p_l426388_4250c066f9_1 = local_t2p_l426388_4250c066f9_1._value if not local_t2p_l426388_4250c066f9_1._state else local_t2p_l426388_4250c066f9_1.get()
        local_t2p_l426389_2ff67ba42e_2 = local_t2p_l426389_2ff67ba42e_2._value if not local_t2p_l426389_2ff67ba42e_2._state else local_t2p_l426389_2ff67ba42e_2.get()
        local_t2p_l426390_cdc67c6440_3 = local_t2p_l426390_cdc67c6440_3._value if not local_t2p_l426390_cdc67c6440_3._state else local_t2p_l426390_cdc67c6440_3.get()
    global _linked_fn_resource_0_mjs_t2p_async_4450041_4450159_86f092f17f, unit_6eca7ed66243, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_4450041_4450159_86f092f17f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8e as unit_6eca7ed66243
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_4450041_4450159_86f092f17f = True
    try:
        value_5 = local_t2p_l426390_cdc67c6440_3
        value_6 = local_t2p_l426390_cdc67c6440_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "upload_4450159", value_7, True)
        value_9 = local_t2p_l426390_cdc67c6440_3
        value_10 = local_t2p_l426387_c849ba3aaa_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l426388_4250c066f9_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l426389_2ff67ba42e_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_6eca7ed66243.fn_resource_0_mjs_t2p_async_4450041_4450192_281da0579d(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_6eca7ed66243.fn_resource_0_mjs_t2p_async_4450041_4450192_281da0579d, invoke, clone, state._function_code(unit_6eca7ed66243.fn_resource_0_mjs_t2p_async_4450041_4450192_281da0579d), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_async_4449682_4449830_4e7d5cfa46 = False
def fn_resource_0_mjs_t2p_async_4449682_4449830_4e7d5cfa46(state, local_t2p_l426524_486f54a544_0, local_t2p_l426525_fca193ad29_1, local_t2p_l426526_67e88be9c3_2, local_t2p_l426527_fd34a12418_3, local_t2p_l426528_6503a9da78_4, local_t2p_l426529_f65d86c8f0_5, local_t2p_l426530_37c8eccc66_6, local_t2p_l426531_1e21c4f802_7, local_t2p_l426532_8ef229aa13_8, local_t2p_l426533_8d32b2a256_9, local_t2p_l426534_02ae0509b8_10, local_t2p_l426535_be69be8c5d_11, local_t2p_l426536_7d51a36012_12, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_4449682_4449830_4e7d5cfa46"
    if not _by_value:
        local_t2p_l426536_7d51a36012_12 = local_t2p_l426536_7d51a36012_12._value if not local_t2p_l426536_7d51a36012_12._state else local_t2p_l426536_7d51a36012_12.get()
    global _linked_fn_resource_0_mjs_t2p_async_4449682_4449830_4e7d5cfa46, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_4449682_4449830_4e7d5cfa46:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_4449682_4449830_4e7d5cfa46 = True
    try:
        value_14 = local_t2p_l426536_7d51a36012_12
        value_15 = local_t2p_l426536_7d51a36012_12
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15, True)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_14, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_genmethod_4468356_446_cd6197c229 = False
def fn_resource_0_mjs_t2p_genmethod_4468356_446_cd6197c229(state, local_t2p_l429688_e52c316713_0, local_t2p_l429689_dab2285f07_1, local_t2p_l429690_5602732393_2, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_genmethod_4468356_446_cd6197c229"
    if not _by_value:
        local_t2p_l429688_e52c316713_0 = local_t2p_l429688_e52c316713_0._value if not local_t2p_l429688_e52c316713_0._state else local_t2p_l429688_e52c316713_0.get()
        local_t2p_l429689_dab2285f07_1 = local_t2p_l429689_dab2285f07_1._value if not local_t2p_l429689_dab2285f07_1._state else local_t2p_l429689_dab2285f07_1.get()
        local_t2p_l429690_5602732393_2 = local_t2p_l429690_5602732393_2._value if not local_t2p_l429690_5602732393_2._state else local_t2p_l429690_5602732393_2.get()
    global _linked_fn_resource_0_mjs_t2p_genmethod_4468356_446_cd6197c229, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e7ffd690e2f8
    if not _linked_fn_resource_0_mjs_t2p_genmethod_4468356_446_cd6197c229:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5a as unit_e7ffd690e2f8
        _linked_fn_resource_0_mjs_t2p_genmethod_4468356_446_cd6197c229 = True
    try:
        value_4 = local_t2p_l429690_5602732393_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = local_t2p_l429688_e52c316713_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l429689_dab2285f07_1
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2):
                return unit_e7ffd690e2f8.fn_resource_0_mjs_t2p_genmethod_4468356_446_e1ef509607(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_10(value_12, value_14)
            return _Function(unit_e7ffd690e2f8.fn_resource_0_mjs_t2p_genmethod_4468356_446_e1ef509607, invoke, clone, state._function_code(unit_e7ffd690e2f8.fn_resource_0_mjs_t2p_genmethod_4468356_446_e1ef509607), (state, capture0, capture1,))
        value_15 = value_10(value_7, value_9)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_4, value_5, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_genmethod_4468407_446_b5d952bf09 = False
def fn_resource_0_mjs_t2p_genmethod_4468407_446_b5d952bf09(state, local_t2p_l429824_5ace42acd3_0, local_t2p_l429825_efa1d13055_1, local_t2p_l429826_abc0435f22_2, _by_value=False) -> None:
    "Generated function: fn_resource_0_mjs_t2p_genmethod_4468407_446_b5d952bf09"
    if not _by_value:
        local_t2p_l429824_5ace42acd3_0 = local_t2p_l429824_5ace42acd3_0._value if not local_t2p_l429824_5ace42acd3_0._state else local_t2p_l429824_5ace42acd3_0.get()
        local_t2p_l429825_efa1d13055_1 = local_t2p_l429825_efa1d13055_1._value if not local_t2p_l429825_efa1d13055_1._state else local_t2p_l429825_efa1d13055_1.get()
        local_t2p_l429826_abc0435f22_2 = local_t2p_l429826_abc0435f22_2._value if not local_t2p_l429826_abc0435f22_2._state else local_t2p_l429826_abc0435f22_2.get()
    global _linked_fn_resource_0_mjs_t2p_genmethod_4468407_446_b5d952bf09, unit_72f51a4bf688, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_genmethod_4468407_446_b5d952bf09:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_33 as unit_72f51a4bf688
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_genmethod_4468407_446_b5d952bf09 = True
    try:
        value_4 = local_t2p_l429826_abc0435f22_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = local_t2p_l429824_5ace42acd3_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l429825_efa1d13055_1
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2):
                return unit_72f51a4bf688.fn_resource_0_mjs_t2p_genmethod_4468407_446_53f17d9559(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_10(value_12, value_14)
            return _Function(unit_72f51a4bf688.fn_resource_0_mjs_t2p_genmethod_4468407_446_53f17d9559, invoke, clone, state._function_code(unit_72f51a4bf688.fn_resource_0_mjs_t2p_genmethod_4468407_446_53f17d9559), (state, capture0, capture1,))
        value_15 = value_10(value_7, value_9)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_4, value_5, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_method_4591681____a620d838f0 = False
def fn_resource_0_mjs_t2p_method_4591681____a620d838f0(state, local_t2p_l457056_1d3ffe21e4_0, local_t2p_l457057_ab9c587493_1, local_t2p_l457058_0082b12e5c_2, local_t2p_l457059_e0be652256_3, local_t2p_l457060_d5ba308e25_4, local_t2p_l457061_c5282e7b35_5, local_t2p_l457062_90abb0fa40_6, local_t2p_l457063_0e84742e36_7, local_t2p_l457064_3a01d0ebc2_8, local_t2p_l457065_dfcacc4b77_9, local_t2p_l457066_14d522f6b4_10, local_t2p_l457067_1ecafcbaab_11, local_t2p_l457068_632ca01d20_12, local_t2p_l457069_643f27d90a_13, local_t2p_l457070_413472d9b2_14, local_t2p_l457071_88a3612aea_15, local_t2p_l457072_845328057d_16, local_t2p_l457073_f3fbbc1bbf_17, local_t2p_l457074_370c5f4031_18, local_t2p_l457075_cdbff483e3_19, local_t2p_l457076_f063dc54d3_20, local_t2p_l457077_0ead0a1a28_21, local_t2p_l457078_59ad600acf_22, local_t2p_l457079_50b7508aed_23, local_t2p_l457080_bd62a266ae_24, local_t2p_l457081_eec8267730_25, local_t2p_l457082_58f785e808_26, local_t2p_l457083_1b726849ae_27, local_t2p_l457084_137b0acf77_28, local_t2p_l457085_66c0db5042_29, local_t2p_l457086_37b60ec9c8_30, local_t2p_l457087_aead1d47e2_31, local_t2p_l457088_432851eb65_32, local_t2p_l457089_044324f19a_33, local_t2p_l457090_2e600e095f_34, local_t2p_l457091_9c5688e00d_35, local_t2p_l457092_49a068f2ce_36, local_t2p_l457093_8788f49a53_37, local_t2p_l457094_e9968bf0da_38, local_t2p_l457095_5de58097f3_39, local_t2p_l457096_82a32508ce_40, local_t2p_l457097_b31d6472b5_41, local_t2p_l457098_af296a538a_42, local_t2p_l457099_2773c04960_43, local_t2p_l457100_c078e14e46_44, local_t2p_l457101_430e3476f7_45, local_t2p_l457102_2c2cbcc338_46, local_t2p_l457103_504edd9c96_47, local_t2p_l457104_e561cb6e3d_48, local_t2p_l457105_ac27890ede_49, local_t2p_l457106_bbafbdd218_50, local_t2p_l457107_39e7188ee9_51, local_t2p_l457108_f93527b043_52, local_t2p_l457109_7ac2c74bf7_53, local_t2p_l457110_324fd67dce_54, local_t2p_l457111_08a965fd0b_55, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_method_4591681____a620d838f0"
    if not _by_value:
        local_t2p_l457056_1d3ffe21e4_0 = local_t2p_l457056_1d3ffe21e4_0._value if not local_t2p_l457056_1d3ffe21e4_0._state else local_t2p_l457056_1d3ffe21e4_0.get()
        local_t2p_l457057_ab9c587493_1 = local_t2p_l457057_ab9c587493_1._value if not local_t2p_l457057_ab9c587493_1._state else local_t2p_l457057_ab9c587493_1.get()
        local_t2p_l457060_d5ba308e25_4 = local_t2p_l457060_d5ba308e25_4._value if not local_t2p_l457060_d5ba308e25_4._state else local_t2p_l457060_d5ba308e25_4.get()
        local_t2p_l457087_aead1d47e2_31 = local_t2p_l457087_aead1d47e2_31._value if not local_t2p_l457087_aead1d47e2_31._state else local_t2p_l457087_aead1d47e2_31.get()
        local_t2p_l457090_2e600e095f_34 = local_t2p_l457090_2e600e095f_34._value if not local_t2p_l457090_2e600e095f_34._state else local_t2p_l457090_2e600e095f_34.get()
        local_t2p_l457091_9c5688e00d_35 = local_t2p_l457091_9c5688e00d_35._value if not local_t2p_l457091_9c5688e00d_35._state else local_t2p_l457091_9c5688e00d_35.get()
        local_t2p_l457092_49a068f2ce_36 = local_t2p_l457092_49a068f2ce_36._value if not local_t2p_l457092_49a068f2ce_36._state else local_t2p_l457092_49a068f2ce_36.get()
        local_t2p_l457109_7ac2c74bf7_53 = local_t2p_l457109_7ac2c74bf7_53._value if not local_t2p_l457109_7ac2c74bf7_53._state else local_t2p_l457109_7ac2c74bf7_53.get()
        local_t2p_l457110_324fd67dce_54 = local_t2p_l457110_324fd67dce_54._value if not local_t2p_l457110_324fd67dce_54._state else local_t2p_l457110_324fd67dce_54.get()
        local_t2p_l457111_08a965fd0b_55 = local_t2p_l457111_08a965fd0b_55._value if not local_t2p_l457111_08a965fd0b_55._state else local_t2p_l457111_08a965fd0b_55.get()
    global _linked_fn_resource_0_mjs_t2p_method_4591681____a620d838f0, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e952615d834f, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_4591681____a620d838f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_49 as unit_e952615d834f
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_4591681____a620d838f0 = True
    try:
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "o", True, True)
        local_t2p_l457112_e785ed377a_57 = value_57
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "r", False, True)
        local_t2p_l457113_d90fd10691_59 = value_59
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", False, True)
        local_t2p_l457114_87aab8ecfa_61 = value_61
        value_63 = local_t2p_l457110_324fd67dce_54
        local_t2p_l457115_ef36ed80d2_63 = value_63
        value_65 = local_t2p_l457115_ef36ed80d2_63
        value_66 = "isEmpty"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
        local_t2p_l457116_479b67b6e9_68 = value_68
        value_70 = local_t2p_l457115_ef36ed80d2_63
        value_71 = local_t2p_l457116_479b67b6e9_68
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
        local_t2p_l457117_24dd92da55_72 = value_72
        value_74 = local_t2p_l457117_24dd92da55_72
        value_75 = local_t2p_l457115_ef36ed80d2_63
        value_76 = local_t2p_l457116_479b67b6e9_68
        value_77 = _Vector([], 0)
        local_t2p_l457118_d95ec04a25_77 = _Cell(value_77)
        value_79 = local_t2p_l457118_d95ec04a25_77
        value_80 = value_79
        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_80, True)
        value_82 = value_81
        local_t2p_l457119_4c6883976a_82 = value_82
        value_84 = local_t2p_l457119_4c6883976a_82
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_87 = local_t2p_l457057_ab9c587493_1
            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_90 = 38.0
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_90,))
            value_92 = _Cell(value_91)
            value_93 = _Vector([value_92], 1)
            local_t2p_l457120_9dd3ba2b59_93 = _Cell(value_93)
            value_95 = local_t2p_l457120_9dd3ba2b59_93
            value_96 = value_95
            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_88, value_89, value_96, "t", True, True)
            value_86 = value_97
        else:
            value_98 = local_t2p_l457119_4c6883976a_82
            value_86 = value_98
        value_99 = value_86
        value_100 = local_t2p_l457112_e785ed377a_57
        value_101 = local_t2p_l457110_324fd67dce_54
        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_101, True)
        value_103 = local_t2p_l457112_e785ed377a_57
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "_readOnly", True)
        local_t2p_l457121_1b56e85f14_105 = value_105
        value_107 = local_t2p_l457121_1b56e85f14_105
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
        if value_108:
            value_110 = local_t2p_l457092_49a068f2ce_36
            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_113 = local_t2p_l457110_324fd67dce_54
            value_114 = _Cell(value_113)
            value_115 = _Vector([value_114], 1)
            local_t2p_l457122_96bc0567be_115 = _Cell(value_115)
            value_117 = local_t2p_l457122_96bc0567be_115
            value_118 = value_117
            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_111, value_112, value_118, "Ri", True, True)
            local_t2p_l457123_67efebab60_119 = value_119
            value_121 = local_t2p_l457112_e785ed377a_57
            value_122 = local_t2p_l457123_67efebab60_119
            value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_121, value_122, True)
            value_124 = local_t2p_l457123_67efebab60_119
            value_125 = value_124
            value_126 = value_125
            value_127 = local_t2p_l457112_e785ed377a_57
            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
            local_t2p_l457124_40036fbc5b_128 = value_128
            value_130 = "_selection"
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
            local_t2p_l457125_e5e1fc5f0d_131 = value_131
            value_133 = local_t2p_l457110_324fd67dce_54
            value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "_selection", True)
            value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134, True)
            if value_135:
                value_137 = local_t2p_l457110_324fd67dce_54
                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "_selection", True)
                local_t2p_l457126_863958fd0a_138 = value_138
                value_140 = local_t2p_l457126_863958fd0a_138
                value_141 = "clone"
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_140, value_142, True)
                local_t2p_l457127_244fa74102_143 = value_143
                value_145 = local_t2p_l457126_863958fd0a_138
                value_146 = local_t2p_l457127_244fa74102_143
                value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_145, value_146, True)
                local_t2p_l457128_7879275a43_147 = value_147
                value_149 = local_t2p_l457128_7879275a43_147
                value_150 = local_t2p_l457126_863958fd0a_138
                value_151 = local_t2p_l457127_244fa74102_143
                value_152 = _Vector([], 0)
                local_t2p_l457129_b6fba6e596_152 = _Cell(value_152)
                value_154 = local_t2p_l457129_b6fba6e596_152
                value_155 = value_154
                value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_149, value_150, value_151, value_155, True)
                value_157 = value_156
                value_136 = value_157
            else:
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_136 = value_158
            local_t2p_l457130_949eca870a_158 = value_136
            value_160 = local_t2p_l457124_40036fbc5b_128
            value_161 = local_t2p_l457125_e5e1fc5f0d_131
            value_162 = local_t2p_l457130_949eca870a_158
            value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_160, value_161, value_162, True, True)
            value_164 = local_t2p_l457130_949eca870a_158
            value_165 = value_164
            value_166 = value_165
            value_167 = value_166
            value_109 = value_167
        else:
            value_168 = local_t2p_l457121_1b56e85f14_105
            value_109 = value_168
        value_169 = value_109
        value_170 = local_t2p_l457060_d5ba308e25_4
        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_173 = local_t2p_l457109_7ac2c74bf7_53
        value_174 = _Cell(value_173)
        value_175 = _Vector([value_174], 1)
        local_t2p_l457131_fb2881b8d1_175 = _Cell(value_175)
        value_177 = local_t2p_l457131_fb2881b8d1_175
        value_178 = value_177
        value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_171, value_172, value_178, "ht$2", True, True)
        value_180 = value_179
        value_181 = local_t2p_l457113_d90fd10691_59
        value_182 = local_t2p_l457109_7ac2c74bf7_53
        value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_182, "_pendingEditorState", True)
        value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_183, True)
        value_185 = local_t2p_l457114_87aab8ecfa_61
        value_186 = 0.0
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_186,))
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_189 = value_188
        value_190 = local_t2p_l457111_08a965fd0b_55
        value_191 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_189, value_190, True)
        value_192 = not (value_191)
        value_193 = value_192
        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_193,))
        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
        if value_195:
            value_197 = local_t2p_l457111_08a965fd0b_55
            value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_197, "tag", True)
            value_196 = value_198
        else:
            value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_196 = value_199
        value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_196, True)
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_202 = local_t2p_l457113_d90fd10691_59
        value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202, True)
        value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_201, value_203, True)
        value_205 = value_204
        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_205,))
        local_t2p_l457132_ad7fd76d7e_206 = _Cell(value_206)
        while True:
            value_208 = True
            if not value_208:
                break
            try:
                value_209 = local_t2p_l457132_ad7fd76d7e_206._value if not local_t2p_l457132_ad7fd76d7e_206._state else local_t2p_l457132_ad7fd76d7e_206.get()
                value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_209, True)
                value_211 = not (value_210)
                if value_211:
                    value_212 = local_t2p_l457113_d90fd10691_59
                    value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
                    local_t2p_l457133_6d9e15014f_213 = value_213
                    value_215 = local_t2p_l457133_6d9e15014f_213
                    value_216 = "isEmpty"
                    value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                    value_218 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_215, value_217, True)
                    local_t2p_l457134_9333e9b0dd_218 = value_218
                    value_220 = local_t2p_l457133_6d9e15014f_213
                    value_221 = local_t2p_l457134_9333e9b0dd_218
                    value_222 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_220, value_221, True)
                    local_t2p_l457135_64a0aeb1c2_222 = value_222
                    value_224 = local_t2p_l457135_64a0aeb1c2_222
                    value_225 = local_t2p_l457133_6d9e15014f_213
                    value_226 = local_t2p_l457134_9333e9b0dd_218
                    value_227 = _Vector([], 0)
                    local_t2p_l457136_d78660ad8a_227 = _Cell(value_227)
                    value_229 = local_t2p_l457136_d78660ad8a_227
                    value_230 = value_229
                    value_231 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_224, value_225, value_226, value_230, True)
                    value_232 = value_231
                    local_t2p_l457132_ad7fd76d7e_206._value = value_232
                    local_t2p_l457132_ad7fd76d7e_206._state = 0
                else:
                    raise _Break()
                value_233 = local_t2p_l457132_ad7fd76d7e_206._value if not local_t2p_l457132_ad7fd76d7e_206._state else local_t2p_l457132_ad7fd76d7e_206.get()
                value_234 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_233, True)
                value_235 = not (value_234)
                if value_235:
                    value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_237 = _Cell(value_236)
                    value_238 = local_t2p_l457114_87aab8ecfa_61
                    value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238, True)
                    value_240 = _Cell(value_239)
                    value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_237, value_240)
                    value_242 = not (value_241)
                    value_243 = value_242
                    value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_243,))
                    local_t2p_l457137_e8f719a621_244 = value_244
                    value_246 = local_t2p_l457137_e8f719a621_244
                    value_247 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_246, True)
                    if value_247:
                        def value_249():
                            nonlocal local_t2p_l457056_1d3ffe21e4_0, local_t2p_l457057_ab9c587493_1, local_t2p_l457060_d5ba308e25_4, local_t2p_l457087_aead1d47e2_31, local_t2p_l457090_2e600e095f_34, local_t2p_l457091_9c5688e00d_35, local_t2p_l457092_49a068f2ce_36, local_t2p_l457109_7ac2c74bf7_53, local_t2p_l457110_324fd67dce_54, local_t2p_l457111_08a965fd0b_55
                            value_250 = local_t2p_l457109_7ac2c74bf7_53
                            value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_250, "_updateTags", True)
                            local_t2p_l457138_95e124ae27_251 = value_251
                            value_253 = local_t2p_l457138_95e124ae27_251
                            value_254 = "add"
                            value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                            value_256 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_253, value_255, True)
                            local_t2p_l457139_f19ab173df_256 = value_256
                            value_258 = local_t2p_l457138_95e124ae27_251
                            value_259 = local_t2p_l457139_f19ab173df_256
                            value_260 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_258, value_259, True)
                            local_t2p_l457140_188fdcb693_260 = value_260
                            value_262 = local_t2p_l457140_188fdcb693_260
                            value_263 = local_t2p_l457138_95e124ae27_251
                            value_264 = local_t2p_l457139_f19ab173df_256
                            value_265 = local_t2p_l457114_87aab8ecfa_61
                            value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265, True)
                            value_267 = _Cell(value_266)
                            value_268 = _Vector([value_267], 1)
                            local_t2p_l457141_5f7b2a2471_268 = _Cell(value_268)
                            value_270 = local_t2p_l457141_5f7b2a2471_268
                            value_271 = value_270
                            value_272 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_262, value_263, value_264, value_271, True)
                            value_273 = value_272
                            return value_273
                        value_274 = value_249()
                        value_248 = value_274
                    else:
                        value_275 = local_t2p_l457137_e8f719a621_244
                        value_248 = value_275
                    value_276 = value_248
                    value_277 = local_t2p_l457087_aead1d47e2_31
                    value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
                    value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_280 = local_t2p_l457109_7ac2c74bf7_53
                    value_281 = _Cell(value_280)
                    value_282 = _Vector([value_281], 1)
                    local_t2p_l457142_97ac2cbb09_282 = _Cell(value_282)
                    value_284 = local_t2p_l457142_97ac2cbb09_282
                    value_285 = value_284
                    value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_278, value_279, value_285, "bi", True, True)
                    value_287 = value_286
                    local_t2p_l457132_ad7fd76d7e_206._value = value_287
                    local_t2p_l457132_ad7fd76d7e_206._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_288 = local_t2p_l457132_ad7fd76d7e_206._value if not local_t2p_l457132_ad7fd76d7e_206._state else local_t2p_l457132_ad7fd76d7e_206.get()
        value_289 = value_288
        value_290 = local_t2p_l457109_7ac2c74bf7_53
        local_t2p_l457143_b10be5cb52_290 = value_290
        value_292 = "_pendingEditorState"
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
        local_t2p_l457144_8be9b69b80_293 = value_293
        value_295 = local_t2p_l457112_e785ed377a_57
        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295, True)
        local_t2p_l457145_7ba7fffd2b_296 = value_296
        value_298 = local_t2p_l457143_b10be5cb52_290
        value_299 = local_t2p_l457144_8be9b69b80_293
        value_300 = local_t2p_l457145_7ba7fffd2b_296
        value_301 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_298, value_299, value_300, True, True)
        value_302 = local_t2p_l457145_7ba7fffd2b_296
        value_303 = value_302
        value_304 = value_303
        value_305 = local_t2p_l457109_7ac2c74bf7_53
        local_t2p_l457146_83dd3d4791_305 = value_305
        value_307 = "_dirtyType"
        value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_307,))
        local_t2p_l457147_183000f678_308 = value_308
        value_310 = 2.0
        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_310,))
        local_t2p_l457148_cb846ec3be_311 = value_311
        value_313 = local_t2p_l457146_83dd3d4791_305
        value_314 = local_t2p_l457147_183000f678_308
        value_315 = local_t2p_l457148_cb846ec3be_311
        value_316 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_313, value_314, value_315, True, True)
        value_317 = local_t2p_l457148_cb846ec3be_311
        value_318 = value_317
        value_319 = value_318
        value_320 = local_t2p_l457109_7ac2c74bf7_53
        value_321 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_320, "_dirtyElements", True)
        local_t2p_l457149_930b920d97_321 = value_321
        value_323 = local_t2p_l457149_930b920d97_321
        value_324 = "set"
        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
        value_326 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_323, value_325, True)
        local_t2p_l457150_4723fbd56b_326 = value_326
        value_328 = local_t2p_l457149_930b920d97_321
        value_329 = local_t2p_l457150_4723fbd56b_326
        value_330 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_328, value_329, True)
        local_t2p_l457151_0b9cb856e6_330 = value_330
        value_332 = local_t2p_l457151_0b9cb856e6_330
        value_333 = local_t2p_l457149_930b920d97_321
        value_334 = local_t2p_l457150_4723fbd56b_326
        value_335 = "root"
        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
        value_337 = _Cell(value_336)
        value_338 = 1.0
        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_338,))
        value_340 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_339, True)
        value_341 = not (value_340)
        value_342 = value_341
        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_342,))
        value_344 = _Cell(value_343)
        value_345 = _Vector([value_337, value_344], 2)
        local_t2p_l457152_401a948867_345 = _Cell(value_345)
        value_347 = local_t2p_l457152_401a948867_345
        value_348 = value_347
        value_349 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_332, value_333, value_334, value_348, True)
        value_350 = value_349
        value_351 = local_t2p_l457109_7ac2c74bf7_53
        local_t2p_l457153_88da037ebc_351 = value_351
        value_353 = "_compositionKey"
        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
        local_t2p_l457154_f38ab00d9c_354 = value_354
        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l457155_22a566185d_356 = value_356
        value_358 = local_t2p_l457153_88da037ebc_351
        value_359 = local_t2p_l457154_f38ab00d9c_354
        value_360 = local_t2p_l457155_22a566185d_356
        value_361 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_358, value_359, value_360, True, True)
        value_362 = local_t2p_l457155_22a566185d_356
        value_363 = value_362
        value_364 = value_363
        value_365 = local_t2p_l457109_7ac2c74bf7_53
        local_t2p_l457156_b0330d791f_365 = value_365
        value_367 = "_slotsUsed"
        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
        local_t2p_l457157_b8a4a29a82_368 = value_368
        value_370 = local_t2p_l457109_7ac2c74bf7_53
        value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_370, "_slotsUsed", True)
        local_t2p_l457158_ad48852293_371 = value_371
        value_373 = local_t2p_l457158_ad48852293_371
        value_374 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_373, True)
        if value_374:
            value_376 = local_t2p_l457158_ad48852293_371
            value_375 = value_376
        else:
            value_377 = local_t2p_l457110_324fd67dce_54
            value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_377, "_slotsUsed", True)
            value_375 = value_378
        value_379 = value_375
        local_t2p_l457159_90d21b1ed9_379 = value_379
        value_381 = local_t2p_l457156_b0330d791f_365
        value_382 = local_t2p_l457157_b8a4a29a82_368
        value_383 = local_t2p_l457159_90d21b1ed9_379
        value_384 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_381, value_382, value_383, True, True)
        value_385 = local_t2p_l457159_90d21b1ed9_379
        value_386 = value_385
        value_387 = value_386
        value_388 = local_t2p_l457090_2e600e095f_34
        value_389 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_388, True)
        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_391 = local_t2p_l457109_7ac2c74bf7_53
        value_392 = _Cell(value_391)
        value_393 = local_t2p_l457056_1d3ffe21e4_0
        value_394 = _Cell(value_393)
        value_395 = local_t2p_l457109_7ac2c74bf7_53
        value_396 = _Cell(value_395)
        value_397 = local_t2p_l457091_9c5688e00d_35
        value_398 = _Cell(value_397)
        value_399 = local_t2p_l457110_324fd67dce_54
        value_400 = _Cell(value_399)
        value_401 = local_t2p_l457112_e785ed377a_57
        value_402 = _Cell(value_401)
        value_403 = local_t2p_l457114_87aab8ecfa_61
        value_404 = _Cell(value_403)
        def value_405(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_e952615d834f.fn_resource_0_mjs_t2p_call_4592098____21c952d09a(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_406 = capture0._value if not capture0._state else capture0.get()
                value_407 = _Cell(value_406)
                value_408 = capture1._value if not capture1._state else capture1.get()
                value_409 = _storage._copy_e18b50ad06c684(value_408, True)
                value_410 = _Cell(value_409)
                value_411 = capture2._value if not capture2._state else capture2.get()
                value_412 = _Cell(value_411)
                value_413 = capture3._value if not capture3._state else capture3.get()
                value_414 = _storage._copy_e18b50ad06c684(value_413, True)
                value_415 = _Cell(value_414)
                value_416 = capture4._value if not capture4._state else capture4.get()
                value_417 = _Cell(value_416)
                value_418 = capture5._value if not capture5._state else capture5.get()
                value_419 = _Cell(value_418)
                return value_405(value_407, value_410, value_412, value_415, value_417, value_419)
            return _Function(unit_e952615d834f.fn_resource_0_mjs_t2p_call_4592098____21c952d09a, invoke, clone, state._function_code(unit_e952615d834f.fn_resource_0_mjs_t2p_call_4592098____21c952d09a), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_420 = value_405(value_394, value_396, value_398, value_400, value_402, value_404)
        value_421 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{if(i&&this._updateTags.add(i),e._parsed)for(const[t,e]of o._nodeMap.entries())Pi(e)?this._dirtyElements.set(t,!0):this._dirtyLeaves.add(t)}", False, True, value_420, True)
        value_422 = _Cell(value_421)
        value_423 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l457160_79056742e7_423 = value_423
        value_425 = local_t2p_l457160_79056742e7_423
        value_426 = local_t2p_l457109_7ac2c74bf7_53
        value_427 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_426, "_updating", True)
        value_428 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_427, True)
        value_429 = not (value_428)
        value_430 = value_429
        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_430,))
        local_t2p_l457161_40f634aab3_431 = value_431
        value_433 = local_t2p_l457161_40f634aab3_431
        value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_433, True)
        if value_434:
            value_436 = local_t2p_l457161_40f634aab3_431
            value_435 = value_436
        else:
            value_437 = 0.0
            value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_437,))
            value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_440 = value_439
            value_435 = value_440
        value_441 = value_435
        value_442 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_425, "discrete", value_441, True)
        value_443 = local_t2p_l457160_79056742e7_423
        value_444 = value_443
        value_445 = _Cell(value_444)
        value_446 = _Vector([value_392, value_422, value_445], 3)
        local_t2p_l457162_2edb4f9634_446 = _Cell(value_446)
        value_448 = local_t2p_l457162_2edb4f9634_446
        value_449 = value_448
        value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_389, value_390, value_449, "Ai", True, True)
        value_451 = value_450
        value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_452
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_construct_4638576____11e882ed61 = False
def fn_resource_0_mjs_t2p_construct_4638576____11e882ed61(state, local_t2p_l463083_87f8cd192d_0, local_t2p_l463084_c95023f06c_1, local_t2p_l463085_a82133b67d_2, local_t2p_l463086_23a47e5b9b_3, local_t2p_l463087_c086a5b5ac_4, local_t2p_l463088_6c05770232_5, local_t2p_l463089_b45cef993c_6, local_t2p_l463090_be1d217a94_7, local_t2p_l463091_a8d4b6bff8_8, local_t2p_l463092_2fe002a7b4_9, local_t2p_l463093_f3d19048f4_10, local_t2p_l463094_e6e3e5743f_11, local_t2p_l463095_e434353982_12, local_t2p_l463096_0e12d043c8_13, local_t2p_l463097_7687a0d3ce_14, local_t2p_l463098_2d2954c27e_15, local_t2p_l463099_2a87b84f21_16, local_t2p_l463100_551c6f6972_17, local_t2p_l463101_a103bb7b03_18, local_t2p_l463102_86e8f1f7b5_19, local_t2p_l463103_95030fa050_20, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_construct_4638576____11e882ed61"
    if not _by_value:
        local_t2p_l463083_87f8cd192d_0 = local_t2p_l463083_87f8cd192d_0._value if not local_t2p_l463083_87f8cd192d_0._state else local_t2p_l463083_87f8cd192d_0.get()
        local_t2p_l463084_c95023f06c_1 = local_t2p_l463084_c95023f06c_1._value if not local_t2p_l463084_c95023f06c_1._state else local_t2p_l463084_c95023f06c_1.get()
        local_t2p_l463085_a82133b67d_2 = local_t2p_l463085_a82133b67d_2._value if not local_t2p_l463085_a82133b67d_2._state else local_t2p_l463085_a82133b67d_2.get()
        local_t2p_l463086_23a47e5b9b_3 = local_t2p_l463086_23a47e5b9b_3._value if not local_t2p_l463086_23a47e5b9b_3._state else local_t2p_l463086_23a47e5b9b_3.get()
        local_t2p_l463087_c086a5b5ac_4 = local_t2p_l463087_c086a5b5ac_4._value if not local_t2p_l463087_c086a5b5ac_4._state else local_t2p_l463087_c086a5b5ac_4.get()
        local_t2p_l463088_6c05770232_5 = local_t2p_l463088_6c05770232_5._value if not local_t2p_l463088_6c05770232_5._state else local_t2p_l463088_6c05770232_5.get()
        local_t2p_l463089_b45cef993c_6 = local_t2p_l463089_b45cef993c_6._value if not local_t2p_l463089_b45cef993c_6._state else local_t2p_l463089_b45cef993c_6.get()
        local_t2p_l463090_be1d217a94_7 = local_t2p_l463090_be1d217a94_7._value if not local_t2p_l463090_be1d217a94_7._state else local_t2p_l463090_be1d217a94_7.get()
        local_t2p_l463091_a8d4b6bff8_8 = local_t2p_l463091_a8d4b6bff8_8._value if not local_t2p_l463091_a8d4b6bff8_8._state else local_t2p_l463091_a8d4b6bff8_8.get()
        local_t2p_l463092_2fe002a7b4_9 = local_t2p_l463092_2fe002a7b4_9._value if not local_t2p_l463092_2fe002a7b4_9._state else local_t2p_l463092_2fe002a7b4_9.get()
        local_t2p_l463093_f3d19048f4_10 = local_t2p_l463093_f3d19048f4_10._value if not local_t2p_l463093_f3d19048f4_10._state else local_t2p_l463093_f3d19048f4_10.get()
        local_t2p_l463094_e6e3e5743f_11 = local_t2p_l463094_e6e3e5743f_11._value if not local_t2p_l463094_e6e3e5743f_11._state else local_t2p_l463094_e6e3e5743f_11.get()
        local_t2p_l463095_e434353982_12 = local_t2p_l463095_e434353982_12._value if not local_t2p_l463095_e434353982_12._state else local_t2p_l463095_e434353982_12.get()
        local_t2p_l463096_0e12d043c8_13 = local_t2p_l463096_0e12d043c8_13._value if not local_t2p_l463096_0e12d043c8_13._state else local_t2p_l463096_0e12d043c8_13.get()
        local_t2p_l463097_7687a0d3ce_14 = local_t2p_l463097_7687a0d3ce_14._value if not local_t2p_l463097_7687a0d3ce_14._state else local_t2p_l463097_7687a0d3ce_14.get()
        local_t2p_l463098_2d2954c27e_15 = local_t2p_l463098_2d2954c27e_15._value if not local_t2p_l463098_2d2954c27e_15._state else local_t2p_l463098_2d2954c27e_15.get()
        local_t2p_l463099_2a87b84f21_16 = local_t2p_l463099_2a87b84f21_16._value if not local_t2p_l463099_2a87b84f21_16._state else local_t2p_l463099_2a87b84f21_16.get()
        local_t2p_l463100_551c6f6972_17 = local_t2p_l463100_551c6f6972_17._value if not local_t2p_l463100_551c6f6972_17._state else local_t2p_l463100_551c6f6972_17.get()
        local_t2p_l463101_a103bb7b03_18 = local_t2p_l463101_a103bb7b03_18._value if not local_t2p_l463101_a103bb7b03_18._state else local_t2p_l463101_a103bb7b03_18.get()
        local_t2p_l463102_86e8f1f7b5_19 = local_t2p_l463102_86e8f1f7b5_19._value if not local_t2p_l463102_86e8f1f7b5_19._state else local_t2p_l463102_86e8f1f7b5_19.get()
        local_t2p_l463103_95030fa050_20 = local_t2p_l463103_95030fa050_20._value if not local_t2p_l463103_95030fa050_20._state else local_t2p_l463103_95030fa050_20.get()
    global _linked_fn_resource_0_mjs_t2p_construct_4638576____11e882ed61, unit_51fda80c043a, unit_96d395590d09
    if not _linked_fn_resource_0_mjs_t2p_construct_4638576____11e882ed61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8f as unit_96d395590d09
        _linked_fn_resource_0_mjs_t2p_construct_4638576____11e882ed61 = True
    try:
        value_22 = local_t2p_l463083_87f8cd192d_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l463084_c95023f06c_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l463085_a82133b67d_2
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l463086_23a47e5b9b_3
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l463087_c086a5b5ac_4
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l463088_6c05770232_5
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l463089_b45cef993c_6
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l463090_be1d217a94_7
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l463091_a8d4b6bff8_8
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l463092_2fe002a7b4_9
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l463093_f3d19048f4_10
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l463094_e6e3e5743f_11
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l463095_e434353982_12
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l463096_0e12d043c8_13
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l463097_7687a0d3ce_14
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l463098_2d2954c27e_15
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l463099_2a87b84f21_16
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l463100_551c6f6972_17
        value_57 = local_t2p_l463101_a103bb7b03_18
        value_58 = local_t2p_l463102_86e8f1f7b5_19
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_58, 0.0, True)
        value_60 = local_t2p_l463103_95030fa050_20
        value_61 = _Cell(value_60)
        value_62 = unit_96d395590d09.fn_resource_0_mjs_t2p_ctor_4638576____8ae7c61f64(state, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_56, value_57, value_59, value_61, True)
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_4656504____05fe423581 = False
def fn_resource_0_mjs_t2p_fn_4656504____05fe423581(state, local_t2p_l464931_a83ff25807_0, local_t2p_l464932_eea928854b_1, local_t2p_l464933_73a32dc187_2, local_t2p_l464934_802bfe3712_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_4656504____05fe423581"
    if not _by_value:
        local_t2p_l464931_a83ff25807_0 = local_t2p_l464931_a83ff25807_0._value if not local_t2p_l464931_a83ff25807_0._state else local_t2p_l464931_a83ff25807_0.get()
    global _linked_fn_resource_0_mjs_t2p_fn_4656504____05fe423581, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_fn_4656504____05fe423581:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_fn_4656504____05fe423581 = True
    try:
        value_5 = local_t2p_l464931_a83ff25807_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_4745437____63a6c1f371 = False
def fn_resource_0_mjs_t2p_call_4745437____63a6c1f371(state, local_t2p_l476795_d46e4f62cb_0, local_t2p_l476796_4515a264e7_1, local_t2p_l476797_2a4e62d116_2, local_t2p_l476798_86d0dcdefd_3, local_t2p_l476799_63d48ea7bd_4, local_t2p_l476800_86936f0b56_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_4745437____63a6c1f371"
    if not _by_value:
        local_t2p_l476795_d46e4f62cb_0 = local_t2p_l476795_d46e4f62cb_0._value if not local_t2p_l476795_d46e4f62cb_0._state else local_t2p_l476795_d46e4f62cb_0.get()
        local_t2p_l476796_4515a264e7_1 = local_t2p_l476796_4515a264e7_1._value if not local_t2p_l476796_4515a264e7_1._state else local_t2p_l476796_4515a264e7_1.get()
        local_t2p_l476797_2a4e62d116_2 = local_t2p_l476797_2a4e62d116_2._value if not local_t2p_l476797_2a4e62d116_2._state else local_t2p_l476797_2a4e62d116_2.get()
        local_t2p_l476798_86d0dcdefd_3 = local_t2p_l476798_86d0dcdefd_3._value if not local_t2p_l476798_86d0dcdefd_3._state else local_t2p_l476798_86d0dcdefd_3.get()
        local_t2p_l476800_86936f0b56_5 = local_t2p_l476800_86936f0b56_5._value if not local_t2p_l476800_86936f0b56_5._state else local_t2p_l476800_86936f0b56_5.get()
    global _linked_fn_resource_0_mjs_t2p_call_4745437____63a6c1f371, unit_51fda80c043a, unit_b564baa85ca4
    if not _linked_fn_resource_0_mjs_t2p_call_4745437____63a6c1f371:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f3 as unit_b564baa85ca4
        _linked_fn_resource_0_mjs_t2p_call_4745437____63a6c1f371 = True
    try:
        value_7 = local_t2p_l476795_d46e4f62cb_0
        value_8 = local_t2p_l476796_4515a264e7_1
        value_9 = local_t2p_l476800_86936f0b56_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l476797_2a4e62d116_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l476798_86d0dcdefd_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l476800_86936f0b56_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_b564baa85ca4.fn_resource_0_mjs_t2p_fn_4745437____3f2900adfa(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5110052____7efdd82e00 = False
def fn_resource_0_mjs_t2p_call_5110052____7efdd82e00(state, local_t2p_l484114_ed4206afb8_0, local_t2p_l484115_42ec23e5ea_1, local_t2p_l484116_0269f5567a_2, local_t2p_l484117_05f8ec413a_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5110052____7efdd82e00"
    if not _by_value:
        local_t2p_l484114_ed4206afb8_0 = local_t2p_l484114_ed4206afb8_0._value if not local_t2p_l484114_ed4206afb8_0._state else local_t2p_l484114_ed4206afb8_0.get()
        local_t2p_l484115_42ec23e5ea_1 = local_t2p_l484115_42ec23e5ea_1._value if not local_t2p_l484115_42ec23e5ea_1._state else local_t2p_l484115_42ec23e5ea_1.get()
        local_t2p_l484117_05f8ec413a_3 = local_t2p_l484117_05f8ec413a_3._value if not local_t2p_l484117_05f8ec413a_3._state else local_t2p_l484117_05f8ec413a_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_5110052____7efdd82e00, unit_51fda80c043a, unit_90633964e500
    if not _linked_fn_resource_0_mjs_t2p_call_5110052____7efdd82e00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c0 as unit_90633964e500
        _linked_fn_resource_0_mjs_t2p_call_5110052____7efdd82e00 = True
    try:
        value_5 = local_t2p_l484117_05f8ec413a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l484114_ed4206afb8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l484115_42ec23e5ea_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l484117_05f8ec413a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l484117_05f8ec413a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l484117_05f8ec413a_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l484117_05f8ec413a_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_90633964e500.fn_resource_0_mjs_t2p_fn_5110052____78a93fcfa4(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5119775____1a2414eb79 = False
def fn_resource_0_mjs_t2p_call_5119775____1a2414eb79(state, local_t2p_l485373_b36ec23f7d_0, local_t2p_l485374_0663fe94a4_1, local_t2p_l485375_8bcc3c867b_2, local_t2p_l485376_862b9a454d_3, local_t2p_l485377_0fae5a1ff0_4, local_t2p_l485378_5d69942c06_5, local_t2p_l485379_655446ec8d_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5119775____1a2414eb79"
    if not _by_value:
        local_t2p_l485373_b36ec23f7d_0 = local_t2p_l485373_b36ec23f7d_0._value if not local_t2p_l485373_b36ec23f7d_0._state else local_t2p_l485373_b36ec23f7d_0.get()
        local_t2p_l485374_0663fe94a4_1 = local_t2p_l485374_0663fe94a4_1._value if not local_t2p_l485374_0663fe94a4_1._state else local_t2p_l485374_0663fe94a4_1.get()
        local_t2p_l485375_8bcc3c867b_2 = local_t2p_l485375_8bcc3c867b_2._value if not local_t2p_l485375_8bcc3c867b_2._state else local_t2p_l485375_8bcc3c867b_2.get()
        local_t2p_l485376_862b9a454d_3 = local_t2p_l485376_862b9a454d_3._value if not local_t2p_l485376_862b9a454d_3._state else local_t2p_l485376_862b9a454d_3.get()
        local_t2p_l485377_0fae5a1ff0_4 = local_t2p_l485377_0fae5a1ff0_4._value if not local_t2p_l485377_0fae5a1ff0_4._state else local_t2p_l485377_0fae5a1ff0_4.get()
        local_t2p_l485379_655446ec8d_6 = local_t2p_l485379_655446ec8d_6._value if not local_t2p_l485379_655446ec8d_6._state else local_t2p_l485379_655446ec8d_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_5119775____1a2414eb79, unit_0c0ecb8d3699
    if not _linked_fn_resource_0_mjs_t2p_call_5119775____1a2414eb79:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9d as unit_0c0ecb8d3699
        _linked_fn_resource_0_mjs_t2p_call_5119775____1a2414eb79 = True
    try:
        value_8 = local_t2p_l485373_b36ec23f7d_0
        value_9 = local_t2p_l485374_0663fe94a4_1
        value_10 = local_t2p_l485375_8bcc3c867b_2
        value_11 = local_t2p_l485379_655446ec8d_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l485376_862b9a454d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l485377_0fae5a1ff0_4
        value_16 = _Cell(value_15)
        value_17 = unit_0c0ecb8d3699.fn_resource_0_mjs_t2p_fn_5119775____ec1342919c(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5159779____af2daaac57 = False
def fn_resource_0_mjs_t2p_fn_5159779____af2daaac57(state, local_t2p_l487346_2a0d54e18e_0, local_t2p_l487347_46f8a32867_1, local_t2p_l487348_61d49d586f_2, local_t2p_l487349_249c270f97_3, local_t2p_l487350_d77814bc98_4, local_t2p_l487351_8528de2e17_5, local_t2p_l487352_b2916991a8_6, local_t2p_l487353_0c977b02ea_7, local_t2p_l487354_8f95c3f50b_8, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5159779____af2daaac57"
    if not _by_value:
        local_t2p_l487346_2a0d54e18e_0 = local_t2p_l487346_2a0d54e18e_0._value if not local_t2p_l487346_2a0d54e18e_0._state else local_t2p_l487346_2a0d54e18e_0.get()
        local_t2p_l487347_46f8a32867_1 = local_t2p_l487347_46f8a32867_1._value if not local_t2p_l487347_46f8a32867_1._state else local_t2p_l487347_46f8a32867_1.get()
        local_t2p_l487348_61d49d586f_2 = local_t2p_l487348_61d49d586f_2._value if not local_t2p_l487348_61d49d586f_2._state else local_t2p_l487348_61d49d586f_2.get()
        local_t2p_l487349_249c270f97_3 = local_t2p_l487349_249c270f97_3._value if not local_t2p_l487349_249c270f97_3._state else local_t2p_l487349_249c270f97_3.get()
        local_t2p_l487353_0c977b02ea_7 = local_t2p_l487353_0c977b02ea_7._value if not local_t2p_l487353_0c977b02ea_7._state else local_t2p_l487353_0c977b02ea_7.get()
        local_t2p_l487354_8f95c3f50b_8 = local_t2p_l487354_8f95c3f50b_8._value if not local_t2p_l487354_8f95c3f50b_8._state else local_t2p_l487354_8f95c3f50b_8.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5159779____af2daaac57, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_5159779____af2daaac57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_5159779____af2daaac57 = True
    try:
        value_10 = 0.0
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
        value_12 = local_t2p_l487346_2a0d54e18e_0
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "jsx", True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = "dd"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = _Cell(value_18)
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l487355_e6b05d8bdf_20 = value_20
        value_22 = local_t2p_l487355_e6b05d8bdf_20
        value_23 = local_t2p_l487347_46f8a32867_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "sectionNotice", True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "className", value_25, True)
        value_27 = local_t2p_l487355_e6b05d8bdf_20
        value_28 = True
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "data-system-notice", value_29, True)
        value_31 = local_t2p_l487355_e6b05d8bdf_20
        value_32 = local_t2p_l487348_61d49d586f_2
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l487353_0c977b02ea_7
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l487349_249c270f97_3
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_36, value_38], 2)
        local_t2p_l487356_9ec1705453_39 = _Cell(value_39)
        value_41 = local_t2p_l487356_9ec1705453_39
        value_42 = value_41
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_42, "boundedText", True, True)
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "children", value_43, True)
        value_45 = local_t2p_l487355_e6b05d8bdf_20
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l487354_8f95c3f50b_8
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_19, value_47, value_49], 3)
        local_t2p_l487357_8beab552b0_50 = _Cell(value_50)
        value_52 = local_t2p_l487357_8beab552b0_50
        value_53 = value_52
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_53, "", False, True)
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5176812____d985dac2b8 = False
def fn_resource_0_mjs_t2p_fn_5176812____d985dac2b8(state, local_t2p_l488451_b1eb07af35_0, local_t2p_l488452_96ea2a3355_1, local_t2p_l488453_fee230e699_2, local_t2p_l488454_1f38329936_3, local_t2p_l488455_486e35a3ff_4, local_t2p_l488456_8c04c3f701_5, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5176812____d985dac2b8"
    if not _by_value:
        local_t2p_l488451_b1eb07af35_0 = local_t2p_l488451_b1eb07af35_0._value if not local_t2p_l488451_b1eb07af35_0._state else local_t2p_l488451_b1eb07af35_0.get()
        local_t2p_l488452_96ea2a3355_1 = local_t2p_l488452_96ea2a3355_1._value if not local_t2p_l488452_96ea2a3355_1._state else local_t2p_l488452_96ea2a3355_1.get()
        local_t2p_l488456_8c04c3f701_5 = local_t2p_l488456_8c04c3f701_5._value if not local_t2p_l488456_8c04c3f701_5._state else local_t2p_l488456_8c04c3f701_5.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5176812____d985dac2b8, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_5176812____d985dac2b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_5176812____d985dac2b8 = True
    try:
        value_7 = local_t2p_l488456_8c04c3f701_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "deadline", True)
        value_9 = local_t2p_l488451_b1eb07af35_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l488457_a750e89cc5_13 = value_13
        value_15 = local_t2p_l488457_a750e89cc5_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l488456_8c04c3f701_5
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "seconds", True)
            value_20 = local_t2p_l488452_96ea2a3355_1
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_21, True)
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            value_17 = value_24
        else:
            value_25 = local_t2p_l488457_a750e89cc5_13
            value_17 = value_25
        value_26 = value_17
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_29 = local_t2p_l488456_8c04c3f701_5
            value_28 = value_29
        else:
            value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l488458_d4afd65cb9_30 = value_30
            value_32 = local_t2p_l488458_d4afd65cb9_30
            value_33 = local_t2p_l488451_b1eb07af35_0
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
            value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "deadline", value_34, True)
            value_36 = local_t2p_l488458_d4afd65cb9_30
            value_37 = local_t2p_l488452_96ea2a3355_1
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "seconds", value_38, True)
            value_40 = local_t2p_l488458_d4afd65cb9_30
            value_41 = value_40
            value_28 = value_41
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5473691____8835c80b07 = False
def fn_resource_0_mjs_t2p_fn_5473691____8835c80b07(state, local_t2p_l497045_f0935cfc69_0, local_t2p_l497046_c3611c5667_1, local_t2p_l497047_a95da7c4f8_2, local_t2p_l497048_f5bc99cd76_3, local_t2p_l497049_ac544ddf8f_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5473691____8835c80b07"
    if not _by_value:
        local_t2p_l497049_ac544ddf8f_4 = local_t2p_l497049_ac544ddf8f_4._value if not local_t2p_l497049_ac544ddf8f_4._state else local_t2p_l497049_ac544ddf8f_4.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5473691____8835c80b07, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9336e19af9f6, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_5473691____8835c80b07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0c as unit_9336e19af9f6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_5473691____8835c80b07 = True
    try:
        value_6 = local_t2p_l497049_ac544ddf8f_4
        local_t2p_l497050_5885878594_6 = value_6
        value_8 = local_t2p_l497050_5885878594_6
        value_9 = "filter"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l497051_5c50167ed0_11 = value_11
        value_13 = local_t2p_l497050_5885878594_6
        value_14 = local_t2p_l497051_5c50167ed0_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l497052_35c96ce484_15 = value_15
        value_17 = local_t2p_l497052_35c96ce484_15
        value_18 = local_t2p_l497050_5885878594_6
        value_19 = local_t2p_l497051_5c50167ed0_11
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9336e19af9f6.fn_resource_0_mjs_t2p_call_5473743____c38a466616(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(unit_9336e19af9f6.fn_resource_0_mjs_t2p_call_5473743____c38a466616, invoke, clone, state._function_code(unit_9336e19af9f6.fn_resource_0_mjs_t2p_call_5473743____c38a466616), (state, ))
        value_21 = value_20()
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "block=>block!==void 0", False, True, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l497053_9c4a5a5651_24 = _Cell(value_24)
        value_26 = local_t2p_l497053_9c4a5a5651_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_27, True)
        value_29 = value_28
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5516973____be8b9c827b = False
def fn_resource_0_mjs_t2p_fn_5516973____be8b9c827b(state, local_t2p_l498615_b40478785a_0, local_t2p_l498616_705c2cf983_1, local_t2p_l498617_a0d54df956_2, local_t2p_l498618_35d9783705_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5516973____be8b9c827b"
    if not _by_value:
        local_t2p_l498618_35d9783705_3 = local_t2p_l498618_35d9783705_3._value if not local_t2p_l498618_35d9783705_3._state else local_t2p_l498618_35d9783705_3.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5516973____be8b9c827b, unit_a3f5c78ce292
    if not _linked_fn_resource_0_mjs_t2p_fn_5516973____be8b9c827b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_resource_0_mjs_t2p_fn_5516973____be8b9c827b = True
    try:
        value_5 = local_t2p_l498618_35d9783705_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "id", True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5533099____429aecedf8 = False
def fn_resource_0_mjs_t2p_call_5533099____429aecedf8(state, local_t2p_l499547_e0f56a10cd_0, local_t2p_l499548_45df69dde8_1, local_t2p_l499549_3ea24acf31_2, local_t2p_l499550_0d2ac2850a_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5533099____429aecedf8"
    if not _by_value:
        local_t2p_l499547_e0f56a10cd_0 = local_t2p_l499547_e0f56a10cd_0._value if not local_t2p_l499547_e0f56a10cd_0._state else local_t2p_l499547_e0f56a10cd_0.get()
        local_t2p_l499548_45df69dde8_1 = local_t2p_l499548_45df69dde8_1._value if not local_t2p_l499548_45df69dde8_1._state else local_t2p_l499548_45df69dde8_1.get()
        local_t2p_l499549_3ea24acf31_2 = local_t2p_l499549_3ea24acf31_2._value if not local_t2p_l499549_3ea24acf31_2._state else local_t2p_l499549_3ea24acf31_2.get()
        local_t2p_l499550_0d2ac2850a_3 = local_t2p_l499550_0d2ac2850a_3._value if not local_t2p_l499550_0d2ac2850a_3._state else local_t2p_l499550_0d2ac2850a_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_5533099____429aecedf8, unit_51fda80c043a, unit_9df4ba2b2de5
    if not _linked_fn_resource_0_mjs_t2p_call_5533099____429aecedf8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_27 as unit_9df4ba2b2de5
        _linked_fn_resource_0_mjs_t2p_call_5533099____429aecedf8 = True
    try:
        value_5 = local_t2p_l499550_0d2ac2850a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l499547_e0f56a10cd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l499548_45df69dde8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l499549_3ea24acf31_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l499550_0d2ac2850a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l499550_0d2ac2850a_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l499550_0d2ac2850a_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = unit_9df4ba2b2de5.fn_resource_0_mjs_t2p_fn_5533099____51140a9578(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5566228____88c9e02efd = False
def fn_resource_0_mjs_t2p_fn_5566228____88c9e02efd(state, local_t2p_l501397_d0a60ab02a_0, local_t2p_l501398_9d141c550c_1, local_t2p_l501399_6f1905d777_2, local_t2p_l501400_1fa4d1170d_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5566228____88c9e02efd"
    if not _by_value:
        local_t2p_l501400_1fa4d1170d_3 = local_t2p_l501400_1fa4d1170d_3._value if not local_t2p_l501400_1fa4d1170d_3._state else local_t2p_l501400_1fa4d1170d_3.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5566228____88c9e02efd, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_5566228____88c9e02efd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_5566228____88c9e02efd = True
    try:
        value_5 = local_t2p_l501400_1fa4d1170d_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "kind", True)
        value_7 = "context"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5189930____bf9903fc5b = False
def fn_resource_0_mjs_t2p_fn_5189930____bf9903fc5b(state, local_t2p_l509285_e28ed5016b_0, local_t2p_l509286_de4b05ffcd_1, local_t2p_l509287_ddd08bccdb_2, local_t2p_l509288_7cce243cf3_3, local_t2p_l509289_8e51a07635_4, local_t2p_l509290_d7df329182_5, local_t2p_l509291_00f70b6dcf_6, local_t2p_l509292_177319af0d_7, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5189930____bf9903fc5b"
    if not _by_value:
        local_t2p_l509285_e28ed5016b_0 = local_t2p_l509285_e28ed5016b_0._value if not local_t2p_l509285_e28ed5016b_0._state else local_t2p_l509285_e28ed5016b_0.get()
        local_t2p_l509286_de4b05ffcd_1 = local_t2p_l509286_de4b05ffcd_1._value if not local_t2p_l509286_de4b05ffcd_1._state else local_t2p_l509286_de4b05ffcd_1.get()
        local_t2p_l509287_ddd08bccdb_2 = local_t2p_l509287_ddd08bccdb_2._value if not local_t2p_l509287_ddd08bccdb_2._state else local_t2p_l509287_ddd08bccdb_2.get()
        local_t2p_l509288_7cce243cf3_3 = local_t2p_l509288_7cce243cf3_3._value if not local_t2p_l509288_7cce243cf3_3._state else local_t2p_l509288_7cce243cf3_3.get()
        local_t2p_l509289_8e51a07635_4 = local_t2p_l509289_8e51a07635_4._value if not local_t2p_l509289_8e51a07635_4._state else local_t2p_l509289_8e51a07635_4.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5189930____bf9903fc5b, unit_51fda80c043a, unit_6d4e718b604d, unit_7b3fe7ddb961, unit_7d7b716f6bfb, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_5189930____bf9903fc5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e3 as unit_6d4e718b604d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a7 as unit_7d7b716f6bfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_5189930____bf9903fc5b = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "timer", False, True)
        local_t2p_l509293_2bd6a1823d_9 = value_9
        value_11 = local_t2p_l509286_de4b05ffcd_1
        value_12 = 0.0
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = value_14
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        local_t2p_l509294_6b1da132da_18 = _Cell(value_18)
        while True:
            value_20 = True
            if not value_20:
                break
            try:
                value_21 = local_t2p_l509294_6b1da132da_18._value if not local_t2p_l509294_6b1da132da_18._state else local_t2p_l509294_6b1da132da_18.get()
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
                value_23 = not (value_22)
                if value_23:
                    value_24 = local_t2p_l509287_ddd08bccdb_2
                    local_t2p_l509294_6b1da132da_18._value = value_24
                    local_t2p_l509294_6b1da132da_18._state = 0
                else:
                    raise _Break()
                value_25 = local_t2p_l509294_6b1da132da_18._value if not local_t2p_l509294_6b1da132da_18._state else local_t2p_l509294_6b1da132da_18.get()
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
                value_27 = not (value_26)
                if value_27:
                    value_28 = local_t2p_l509288_7cce243cf3_3
                    local_t2p_l509294_6b1da132da_18._value = value_28
                    local_t2p_l509294_6b1da132da_18._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_29 = local_t2p_l509294_6b1da132da_18._value if not local_t2p_l509294_6b1da132da_18._state else local_t2p_l509294_6b1da132da_18.get()
        value_30 = value_29
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l509289_8e51a07635_4
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
        local_t2p_l509295_c5e8563263_36 = value_36
        value_38 = local_t2p_l509295_c5e8563263_36
        value_39 = "now"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l509296_71f16366bb_41 = value_41
        value_43 = local_t2p_l509295_c5e8563263_36
        value_44 = local_t2p_l509296_71f16366bb_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l509297_ee6b1a834a_45 = value_45
        value_47 = local_t2p_l509297_ee6b1a834a_45
        value_48 = local_t2p_l509295_c5e8563263_36
        value_49 = local_t2p_l509296_71f16366bb_41
        value_50 = _Vector([], 0)
        local_t2p_l509298_747373f0b4_50 = _Cell(value_50)
        value_52 = local_t2p_l509298_747373f0b4_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_53, True)
        value_55 = value_54
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l509299_f4f1df0740_57 = _Cell(value_57)
        value_59 = local_t2p_l509299_f4f1df0740_57
        value_60 = value_59
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_60, "setNow", True, True)
        value_62 = local_t2p_l509293_2bd6a1823d_9
        value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "setInterval", True, True)
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_65 = local_t2p_l509289_8e51a07635_4
        value_66 = _Cell(value_65)
        def value_67(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_7d7b716f6bfb.fn_resource_0_mjs_t2p_call_5190024____9108ad5da9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                return value_67(value_69)
            return _Function(unit_7d7b716f6bfb.fn_resource_0_mjs_t2p_call_5190024____9108ad5da9, invoke, clone, state._function_code(unit_7d7b716f6bfb.fn_resource_0_mjs_t2p_call_5190024____9108ad5da9), (state, capture0,))
        value_70 = value_67(value_66)
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{setNow(Date.now())}", False, True, value_70, True)
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l509285_e28ed5016b_0
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_72, value_75], 2)
        local_t2p_l509300_57f8209981_76 = _Cell(value_76)
        value_78 = local_t2p_l509300_57f8209981_76
        value_79 = value_78
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_63, value_64, value_79, "setInterval", True, True)
        value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_80, True)
        value_82 = local_t2p_l509293_2bd6a1823d_9
        value_83 = _Cell(value_82)
        def value_84(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_6d4e718b604d.fn_resource_0_mjs_t2p_call_5190083____978809e75e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                return value_84(value_86)
            return _Function(unit_6d4e718b604d.fn_resource_0_mjs_t2p_call_5190083____978809e75e, invoke, clone, state._function_code(unit_6d4e718b604d.fn_resource_0_mjs_t2p_call_5190083____978809e75e), (state, capture0,))
        value_87 = value_84(value_83)
        value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{clearInterval(timer)}", False, True, value_87, True)
        return value_88
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_89
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5734515____b880340475 = False
def fn_resource_0_mjs_t2p_call_5734515____b880340475(state, local_t2p_l530318_b697697659_0, local_t2p_l530319_7ced6a25a9_1, local_t2p_l530320_04fc2a7b44_2, local_t2p_l530321_23545b43df_3, local_t2p_l530322_636ce806e4_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5734515____b880340475"
    if not _by_value:
        local_t2p_l530318_b697697659_0 = local_t2p_l530318_b697697659_0._value if not local_t2p_l530318_b697697659_0._state else local_t2p_l530318_b697697659_0.get()
        local_t2p_l530319_7ced6a25a9_1 = local_t2p_l530319_7ced6a25a9_1._value if not local_t2p_l530319_7ced6a25a9_1._state else local_t2p_l530319_7ced6a25a9_1.get()
        local_t2p_l530320_04fc2a7b44_2 = local_t2p_l530320_04fc2a7b44_2._value if not local_t2p_l530320_04fc2a7b44_2._state else local_t2p_l530320_04fc2a7b44_2.get()
        local_t2p_l530322_636ce806e4_4 = local_t2p_l530322_636ce806e4_4._value if not local_t2p_l530322_636ce806e4_4._state else local_t2p_l530322_636ce806e4_4.get()
    global _linked_fn_resource_0_mjs_t2p_call_5734515____b880340475, unit_b99f70540f1b
    if not _linked_fn_resource_0_mjs_t2p_call_5734515____b880340475:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_ac as unit_b99f70540f1b
        _linked_fn_resource_0_mjs_t2p_call_5734515____b880340475 = True
    try:
        value_6 = local_t2p_l530318_b697697659_0
        value_7 = local_t2p_l530322_636ce806e4_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l530319_7ced6a25a9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l530320_04fc2a7b44_2
        value_12 = _Cell(value_11)
        value_13 = unit_b99f70540f1b.fn_resource_0_mjs_t2p_fn_5734515____2991870d6d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5835768____dbeee164b9 = False
def fn_resource_0_mjs_t2p_call_5835768____dbeee164b9(state, local_t2p_l536893_26d80a9d7d_0, local_t2p_l536894_6ab9bbf583_1, local_t2p_l536895_c067689cbb_2, local_t2p_l536896_a00a84d6c5_3, local_t2p_l536897_fe30061609_4, local_t2p_l536898_b11a22dae1_5, local_t2p_l536899_14aab92155_6, local_t2p_l536900_c551b30f7b_7, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5835768____dbeee164b9"
    if not _by_value:
        local_t2p_l536893_26d80a9d7d_0 = local_t2p_l536893_26d80a9d7d_0._value if not local_t2p_l536893_26d80a9d7d_0._state else local_t2p_l536893_26d80a9d7d_0.get()
        local_t2p_l536894_6ab9bbf583_1 = local_t2p_l536894_6ab9bbf583_1._value if not local_t2p_l536894_6ab9bbf583_1._state else local_t2p_l536894_6ab9bbf583_1.get()
        local_t2p_l536895_c067689cbb_2 = local_t2p_l536895_c067689cbb_2._value if not local_t2p_l536895_c067689cbb_2._state else local_t2p_l536895_c067689cbb_2.get()
        local_t2p_l536896_a00a84d6c5_3 = local_t2p_l536896_a00a84d6c5_3._value if not local_t2p_l536896_a00a84d6c5_3._state else local_t2p_l536896_a00a84d6c5_3.get()
        local_t2p_l536897_fe30061609_4 = local_t2p_l536897_fe30061609_4._value if not local_t2p_l536897_fe30061609_4._state else local_t2p_l536897_fe30061609_4.get()
        local_t2p_l536898_b11a22dae1_5 = local_t2p_l536898_b11a22dae1_5._value if not local_t2p_l536898_b11a22dae1_5._state else local_t2p_l536898_b11a22dae1_5.get()
        local_t2p_l536900_c551b30f7b_7 = local_t2p_l536900_c551b30f7b_7._value if not local_t2p_l536900_c551b30f7b_7._state else local_t2p_l536900_c551b30f7b_7.get()
    global _linked_fn_resource_0_mjs_t2p_call_5835768____dbeee164b9, unit_1f18a22b6a4f, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_5835768____dbeee164b9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7c as unit_1f18a22b6a4f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_5835768____dbeee164b9 = True
    try:
        value_9 = local_t2p_l536893_26d80a9d7d_0
        value_10 = local_t2p_l536894_6ab9bbf583_1
        value_11 = local_t2p_l536895_c067689cbb_2
        value_12 = local_t2p_l536896_a00a84d6c5_3
        value_13 = local_t2p_l536900_c551b30f7b_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l536897_fe30061609_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l536898_b11a22dae1_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l536900_c551b30f7b_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_1f18a22b6a4f.fn_resource_0_mjs_t2p_fn_5835768____03acbe72b2(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5836530____e11ace3db0 = False
def fn_resource_0_mjs_t2p_fn_5836530____e11ace3db0(state, local_t2p_l536901_76392a38ff_0, local_t2p_l536902_a8a42ee9cf_1, local_t2p_l536903_434366d053_2, local_t2p_l536904_45322699bf_3, local_t2p_l536905_631381d5c4_4, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5836530____e11ace3db0"
    if not _by_value:
        local_t2p_l536901_76392a38ff_0 = local_t2p_l536901_76392a38ff_0._value if not local_t2p_l536901_76392a38ff_0._state else local_t2p_l536901_76392a38ff_0.get()
        local_t2p_l536902_a8a42ee9cf_1 = local_t2p_l536902_a8a42ee9cf_1._value if not local_t2p_l536902_a8a42ee9cf_1._state else local_t2p_l536902_a8a42ee9cf_1.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5836530____e11ace3db0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_5836530____e11ace3db0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_5836530____e11ace3db0 = True
    try:
        value_6 = local_t2p_l536902_a8a42ee9cf_1
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l536901_76392a38ff_0
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "id", True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l536906_ef498600c8_11 = _Cell(value_11)
        value_13 = local_t2p_l536906_ef498600c8_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_14, "onOpen", True, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5845846____512cf27b29 = False
def fn_resource_0_mjs_t2p_fn_5845846____512cf27b29(state, local_t2p_l537903_8ea333245e_0, local_t2p_l537904_7d4eb60ae2_1, local_t2p_l537905_17a2a74eeb_2, local_t2p_l537906_84e0bac582_3, local_t2p_l537907_a170331233_4, local_t2p_l537908_6e2ca47165_5, local_t2p_l537909_a8e6aaafa7_6, local_t2p_l537910_221656f701_7, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5845846____512cf27b29"
    if not _by_value:
        local_t2p_l537903_8ea333245e_0 = local_t2p_l537903_8ea333245e_0._value if not local_t2p_l537903_8ea333245e_0._state else local_t2p_l537903_8ea333245e_0.get()
        local_t2p_l537904_7d4eb60ae2_1 = local_t2p_l537904_7d4eb60ae2_1._value if not local_t2p_l537904_7d4eb60ae2_1._state else local_t2p_l537904_7d4eb60ae2_1.get()
        local_t2p_l537905_17a2a74eeb_2 = local_t2p_l537905_17a2a74eeb_2._value if not local_t2p_l537905_17a2a74eeb_2._state else local_t2p_l537905_17a2a74eeb_2.get()
        local_t2p_l537910_221656f701_7 = local_t2p_l537910_221656f701_7._value if not local_t2p_l537910_221656f701_7._state else local_t2p_l537910_221656f701_7.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5845846____512cf27b29, unit_07ca74ef2e24, unit_1f4f780fba41, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e04c08124d6b, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_5845846____512cf27b29:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_08 as unit_07ca74ef2e24
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_65 as unit_1f4f780fba41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f5 as unit_e04c08124d6b
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_5845846____512cf27b29 = True
    try:
        value_9 = local_t2p_l537910_221656f701_7
        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_9, True)
        local_t2p_l537911_bf54eb1552_10 = value_10
        value_12 = local_t2p_l537911_bf54eb1552_10
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "t", True)
        local_t2p_l537912_fe74a79b19_13 = value_13
        value_15 = local_t2p_l537911_bf54eb1552_10
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prompt", True)
        local_t2p_l537913_39751b0270_16 = value_16
        value_18 = local_t2p_l537911_bf54eb1552_10
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "flowAvailable", True)
        local_t2p_l537914_e598b81fc9_19 = value_19
        value_21 = local_t2p_l537911_bf54eb1552_10
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "onAnswer", True)
        local_t2p_l537915_8ccf77d802_22 = value_22
        value_24 = local_t2p_l537911_bf54eb1552_10
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "onChooseAgain", True)
        local_t2p_l537916_7ebad23e17_25 = value_25
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "decline", False, True)
        local_t2p_l537917_c5ea87b3e5_27 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "accept", False, True)
        local_t2p_l537918_e2b42ff463_29 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "chooseAgain", False, True)
        local_t2p_l537919_2417865413_31 = value_31
        value_33 = local_t2p_l537917_c5ea87b3e5_27
        value_34 = 0.0
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
        value_36 = local_t2p_l537903_8ea333245e_0
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "useCallback", True)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_41 = local_t2p_l537915_8ccf77d802_22
        value_42 = _Cell(value_41)
        def value_43(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_e04c08124d6b.fn_resource_0_mjs_t2p_call_5845955____d63e82c5d4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                return value_43(value_46)
            return _Function(unit_e04c08124d6b.fn_resource_0_mjs_t2p_call_5845955____d63e82c5d4, invoke, clone, state._function_code(unit_e04c08124d6b.fn_resource_0_mjs_t2p_call_5845955____d63e82c5d4), (state, capture0,))
        value_47 = value_43(value_42)
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{onAnswer(false)}", False, True, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l537915_8ccf77d802_22
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l537920_d40d2ddf2f_52 = _Cell(value_52)
        value_54 = local_t2p_l537920_d40d2ddf2f_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_55, True)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_49, value_57], 2)
        local_t2p_l537921_b0453737ff_58 = _Cell(value_58)
        value_60 = local_t2p_l537921_b0453737ff_58
        value_61 = value_60
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_61, "", False, True)
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_62, True)
        value_64 = local_t2p_l537918_e2b42ff463_29
        value_65 = 0.0
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
        value_67 = local_t2p_l537903_8ea333245e_0
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "useCallback", True)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_72 = local_t2p_l537913_39751b0270_16
        value_73 = _Cell(value_72)
        value_74 = local_t2p_l537915_8ccf77d802_22
        value_75 = _Cell(value_74)
        def value_76(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_07ca74ef2e24.fn_resource_0_mjs_t2p_call_5846024____05df1b4bd4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_77 = capture0._value if not capture0._state else capture0.get()
                value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                value_79 = _Cell(value_78)
                value_80 = capture1._value if not capture1._state else capture1.get()
                value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                value_82 = _Cell(value_81)
                return value_76(value_79, value_82)
            return _Function(unit_07ca74ef2e24.fn_resource_0_mjs_t2p_call_5846024____05df1b4bd4, invoke, clone, state._function_code(unit_07ca74ef2e24.fn_resource_0_mjs_t2p_call_5846024____05df1b4bd4), (state, capture0, capture1,))
        value_83 = value_76(value_73, value_75)
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{onAnswer(prompt.accept())}", False, True, value_83, True)
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l537915_8ccf77d802_22
        value_87 = _Cell(value_86)
        value_88 = local_t2p_l537913_39751b0270_16
        value_89 = _Cell(value_88)
        value_90 = _Vector([value_87, value_89], 2)
        local_t2p_l537922_37a2047b49_90 = _Cell(value_90)
        value_92 = local_t2p_l537922_37a2047b49_90
        value_93 = value_92
        value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_93, True)
        value_95 = _Cell(value_94)
        value_96 = _Vector([value_85, value_95], 2)
        local_t2p_l537923_ebe77dcb84_96 = _Cell(value_96)
        value_98 = local_t2p_l537923_ebe77dcb84_96
        value_99 = value_98
        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_70, value_71, value_99, "", False, True)
        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_100, True)
        value_102 = local_t2p_l537919_2417865413_31
        value_103 = 0.0
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_103,))
        value_105 = local_t2p_l537903_8ea333245e_0
        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "useCallback", True)
        value_108 = value_107
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_110 = local_t2p_l537915_8ccf77d802_22
        value_111 = _Cell(value_110)
        value_112 = local_t2p_l537916_7ebad23e17_25
        value_113 = _Cell(value_112)
        def value_114(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_1f4f780fba41.fn_resource_0_mjs_t2p_call_5846115____a40dd747e5(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_115 = capture0._value if not capture0._state else capture0.get()
                value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                value_117 = _Cell(value_116)
                value_118 = capture1._value if not capture1._state else capture1.get()
                value_119 = _storage._copy_e18b50ad06c684(value_118, True)
                value_120 = _Cell(value_119)
                return value_114(value_117, value_120)
            return _Function(unit_1f4f780fba41.fn_resource_0_mjs_t2p_call_5846115____a40dd747e5, invoke, clone, state._function_code(unit_1f4f780fba41.fn_resource_0_mjs_t2p_call_5846115____a40dd747e5), (state, capture0, capture1,))
        value_121 = value_114(value_111, value_113)
        value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{onAnswer(false);onChooseAgain()}", False, True, value_121, True)
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l537915_8ccf77d802_22
        value_125 = _Cell(value_124)
        value_126 = local_t2p_l537916_7ebad23e17_25
        value_127 = _Cell(value_126)
        value_128 = _Vector([value_125, value_127], 2)
        local_t2p_l537924_a11e7faa02_128 = _Cell(value_128)
        value_130 = local_t2p_l537924_a11e7faa02_128
        value_131 = value_130
        value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_131, True)
        value_133 = _Cell(value_132)
        value_134 = _Vector([value_123, value_133], 2)
        local_t2p_l537925_b1a105e2f4_134 = _Cell(value_134)
        value_136 = local_t2p_l537925_b1a105e2f4_134
        value_137 = value_136
        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_108, value_109, value_137, "", False, True)
        value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_138, True)
        value_140 = 0.0
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_140,))
        value_142 = local_t2p_l537904_7d4eb60ae2_1
        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
        value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_143, "jsx", True)
        value_145 = value_144
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_147 = local_t2p_l537905_17a2a74eeb_2
        value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
        value_149 = _Cell(value_148)
        value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l537926_ffae51b40d_150 = value_150
        value_152 = local_t2p_l537926_ffae51b40d_150
        value_153 = local_t2p_l537912_fe74a79b19_13
        value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_152, "t", value_153, True)
        value_155 = local_t2p_l537926_ffae51b40d_150
        value_156 = local_t2p_l537912_fe74a79b19_13
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_158 = "installationDirectory.title"
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
        value_160 = _Cell(value_159)
        value_161 = _Vector([value_160], 1)
        local_t2p_l537927_d9c449d0a7_161 = _Cell(value_161)
        value_163 = local_t2p_l537927_d9c449d0a7_161
        value_164 = value_163
        value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_156, value_157, value_164, "t", True, True)
        value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "title", value_165, True)
        value_167 = local_t2p_l537926_ffae51b40d_150
        value_168 = local_t2p_l537913_39751b0270_16
        value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "pickedInFlow", True)
        value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_167, "chooseAgain", value_169, True)
        value_171 = local_t2p_l537926_ffae51b40d_150
        value_172 = local_t2p_l537914_e598b81fc9_19
        value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_171, "flowAvailable", value_172, True)
        value_174 = local_t2p_l537926_ffae51b40d_150
        value_175 = local_t2p_l537918_e2b42ff463_29
        value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175, True)
        value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_174, "onProceed", value_176, True)
        value_178 = local_t2p_l537926_ffae51b40d_150
        value_179 = local_t2p_l537919_2417865413_31
        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
        value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_178, "onChooseAgain", value_180, True)
        value_182 = local_t2p_l537926_ffae51b40d_150
        value_183 = local_t2p_l537917_c5ea87b3e5_27
        value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183, True)
        value_185 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_182, "onDecline", value_184, True)
        value_186 = local_t2p_l537926_ffae51b40d_150
        value_187 = value_186
        value_188 = _Cell(value_187)
        value_189 = _Vector([value_149, value_188], 2)
        local_t2p_l537928_42ef68e122_189 = _Cell(value_189)
        value_191 = local_t2p_l537928_42ef68e122_189
        value_192 = value_191
        value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_145, value_146, value_192, "", False, True)
        return value_193
        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_194
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5870953____e7e97e151f = False
def fn_resource_0_mjs_t2p_call_5870953____e7e97e151f(state, local_t2p_l540458_b774159f16_0, local_t2p_l540459_73d798c190_1, local_t2p_l540460_68261d85f9_2, local_t2p_l540461_3225962c8a_3, local_t2p_l540462_bd628602a7_4, local_t2p_l540463_acd3141ae4_5, local_t2p_l540464_f7d6f206ae_6, local_t2p_l540465_d4711d0ef4_7, local_t2p_l540466_70c9181af8_8, local_t2p_l540467_0d8190c0ef_9, local_t2p_l540468_2d251932c2_10, local_t2p_l540469_b87cb5df3f_11, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5870953____e7e97e151f"
    if not _by_value:
        local_t2p_l540458_b774159f16_0 = local_t2p_l540458_b774159f16_0._value if not local_t2p_l540458_b774159f16_0._state else local_t2p_l540458_b774159f16_0.get()
        local_t2p_l540459_73d798c190_1 = local_t2p_l540459_73d798c190_1._value if not local_t2p_l540459_73d798c190_1._state else local_t2p_l540459_73d798c190_1.get()
        local_t2p_l540460_68261d85f9_2 = local_t2p_l540460_68261d85f9_2._value if not local_t2p_l540460_68261d85f9_2._state else local_t2p_l540460_68261d85f9_2.get()
        local_t2p_l540461_3225962c8a_3 = local_t2p_l540461_3225962c8a_3._value if not local_t2p_l540461_3225962c8a_3._state else local_t2p_l540461_3225962c8a_3.get()
        local_t2p_l540462_bd628602a7_4 = local_t2p_l540462_bd628602a7_4._value if not local_t2p_l540462_bd628602a7_4._state else local_t2p_l540462_bd628602a7_4.get()
        local_t2p_l540463_acd3141ae4_5 = local_t2p_l540463_acd3141ae4_5._value if not local_t2p_l540463_acd3141ae4_5._state else local_t2p_l540463_acd3141ae4_5.get()
        local_t2p_l540464_f7d6f206ae_6 = local_t2p_l540464_f7d6f206ae_6._value if not local_t2p_l540464_f7d6f206ae_6._state else local_t2p_l540464_f7d6f206ae_6.get()
        local_t2p_l540465_d4711d0ef4_7 = local_t2p_l540465_d4711d0ef4_7._value if not local_t2p_l540465_d4711d0ef4_7._state else local_t2p_l540465_d4711d0ef4_7.get()
        local_t2p_l540466_70c9181af8_8 = local_t2p_l540466_70c9181af8_8._value if not local_t2p_l540466_70c9181af8_8._state else local_t2p_l540466_70c9181af8_8.get()
        local_t2p_l540467_0d8190c0ef_9 = local_t2p_l540467_0d8190c0ef_9._value if not local_t2p_l540467_0d8190c0ef_9._state else local_t2p_l540467_0d8190c0ef_9.get()
        local_t2p_l540469_b87cb5df3f_11 = local_t2p_l540469_b87cb5df3f_11._value if not local_t2p_l540469_b87cb5df3f_11._state else local_t2p_l540469_b87cb5df3f_11.get()
    global _linked_fn_resource_0_mjs_t2p_call_5870953____e7e97e151f, unit_a3b0d496aa1c
    if not _linked_fn_resource_0_mjs_t2p_call_5870953____e7e97e151f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a3 as unit_a3b0d496aa1c
        _linked_fn_resource_0_mjs_t2p_call_5870953____e7e97e151f = True
    try:
        value_13 = local_t2p_l540458_b774159f16_0
        value_14 = local_t2p_l540459_73d798c190_1
        value_15 = local_t2p_l540460_68261d85f9_2
        value_16 = local_t2p_l540461_3225962c8a_3
        value_17 = local_t2p_l540462_bd628602a7_4
        value_18 = local_t2p_l540463_acd3141ae4_5
        value_19 = local_t2p_l540464_f7d6f206ae_6
        value_20 = local_t2p_l540465_d4711d0ef4_7
        value_21 = local_t2p_l540469_b87cb5df3f_11
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l540466_70c9181af8_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l540467_0d8190c0ef_9
        value_26 = _Cell(value_25)
        value_27 = unit_a3b0d496aa1c.fn_resource_0_mjs_t2p_fn_5870953____8073ed80a1(state, value_13, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_22, value_24, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_fn_5874688____7b648cf370 = False
def fn_resource_0_mjs_t2p_fn_5874688____7b648cf370(state, local_t2p_l541063_dfd5fb1187_0, local_t2p_l541064_7add8f7689_1, local_t2p_l541065_0547164d15_2, local_t2p_l541066_c938da7fde_3, local_t2p_l541067_62b77311b4_4, local_t2p_l541068_a53c356adc_5, local_t2p_l541069_1e6ad197c5_6, local_t2p_l541070_a41d4deef1_7, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_fn_5874688____7b648cf370"
    if not _by_value:
        local_t2p_l541063_dfd5fb1187_0 = local_t2p_l541063_dfd5fb1187_0._value if not local_t2p_l541063_dfd5fb1187_0._state else local_t2p_l541063_dfd5fb1187_0.get()
        local_t2p_l541064_7add8f7689_1 = local_t2p_l541064_7add8f7689_1._value if not local_t2p_l541064_7add8f7689_1._state else local_t2p_l541064_7add8f7689_1.get()
        local_t2p_l541065_0547164d15_2 = local_t2p_l541065_0547164d15_2._value if not local_t2p_l541065_0547164d15_2._state else local_t2p_l541065_0547164d15_2.get()
        local_t2p_l541066_c938da7fde_3 = local_t2p_l541066_c938da7fde_3._value if not local_t2p_l541066_c938da7fde_3._state else local_t2p_l541066_c938da7fde_3.get()
        local_t2p_l541070_a41d4deef1_7 = local_t2p_l541070_a41d4deef1_7._value if not local_t2p_l541070_a41d4deef1_7._state else local_t2p_l541070_a41d4deef1_7.get()
    global _linked_fn_resource_0_mjs_t2p_fn_5874688____7b648cf370, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_5874688____7b648cf370:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_5874688____7b648cf370 = True
    try:
        value_9 = local_t2p_l541063_dfd5fb1187_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = local_t2p_l541064_7add8f7689_1
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = local_t2p_l541063_dfd5fb1187_0
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            value_22 = _Cell(value_21)
            value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l541071_267989b4b7_23 = value_23
            value_25 = local_t2p_l541071_267989b4b7_23
            value_26 = local_t2p_l541065_0547164d15_2
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "id", True)
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "id", value_27, True)
            value_29 = local_t2p_l541071_267989b4b7_23
            value_30 = local_t2p_l541066_c938da7fde_3
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_33 = local_t2p_l541070_a41d4deef1_7
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_34], 1)
            local_t2p_l541072_6d772bc30a_35 = _Cell(value_35)
            value_37 = local_t2p_l541072_6d772bc30a_35
            value_38 = value_37
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_38, "normalizeHalf", True, True)
            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "half", value_39, True)
            value_41 = local_t2p_l541071_267989b4b7_23
            value_42 = value_41
            value_43 = _Cell(value_42)
            value_44 = _Vector([value_22, value_43], 2)
            local_t2p_l541073_f66158e799_44 = _Cell(value_44)
            value_46 = local_t2p_l541073_f66158e799_44
            value_47 = value_46
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_47, "commitDrag", True, True)
        else:
            pass
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5879869____98a8224c29 = False
def fn_resource_0_mjs_t2p_call_5879869____98a8224c29(state, local_t2p_l541601_2bed407ba0_0, local_t2p_l541602_65e3107713_1, local_t2p_l541603_ff14ed0aac_2, local_t2p_l541604_a47a806075_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5879869____98a8224c29"
    if not _by_value:
        local_t2p_l541601_2bed407ba0_0 = local_t2p_l541601_2bed407ba0_0._value if not local_t2p_l541601_2bed407ba0_0._state else local_t2p_l541601_2bed407ba0_0.get()
        local_t2p_l541602_65e3107713_1 = local_t2p_l541602_65e3107713_1._value if not local_t2p_l541602_65e3107713_1._state else local_t2p_l541602_65e3107713_1.get()
        local_t2p_l541604_a47a806075_3 = local_t2p_l541604_a47a806075_3._value if not local_t2p_l541604_a47a806075_3._state else local_t2p_l541604_a47a806075_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_5879869____98a8224c29, unit_0f98704e6eb8, unit_51fda80c043a
    if not _linked_fn_resource_0_mjs_t2p_call_5879869____98a8224c29:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_bf as unit_0f98704e6eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_resource_0_mjs_t2p_call_5879869____98a8224c29 = True
    try:
        value_5 = local_t2p_l541604_a47a806075_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l541601_2bed407ba0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l541602_65e3107713_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l541604_a47a806075_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_0f98704e6eb8.fn_resource_0_mjs_t2p_fn_5879869____5de5789995(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5881744____e7ed773d13 = False
def fn_resource_0_mjs_t2p_call_5881744____e7ed773d13(state, local_t2p_l541810_f9a4e1b42a_0, local_t2p_l541811_c380d6f666_1, local_t2p_l541812_148f99423a_2, local_t2p_l541813_67fc8b0cbf_3, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5881744____e7ed773d13"
    if not _by_value:
        local_t2p_l541810_f9a4e1b42a_0 = local_t2p_l541810_f9a4e1b42a_0._value if not local_t2p_l541810_f9a4e1b42a_0._state else local_t2p_l541810_f9a4e1b42a_0.get()
        local_t2p_l541811_c380d6f666_1 = local_t2p_l541811_c380d6f666_1._value if not local_t2p_l541811_c380d6f666_1._state else local_t2p_l541811_c380d6f666_1.get()
        local_t2p_l541813_67fc8b0cbf_3 = local_t2p_l541813_67fc8b0cbf_3._value if not local_t2p_l541813_67fc8b0cbf_3._state else local_t2p_l541813_67fc8b0cbf_3.get()
    global _linked_fn_resource_0_mjs_t2p_call_5881744____e7ed773d13, unit_51fda80c043a, unit_efd327bed87f
    if not _linked_fn_resource_0_mjs_t2p_call_5881744____e7ed773d13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_75 as unit_efd327bed87f
        _linked_fn_resource_0_mjs_t2p_call_5881744____e7ed773d13 = True
    try:
        value_5 = local_t2p_l541813_67fc8b0cbf_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l541810_f9a4e1b42a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l541811_c380d6f666_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l541813_67fc8b0cbf_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_efd327bed87f.fn_resource_0_mjs_t2p_fn_5881744____00202b6a7e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_resource_0_mjs_t2p_call_5904153____f1b5b5c419 = False
def fn_resource_0_mjs_t2p_call_5904153____f1b5b5c419(state, local_t2p_l544636_20bb5f4e2e_0, local_t2p_l544637_81338b6cda_1, local_t2p_l544638_7a46d4be19_2, local_t2p_l544639_71e6249fb0_3, local_t2p_l544640_1ce5fb034c_4, local_t2p_l544641_e3f283412c_5, local_t2p_l544642_612b4216ba_6, _by_value=False):
    "Generated function: fn_resource_0_mjs_t2p_call_5904153____f1b5b5c419"
    if not _by_value:
        local_t2p_l544636_20bb5f4e2e_0 = local_t2p_l544636_20bb5f4e2e_0._value if not local_t2p_l544636_20bb5f4e2e_0._state else local_t2p_l544636_20bb5f4e2e_0.get()
        local_t2p_l544637_81338b6cda_1 = local_t2p_l544637_81338b6cda_1._value if not local_t2p_l544637_81338b6cda_1._state else local_t2p_l544637_81338b6cda_1.get()
        local_t2p_l544638_7a46d4be19_2 = local_t2p_l544638_7a46d4be19_2._value if not local_t2p_l544638_7a46d4be19_2._state else local_t2p_l544638_7a46d4be19_2.get()
        local_t2p_l544639_71e6249fb0_3 = local_t2p_l544639_71e6249fb0_3._value if not local_t2p_l544639_71e6249fb0_3._state else local_t2p_l544639_71e6249fb0_3.get()
        local_t2p_l544640_1ce5fb034c_4 = local_t2p_l544640_1ce5fb034c_4._value if not local_t2p_l544640_1ce5fb034c_4._state else local_t2p_l544640_1ce5fb034c_4.get()
        local_t2p_l544642_612b4216ba_6 = local_t2p_l544642_612b4216ba_6._value if not local_t2p_l544642_612b4216ba_6._state else local_t2p_l544642_612b4216ba_6.get()
    global _linked_fn_resource_0_mjs_t2p_call_5904153____f1b5b5c419, unit_51fda80c043a, unit_95dfefa0f13e
    if not _linked_fn_resource_0_mjs_t2p_call_5904153____f1b5b5c419:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b3 as unit_95dfefa0f13e
        _linked_fn_resource_0_mjs_t2p_call_5904153____f1b5b5c419 = True
    try:
        value_8 = local_t2p_l544636_20bb5f4e2e_0
        value_9 = local_t2p_l544637_81338b6cda_1
        value_10 = local_t2p_l544638_7a46d4be19_2
        value_11 = local_t2p_l544642_612b4216ba_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l544639_71e6249fb0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l544640_1ce5fb034c_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l544642_612b4216ba_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_95dfefa0f13e.fn_resource_0_mjs_t2p_fn_5904153____10d3392b34(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
