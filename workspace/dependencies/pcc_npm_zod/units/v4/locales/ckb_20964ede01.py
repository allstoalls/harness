# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_b51b9ecdc2(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f636b625f6a73_s7432705f7377697463685f627265616b5f32313338"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_b51b9ecdc2._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_b51b9ecdc2(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1d4b2db725.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: { unit: \"پیت\", verb: \"بێت\" },\n        file: { unit: \"بایت\", verb: \"بێت\" },\n        array: { unit: \"دانە\", verb: \"بێت\" },\n        set: { unit: \"دانە\", verb: \"بێت\" },\n        map: { unit: \"دانە\", verb: \"بێت\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"regex\",\n        email: \"ئیمەیڵ\",\n        url: \"بەستەر (URL)\",\n        emoji: \"ئیمۆجی\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ڕێکەوت و کات\",\n        date: \"ڕێکەوت\",\n        time: \"کات\",\n        duration: \"ماوە\",\n        ipv4: \"ناونیشانی IPv4\",\n        ipv6: \"ناونیشانی IPv6\",\n        mac: \"ناونیشانی MAC\",\n        cidrv4: \"مەودای IPv4\",\n        cidrv6: \"مەودای IPv6\",\n        base64: \"دەقی base64\",\n        base64url: \"دەقی base64url\",\n        json_string: \"دەقی JSON\",\n        e164: \"ژمارەی E.164\",\n        credit_card: \"ژمارەی کارتی کرێدیت\",\n        currency_code: \"کۆدی دراو\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"تێکردە\",\n    };\n    // type names: missing keys = do not translate (use raw value via ?? fallback)\n    const TypeDictionary = {\n        nan: \"NaN\",\n        string: \"نووسین\",\n        number: \"ژمارە\",\n        boolean: \"boolean\",\n        array: \"array\",\n        object: \"object\",\n        date: \"ڕێکەوت\",\n        integer: \"ژمارە\",\n        float: \"ژمارە\",\n        null: \"null\",\n        undefined: \"undefined\",\n        function: \"function\",\n        symbol: \"symbol\",\n        unknown: \"unknown\",\n        promise: \"promise\",\n        void: \"void\",\n        never: \"never\",\n        map: \"map\",\n        set: \"set\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                const postfix = [\"ا\", \"و\", \"ۆ\", \"وو\", \"ە\", \"ی\", \"ێ\"].some((p) => received.endsWith(p)) ? \"یە\" : \"ە\";\n                const isEnglish = /^[a-zA-Z]+$/.test(received);\n                if (receivedType === \"null\" || receivedType === \"undefined\")\n                    return `داواکراوە`;\n                return `چاوەڕوانکراوە ${expected} بێت، بەڵام ${received}${isEnglish ? \"\" : postfix}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `بەهاکە نادرووستە: چاوەڕوانکراوە ${util.stringifyPrimitive(issue.values[0])} بێت`;\n                return `هەڵبژاردەی نادروست: چاوەڕوانکراوە یەکێک بێت لە ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `پێویستە بە لایەنی زۆرەوە ${issue.maximum.toString()} ${sizing.unit} ${sizing.verb}`;\n                return `پێویستە بە لایەنی زۆرەوە ${issue.maximum.toString()} بێت`;\n            }\n            case \"too_small\": {\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `پێویستە بە لایەنی کەمەوە ${issue.minimum.toString()} ${sizing.unit} ${sizing.verb}`;\n                return `پێویستە بە لایەنی کەمەوە ${issue.minimum.toString()} بێت`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `دەقی نادروست: پێویستە دەستپێبکات بە \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `دەقی نادروست: پێویستە کۆتاییبێت بە \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `دەقی نادروست: پێویستە \"${_issue.includes}\" لەخۆبگرێت`;\n                if (_issue.format === \"regex\")\n                    return `دەقی نادروست: پێویستە لەگەڵ پاتێرنی ${_issue.pattern} بگونجێت`;\n                return `بەهای ${FormatDictionary[_issue.format] ?? issue.format} نادروستە`;\n            }\n            case \"not_multiple_of\":\n                return `ژمارەی نادروست: دەبێت چەند هێندە بێت بۆ ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `کلیلی نەناسراو: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `کلیلی نادروست لە ${issue.origin}`;\n            case \"invalid_union\":\n                if (issue.options && Array.isArray(issue.options) && issue.options.length > 0) {\n                    const opts = issue.options.map((o) => `'${o}'`).join(\" | \");\n                    return `بەهای نەناسراو هەیە. بەهای چاوەڕوانکراو: ${opts}`;\n                }\n                return \"یەکگرتنی نادروست\";\n            case \"invalid_element\":\n                return `${issue.origin} بەهاکە نادروستە`;\n            default:\n                return `تێکردەی نادروست`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_5e38e7fd1f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5e38e7fd1f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5e38e7fd1f), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_3, value_4, value_5, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l1_135d58562b_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l1_135d58562b_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a574516bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a574516bb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a574516bb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a574516bb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a574516bb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a574516bb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1c60c90db2(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1c60c90db2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1c60c90db2), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l2_2f5406a576_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l2_2f5406a576_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_348694220e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_348694220e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4a583d306c = False
def fn____npm_cache_packages_e149b34141797f1bdf_4a583d306c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4a583d306c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a583d306c, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a583d306c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a583d306c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_779049e7c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_779049e7c6(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_779049e7c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_779049e7c6, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_779049e7c6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_779049e7c6 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l9_48b1474cb7_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_10, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l10_bfb1783f2d_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l10_bfb1783f2d_13
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_18 = value_17
                    if not value_17:
                        value_19 = local_t2p_l10_bfb1783f2d_13
                        value_20 = value_19.tag
                        value_21 = value_20 == 1
                        value_18 = value_21
                    if value_18:
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_23)
                        value_22 = value_23
                    else:
                        value_24 = local_t2p_l10_bfb1783f2d_13
                        value_22 = value_24
                    value_25 = _roots.keep(value_22)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14 = False
def fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11_3de17e38ad_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l15_c11a0aeb31_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l12_ce5cecb714_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l13_7c5e0b83ce_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l14_1e0578a88a_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l15_c11a0aeb31_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_779049e7c6(state, value_7, value_9, value_11, value_13, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d341ccd1a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d341ccd1a8(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d341ccd1a8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d341ccd1a8, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d341ccd1a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d341ccd1a8 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "'"
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l19_4c1a73dcb3_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "'"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_7, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb = False
def fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb = True
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l23_70c7383ef8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l20_414de710bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21_5df930dc86_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l23_70c7383ef8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_d341ccd1a8(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cbce846cc1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cbce846cc1(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3, local_t2p_l28_fa5f01525c_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cbce846cc1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbce846cc1, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbce846cc1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbce846cc1 = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3, local_t2p_l28_fa5f01525c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l24_80c640f929_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l29_4c5d1997b2_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l29_4c5d1997b2_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "endsWith"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l30_f4b3324412_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l29_4c5d1997b2_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l30_f4b3324412_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l31_c45a39a612_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l31_c45a39a612_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l29_4c5d1997b2_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l30_f4b3324412_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l28_fa5f01525c_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l32_adacdc6612_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l32_adacdc6612_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e = False
def fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l37_91a9f6584d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35_b2aa569bbd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37_91a9f6584d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn____npm_cache_packages_e149b34141797f1bdf_cbce846cc1(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_25ba895109 = False
def fn____npm_cache_packages_e149b34141797f1bdf_25ba895109(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5, local_t2p_l44_98e87f3811_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25ba895109"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_25ba895109, unit_232313f05355, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_25ba895109:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_25ba895109 = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5, local_t2p_l44_98e87f3811_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l44_98e87f3811_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l45_43479e4ff3_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l46_1d7e83e9bb_12 = 11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_14 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l46_1d7e83e9bb_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l45_43479e4ff3_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_23()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l46_1d7e83e9bb_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l45_43479e4ff3_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_31()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l46_1d7e83e9bb_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l45_43479e4ff3_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_39()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l46_1d7e83e9bb_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l45_43479e4ff3_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l46_1d7e83e9bb_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l45_43479e4ff3_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_55()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l46_1d7e83e9bb_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l45_43479e4ff3_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_63()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l46_1d7e83e9bb_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l45_43479e4ff3_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_71()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l46_1d7e83e9bb_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l45_43479e4ff3_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_79()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l46_1d7e83e9bb_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l45_43479e4ff3_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_87()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l46_1d7e83e9bb_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l45_43479e4ff3_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_95()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l46_1d7e83e9bb_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            try:
                                                local_t2p_l46_1d7e83e9bb_12 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_98()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_99 = local_t2p_l46_1d7e83e9bb_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l47_e24738c294_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l48_6e13c3f6c3_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l49_dfa465f779_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = _Cell("postfix")
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell(False)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_114, value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        local_t2p_l50_a93244f920_116 = value_116
                                                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_116)
                                                    with _roots.heap.statement_context:
                                                        value_118 = _Cell("isEnglish")
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(False)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_118, value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        local_t2p_l51_495981ac44_120 = value_120
                                                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_120)
                                                    with _roots.heap.statement_context:
                                                        value_122 = local_t2p_l47_e24738c294_104
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_124 = local_t2p_l40_8779ef86a9_2.get()
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = _Cell(value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = _Cell(value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = local_t2p_l44_98e87f3811_6.get()
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = _Cell(value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_129, value_130)
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = _Cell(value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_127, value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                local_t2p_l52_4223434bf1_133 = value_133
                                                                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_133)
                                                            value_135 = local_t2p_l52_4223434bf1_133
                                                            value_136 = value_135.tag
                                                            value_137 = value_136 == 0
                                                            value_138 = value_137
                                                            if not value_137:
                                                                value_139 = local_t2p_l52_4223434bf1_133
                                                                value_140 = value_139.tag
                                                                value_141 = value_140 == 1
                                                                value_138 = value_141
                                                            if value_138:
                                                                value_143 = local_t2p_l44_98e87f3811_6.get()
                                                                _stmt_stack[-1].append(value_143)
                                                                value_144 = _Cell(value_143)
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_142 = value_146
                                                            else:
                                                                value_147 = local_t2p_l52_4223434bf1_133
                                                                value_142 = value_147
                                                            value_148 = _roots.keep(value_142)
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_123, value_149)
                                                    with _roots.heap.statement_context:
                                                        value_151 = local_t2p_l48_6e13c3f6c3_108
                                                        value_152 = _Cell(value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_153 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = _Cell(value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                local_t2p_l53_5fc9cb59f5_155 = value_155
                                                                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_155)
                                                            with _roots.heap.statement_context:
                                                                value_157 = local_t2p_l53_5fc9cb59f5_155
                                                                value_158 = _Cell(value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = "parsedType"
                                                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                                                _stmt_stack[-1].append(value_160)
                                                                value_161 = _Cell(value_160)
                                                                _stmt_stack[-1].append(value_161)
                                                                value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                local_t2p_l54_0591951947_162 = value_162
                                                                _roots.scopes[-1].append(local_t2p_l54_0591951947_162)
                                                            with _roots.heap.statement_context:
                                                                value_164 = local_t2p_l53_5fc9cb59f5_155
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = local_t2p_l54_0591951947_162
                                                                value_167 = _Cell(value_166)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                local_t2p_l55_88de113ff7_168 = value_168
                                                                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_168)
                                                            value_170 = local_t2p_l55_88de113ff7_168
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = local_t2p_l53_5fc9cb59f5_155
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = local_t2p_l54_0591951947_162
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_176 = local_t2p_l44_98e87f3811_6.get()
                                                                    _stmt_stack[-1].append(value_176)
                                                                    value_177 = _Cell(value_176)
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = _Cell("input")
                                                                    _stmt_stack[-1].append(value_178)
                                                                    value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = _Cell(value_179)
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = _roots.keep(_Vector([value_180], 1))
                                                                    local_t2p_l56_3eec12e389_181 = _roots.bind(_Cell(value_181))
                                                                value_183 = _roots.keep(local_t2p_l56_3eec12e389_181)
                                                                value_184 = value_183
                                                            value_185 = _Cell(value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_185)
                                                            _stmt_stack[-1].append(value_186)
                                                            value_187 = value_186
                                                        value_188 = _Cell(value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_152, value_188)
                                                    with _roots.heap.statement_context:
                                                        value_190 = local_t2p_l49_dfa465f779_112
                                                        value_191 = _Cell(value_190)
                                                        _stmt_stack[-1].append(value_191)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_192 = local_t2p_l40_8779ef86a9_2.get()
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = _Cell(value_192)
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = _Cell(value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = local_t2p_l48_6e13c3f6c3_108
                                                                value_197 = _Cell(value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = _Cell(value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_195, value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                local_t2p_l57_b6d032597d_200 = value_200
                                                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_200)
                                                            value_202 = local_t2p_l57_b6d032597d_200
                                                            value_203 = value_202.tag
                                                            value_204 = value_203 == 0
                                                            value_205 = value_204
                                                            if not value_204:
                                                                value_206 = local_t2p_l57_b6d032597d_200
                                                                value_207 = value_206.tag
                                                                value_208 = value_207 == 1
                                                                value_205 = value_208
                                                            if value_205:
                                                                value_210 = local_t2p_l48_6e13c3f6c3_108
                                                                value_211 = _Cell(value_210)
                                                                _stmt_stack[-1].append(value_211)
                                                                value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211)
                                                                _stmt_stack[-1].append(value_212)
                                                                value_209 = value_212
                                                            else:
                                                                value_213 = local_t2p_l57_b6d032597d_200
                                                                value_209 = value_213
                                                            value_214 = _roots.keep(value_209)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_215)
                                                    with _roots.heap.statement_context:
                                                        value_217 = local_t2p_l50_a93244f920_116
                                                        value_218 = _Cell(value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_219 = "ا"
                                                                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                                                                        value_221 = _Cell(value_220)
                                                                        value_222 = "و"
                                                                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                                                        value_224 = _Cell(value_223)
                                                                        value_225 = "ۆ"
                                                                        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                                                                        value_227 = _Cell(value_226)
                                                                        value_228 = "وو"
                                                                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                                                                        value_230 = _Cell(value_229)
                                                                        value_231 = "ە"
                                                                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                                                                        value_233 = _Cell(value_232)
                                                                        value_234 = "ی"
                                                                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
                                                                        value_236 = _Cell(value_235)
                                                                        value_237 = "ێ"
                                                                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
                                                                        value_239 = _Cell(value_238)
                                                                        value_240 = _Vector([value_221, value_224, value_227, value_230, value_233, value_236, value_239], 7)
                                                                        local_t2p_l58_6c79e4146d_240 = _roots.bind(_Cell(value_240))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_242 = _roots.keep(local_t2p_l58_6c79e4146d_240)
                                                                    value_243 = value_242
                                                                value_244 = _Cell(value_243)
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                local_t2p_l59_1390630493_245 = value_245
                                                                _roots.scopes[-1].append(local_t2p_l59_1390630493_245)
                                                            with _roots.heap.statement_context:
                                                                value_247 = local_t2p_l59_1390630493_245
                                                                value_248 = _Cell(value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = "some"
                                                                value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = _Cell(value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_248, value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                local_t2p_l60_9f8a8b22eb_252 = value_252
                                                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_252)
                                                            with _roots.heap.statement_context:
                                                                value_254 = local_t2p_l59_1390630493_245
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = local_t2p_l60_9f8a8b22eb_252
                                                                value_257 = _Cell(value_256)
                                                                _stmt_stack[-1].append(value_257)
                                                                value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_255, value_257)
                                                                _stmt_stack[-1].append(value_258)
                                                                local_t2p_l61_2f58a2b6a6_258 = value_258
                                                                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_258)
                                                            value_260 = local_t2p_l61_2f58a2b6a6_258
                                                            value_261 = _Cell(value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = local_t2p_l59_1390630493_245
                                                            value_263 = _Cell(value_262)
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = local_t2p_l60_9f8a8b22eb_252
                                                            value_265 = _Cell(value_264)
                                                            _stmt_stack[-1].append(value_265)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_266 = _Cell("")
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_267)
                                                                    value_268 = _Cell("(p) => received.endsWith(p)")
                                                                    _stmt_stack[-1].append(value_268)
                                                                    value_269 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_269)
                                                                    value_270 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_270)
                                                                    value_271 = local_t2p_l49_dfa465f779_112
                                                                    value_272 = _Cell(value_271)
                                                                    _stmt_stack[-1].append(value_272)
                                                                    def value_273(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_274 = capture0.get()
                                                                            value_275 = _Cell(value_274)
                                                                            return value_273(value_275)
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_14efa7599e), (state, capture0,))
                                                                    value_276 = _roots.keep(value_273(value_272))
                                                                    value_277 = _Cell(value_276)
                                                                    _stmt_stack[-1].append(value_277)
                                                                    value_278 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_266, value_267, value_268, value_269, value_270, value_277)
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = _Cell(value_278)
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = _roots.keep(_Vector([value_279], 1))
                                                                    local_t2p_l62_b3013a9588_280 = _roots.bind(_Cell(value_280))
                                                                value_282 = _roots.keep(local_t2p_l62_b3013a9588_280)
                                                                value_283 = value_282
                                                            value_284 = _Cell(value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_261, value_263, value_265, value_284)
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = value_285
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_287)
                                                        if value_288:
                                                            value_290 = "یە"
                                                            value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                                                            _stmt_stack[-1].append(value_291)
                                                            value_289 = value_291
                                                        else:
                                                            value_292 = "ە"
                                                            value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                                            _stmt_stack[-1].append(value_293)
                                                            value_289 = value_293
                                                        value_294 = _Cell(value_289)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_218, value_294)
                                                    with _roots.heap.statement_context:
                                                        value_296 = local_t2p_l51_495981ac44_120
                                                        value_297 = _Cell(value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_298 = _Cell("/^[a-zA-Z]+$/")
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_298)
                                                                _stmt_stack[-1].append(value_299)
                                                                local_t2p_l63_db453540ac_299 = value_299
                                                                _roots.scopes[-1].append(local_t2p_l63_db453540ac_299)
                                                            with _roots.heap.statement_context:
                                                                value_301 = local_t2p_l63_db453540ac_299
                                                                value_302 = _Cell(value_301)
                                                                _stmt_stack[-1].append(value_302)
                                                                value_303 = "test"
                                                                value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                                                                _stmt_stack[-1].append(value_304)
                                                                value_305 = _Cell(value_304)
                                                                _stmt_stack[-1].append(value_305)
                                                                value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_302, value_305)
                                                                _stmt_stack[-1].append(value_306)
                                                                local_t2p_l64_adcd6ff785_306 = value_306
                                                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_306)
                                                            with _roots.heap.statement_context:
                                                                value_308 = local_t2p_l63_db453540ac_299
                                                                value_309 = _Cell(value_308)
                                                                _stmt_stack[-1].append(value_309)
                                                                value_310 = local_t2p_l64_adcd6ff785_306
                                                                value_311 = _Cell(value_310)
                                                                _stmt_stack[-1].append(value_311)
                                                                value_312 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_309, value_311)
                                                                _stmt_stack[-1].append(value_312)
                                                                local_t2p_l65_f9c133897b_312 = value_312
                                                                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_312)
                                                            value_314 = local_t2p_l65_f9c133897b_312
                                                            value_315 = _Cell(value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = local_t2p_l63_db453540ac_299
                                                            value_317 = _Cell(value_316)
                                                            _stmt_stack[-1].append(value_317)
                                                            value_318 = local_t2p_l64_adcd6ff785_306
                                                            value_319 = _Cell(value_318)
                                                            _stmt_stack[-1].append(value_319)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_320 = local_t2p_l49_dfa465f779_112
                                                                    value_321 = _Cell(value_320)
                                                                    _stmt_stack[-1].append(value_321)
                                                                    value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                                                                    _stmt_stack[-1].append(value_322)
                                                                    value_323 = _Cell(value_322)
                                                                    _stmt_stack[-1].append(value_323)
                                                                    value_324 = _roots.keep(_Vector([value_323], 1))
                                                                    local_t2p_l66_5e235f308e_324 = _roots.bind(_Cell(value_324))
                                                                value_326 = _roots.keep(local_t2p_l66_5e235f308e_324)
                                                                value_327 = value_326
                                                            value_328 = _Cell(value_327)
                                                            _stmt_stack[-1].append(value_328)
                                                            value_329 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_315, value_317, value_319, value_328)
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = value_329
                                                        value_331 = _Cell(value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_297, value_331)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_333 = local_t2p_l48_6e13c3f6c3_108
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = _Cell(value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = "null"
                                                                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = _Cell(value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                value_340 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_336, value_339)
                                                                value_341 = value_340
                                                                value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_341,))
                                                                _stmt_stack[-1].append(value_342)
                                                                local_t2p_l67_c324e1f797_342 = value_342
                                                                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_342)
                                                            value_344 = local_t2p_l67_c324e1f797_342
                                                            value_345 = _Cell(value_344)
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_345)
                                                            if value_346:
                                                                value_348 = local_t2p_l67_c324e1f797_342
                                                                value_347 = value_348
                                                            else:
                                                                value_349 = local_t2p_l48_6e13c3f6c3_108
                                                                value_350 = _Cell(value_349)
                                                                _stmt_stack[-1].append(value_350)
                                                                value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                                                                _stmt_stack[-1].append(value_351)
                                                                value_352 = _Cell(value_351)
                                                                _stmt_stack[-1].append(value_352)
                                                                value_353 = "undefined"
                                                                value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
                                                                _stmt_stack[-1].append(value_354)
                                                                value_355 = _Cell(value_354)
                                                                _stmt_stack[-1].append(value_355)
                                                                value_356 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_352, value_355)
                                                                value_357 = value_356
                                                                value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_357,))
                                                                _stmt_stack[-1].append(value_358)
                                                                value_347 = value_358
                                                            value_359 = _roots.keep(value_347)
                                                        value_360 = _Cell(value_359)
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_360)
                                                        if value_361:
                                                            with _roots.heap.statement_context:
                                                                value_362 = "داواکراوە"
                                                                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_362,))
                                                                _stmt_stack[-1].append(value_363)
                                                                raise _Return(value_363)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_364 = "چاوەڕوانکراوە "
                                                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_364,))
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = local_t2p_l47_e24738c294_104
                                                        value_368 = _Cell(value_367)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = _Cell(value_369)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = _Cell(value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = " بێت، بەڵام "
                                                        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = _Cell(value_374)
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_372, value_375)
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_366, value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        value_379 = _Cell(value_378)
                                                        _stmt_stack[-1].append(value_379)
                                                        value_380 = local_t2p_l49_dfa465f779_112
                                                        value_381 = _Cell(value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = _Cell(value_382)
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = _Cell(value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = ""
                                                        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_385, value_388)
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = local_t2p_l51_495981ac44_120
                                                        value_392 = _Cell(value_391)
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392)
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = _Cell(value_393)
                                                        _stmt_stack[-1].append(value_394)
                                                        value_395 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_394)
                                                        if value_395:
                                                            value_397 = ""
                                                            value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_397,))
                                                            _stmt_stack[-1].append(value_398)
                                                            value_396 = value_398
                                                        else:
                                                            value_399 = local_t2p_l50_a93244f920_116
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                                                            _stmt_stack[-1].append(value_401)
                                                            value_396 = value_401
                                                        value_402 = _Cell(value_396)
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_402)
                                                        _stmt_stack[-1].append(value_403)
                                                        value_404 = _Cell(value_403)
                                                        _stmt_stack[-1].append(value_404)
                                                        value_405 = ""
                                                        value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_405,))
                                                        _stmt_stack[-1].append(value_406)
                                                        value_407 = _Cell(value_406)
                                                        _stmt_stack[-1].append(value_407)
                                                        value_408 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_404, value_407)
                                                        _stmt_stack[-1].append(value_408)
                                                        value_409 = _Cell(value_408)
                                                        _stmt_stack[-1].append(value_409)
                                                        value_410 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_390, value_409)
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = _Cell(value_410)
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_379, value_411)
                                                        _stmt_stack[-1].append(value_412)
                                                        raise _Return(value_412)
                                        value_101()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_413 = local_t2p_l46_1d7e83e9bb_12
                                    value_414 = value_413 <= 1
                                    if value_414:
                                        def value_415():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            with _roots.heap.statement_context:
                                                value_416 = local_t2p_l44_98e87f3811_6.get()
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = _Cell(value_416)
                                                _stmt_stack[-1].append(value_417)
                                                value_418 = _Cell("values")
                                                _stmt_stack[-1].append(value_418)
                                                value_419 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_417, value_418)
                                                _stmt_stack[-1].append(value_419)
                                                value_420 = _Cell(value_419)
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = _Cell("length")
                                                _stmt_stack[-1].append(value_421)
                                                value_422 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_420, value_421)
                                                _stmt_stack[-1].append(value_422)
                                                value_423 = _Cell(value_422)
                                                _stmt_stack[-1].append(value_423)
                                                value_424 = 1.0
                                                value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_424,))
                                                _stmt_stack[-1].append(value_425)
                                                value_426 = _Cell(value_425)
                                                _stmt_stack[-1].append(value_426)
                                                value_427 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_423, value_426)
                                                value_428 = value_427
                                                value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_428,))
                                                _stmt_stack[-1].append(value_429)
                                                value_430 = _Cell(value_429)
                                                _stmt_stack[-1].append(value_430)
                                                value_431 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_430)
                                                if value_431:
                                                    with _roots.heap.statement_context:
                                                        value_432 = "بەهاکە نادرووستە: چاوەڕوانکراوە "
                                                        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                                                        _stmt_stack[-1].append(value_433)
                                                        value_434 = _Cell(value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_435 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_435)
                                                                value_436 = _Cell(value_435)
                                                                _stmt_stack[-1].append(value_436)
                                                                value_437 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_436)
                                                                _stmt_stack[-1].append(value_437)
                                                                local_t2p_l68_7c1e8a52bd_437 = value_437
                                                                _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_437)
                                                            with _roots.heap.statement_context:
                                                                value_439 = local_t2p_l68_7c1e8a52bd_437
                                                                value_440 = _Cell(value_439)
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = "stringifyPrimitive"
                                                                value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = _Cell(value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_440, value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                local_t2p_l69_b7c6e616fa_444 = value_444
                                                                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_444)
                                                            with _roots.heap.statement_context:
                                                                value_446 = local_t2p_l68_7c1e8a52bd_437
                                                                value_447 = _Cell(value_446)
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = local_t2p_l69_b7c6e616fa_444
                                                                value_449 = _Cell(value_448)
                                                                _stmt_stack[-1].append(value_449)
                                                                value_450 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_447, value_449)
                                                                _stmt_stack[-1].append(value_450)
                                                                local_t2p_l70_df915044d4_450 = value_450
                                                                _roots.scopes[-1].append(local_t2p_l70_df915044d4_450)
                                                            value_452 = local_t2p_l70_df915044d4_450
                                                            value_453 = _Cell(value_452)
                                                            _stmt_stack[-1].append(value_453)
                                                            value_454 = local_t2p_l68_7c1e8a52bd_437
                                                            value_455 = _Cell(value_454)
                                                            _stmt_stack[-1].append(value_455)
                                                            value_456 = local_t2p_l69_b7c6e616fa_444
                                                            value_457 = _Cell(value_456)
                                                            _stmt_stack[-1].append(value_457)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_458 = local_t2p_l44_98e87f3811_6.get()
                                                                    _stmt_stack[-1].append(value_458)
                                                                    value_459 = _Cell(value_458)
                                                                    _stmt_stack[-1].append(value_459)
                                                                    value_460 = _Cell("values")
                                                                    _stmt_stack[-1].append(value_460)
                                                                    value_461 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_459, value_460)
                                                                    _stmt_stack[-1].append(value_461)
                                                                    value_462 = _Cell(value_461)
                                                                    _stmt_stack[-1].append(value_462)
                                                                    value_463 = 0.0
                                                                    value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_463,))
                                                                    _stmt_stack[-1].append(value_464)
                                                                    value_465 = _Cell(value_464)
                                                                    _stmt_stack[-1].append(value_465)
                                                                    value_466 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_462, value_465)
                                                                    _stmt_stack[-1].append(value_466)
                                                                    value_467 = _Cell(value_466)
                                                                    _stmt_stack[-1].append(value_467)
                                                                    value_468 = _roots.keep(_Vector([value_467], 1))
                                                                    local_t2p_l71_410ee583b3_468 = _roots.bind(_Cell(value_468))
                                                                value_470 = _roots.keep(local_t2p_l71_410ee583b3_468)
                                                                value_471 = value_470
                                                            value_472 = _Cell(value_471)
                                                            _stmt_stack[-1].append(value_472)
                                                            value_473 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_453, value_455, value_457, value_472)
                                                            _stmt_stack[-1].append(value_473)
                                                            value_474 = value_473
                                                        value_475 = _Cell(value_474)
                                                        _stmt_stack[-1].append(value_475)
                                                        value_476 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_475)
                                                        _stmt_stack[-1].append(value_476)
                                                        value_477 = _Cell(value_476)
                                                        _stmt_stack[-1].append(value_477)
                                                        value_478 = " بێت"
                                                        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_478,))
                                                        _stmt_stack[-1].append(value_479)
                                                        value_480 = _Cell(value_479)
                                                        _stmt_stack[-1].append(value_480)
                                                        value_481 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_477, value_480)
                                                        _stmt_stack[-1].append(value_481)
                                                        value_482 = _Cell(value_481)
                                                        _stmt_stack[-1].append(value_482)
                                                        value_483 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_434, value_482)
                                                        _stmt_stack[-1].append(value_483)
                                                        raise _Return(value_483)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_484 = "هەڵبژاردەی نادروست: چاوەڕوانکراوە یەکێک بێت لە "
                                                value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
                                                _stmt_stack[-1].append(value_485)
                                                value_486 = _Cell(value_485)
                                                _stmt_stack[-1].append(value_486)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_487 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_487)
                                                        value_488 = _Cell(value_487)
                                                        _stmt_stack[-1].append(value_488)
                                                        value_489 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_488)
                                                        _stmt_stack[-1].append(value_489)
                                                        local_t2p_l72_8a8b358134_489 = value_489
                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_489)
                                                    with _roots.heap.statement_context:
                                                        value_491 = local_t2p_l72_8a8b358134_489
                                                        value_492 = _Cell(value_491)
                                                        _stmt_stack[-1].append(value_492)
                                                        value_493 = "joinValues"
                                                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                                                        _stmt_stack[-1].append(value_494)
                                                        value_495 = _Cell(value_494)
                                                        _stmt_stack[-1].append(value_495)
                                                        value_496 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_492, value_495)
                                                        _stmt_stack[-1].append(value_496)
                                                        local_t2p_l73_0c46b7f83c_496 = value_496
                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_496)
                                                    with _roots.heap.statement_context:
                                                        value_498 = local_t2p_l72_8a8b358134_489
                                                        value_499 = _Cell(value_498)
                                                        _stmt_stack[-1].append(value_499)
                                                        value_500 = local_t2p_l73_0c46b7f83c_496
                                                        value_501 = _Cell(value_500)
                                                        _stmt_stack[-1].append(value_501)
                                                        value_502 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_499, value_501)
                                                        _stmt_stack[-1].append(value_502)
                                                        local_t2p_l74_dfd2936577_502 = value_502
                                                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_502)
                                                    value_504 = local_t2p_l74_dfd2936577_502
                                                    value_505 = _Cell(value_504)
                                                    _stmt_stack[-1].append(value_505)
                                                    value_506 = local_t2p_l72_8a8b358134_489
                                                    value_507 = _Cell(value_506)
                                                    _stmt_stack[-1].append(value_507)
                                                    value_508 = local_t2p_l73_0c46b7f83c_496
                                                    value_509 = _Cell(value_508)
                                                    _stmt_stack[-1].append(value_509)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_510 = local_t2p_l44_98e87f3811_6.get()
                                                            _stmt_stack[-1].append(value_510)
                                                            value_511 = _Cell(value_510)
                                                            _stmt_stack[-1].append(value_511)
                                                            value_512 = _Cell("values")
                                                            _stmt_stack[-1].append(value_512)
                                                            value_513 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_511, value_512)
                                                            _stmt_stack[-1].append(value_513)
                                                            value_514 = _Cell(value_513)
                                                            _stmt_stack[-1].append(value_514)
                                                            value_515 = "|"
                                                            value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_515,))
                                                            _stmt_stack[-1].append(value_516)
                                                            value_517 = _Cell(value_516)
                                                            _stmt_stack[-1].append(value_517)
                                                            value_518 = _roots.keep(_Vector([value_514, value_517], 2))
                                                            local_t2p_l75_8904cfc5f1_518 = _roots.bind(_Cell(value_518))
                                                        value_520 = _roots.keep(local_t2p_l75_8904cfc5f1_518)
                                                        value_521 = value_520
                                                    value_522 = _Cell(value_521)
                                                    _stmt_stack[-1].append(value_522)
                                                    value_523 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_505, value_507, value_509, value_522)
                                                    _stmt_stack[-1].append(value_523)
                                                    value_524 = value_523
                                                value_525 = _Cell(value_524)
                                                _stmt_stack[-1].append(value_525)
                                                value_526 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_525)
                                                _stmt_stack[-1].append(value_526)
                                                value_527 = _Cell(value_526)
                                                _stmt_stack[-1].append(value_527)
                                                value_528 = ""
                                                value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_528,))
                                                _stmt_stack[-1].append(value_529)
                                                value_530 = _Cell(value_529)
                                                _stmt_stack[-1].append(value_530)
                                                value_531 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_527, value_530)
                                                _stmt_stack[-1].append(value_531)
                                                value_532 = _Cell(value_531)
                                                _stmt_stack[-1].append(value_532)
                                                value_533 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_486, value_532)
                                                _stmt_stack[-1].append(value_533)
                                                raise _Return(value_533)
                                        value_415()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_534 = local_t2p_l46_1d7e83e9bb_12
                                    value_535 = value_534 <= 2
                                    if value_535:
                                        def value_536():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_537 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_537)
                                                        value_538 = _Cell(False)
                                                        _stmt_stack[-1].append(value_538)
                                                        value_539 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_537, value_538)
                                                        _stmt_stack[-1].append(value_539)
                                                        local_t2p_l76_7abea40ec6_539 = value_539
                                                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_539)
                                                    with _roots.heap.statement_context:
                                                        value_541 = local_t2p_l76_7abea40ec6_539
                                                        value_542 = _Cell(value_541)
                                                        _stmt_stack[-1].append(value_542)
                                                        value_543 = local_t2p_l38_1ba6fabe56_0.get()
                                                        _stmt_stack[-1].append(value_543)
                                                        value_544 = _Cell(value_543)
                                                        _stmt_stack[-1].append(value_544)
                                                        value_545 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_544)
                                                        _stmt_stack[-1].append(value_545)
                                                        value_546 = _Cell(value_545)
                                                        _stmt_stack[-1].append(value_546)
                                                        value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_547)
                                                        value_548 = _Cell(value_547)
                                                        _stmt_stack[-1].append(value_548)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_549 = local_t2p_l44_98e87f3811_6.get()
                                                                _stmt_stack[-1].append(value_549)
                                                                value_550 = _Cell(value_549)
                                                                _stmt_stack[-1].append(value_550)
                                                                value_551 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_551)
                                                                value_552 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_550, value_551)
                                                                _stmt_stack[-1].append(value_552)
                                                                value_553 = _Cell(value_552)
                                                                _stmt_stack[-1].append(value_553)
                                                                value_554 = _roots.keep(_Vector([value_553], 1))
                                                                local_t2p_l77_93acd82ba8_554 = _roots.bind(_Cell(value_554))
                                                            value_556 = _roots.keep(local_t2p_l77_93acd82ba8_554)
                                                            value_557 = value_556
                                                        value_558 = _Cell(value_557)
                                                        _stmt_stack[-1].append(value_558)
                                                        value_559 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_559)
                                                        value_560 = _Cell(True)
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_546, value_548, value_558, value_559, value_560)
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = _Cell(value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        value_563 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_542, value_562)
                                                    with _roots.heap.statement_context:
                                                        value_564 = local_t2p_l76_7abea40ec6_539
                                                        value_565 = _Cell(value_564)
                                                        _stmt_stack[-1].append(value_565)
                                                        value_566 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_565)
                                                        _stmt_stack[-1].append(value_566)
                                                        value_567 = _Cell(value_566)
                                                        _stmt_stack[-1].append(value_567)
                                                        value_568 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_567)
                                                        if value_568:
                                                            with _roots.heap.statement_context:
                                                                value_569 = "پێویستە بە لایەنی زۆرەوە "
                                                                value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = _Cell(value_570)
                                                                _stmt_stack[-1].append(value_571)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_572 = local_t2p_l44_98e87f3811_6.get()
                                                                        _stmt_stack[-1].append(value_572)
                                                                        value_573 = _Cell(value_572)
                                                                        _stmt_stack[-1].append(value_573)
                                                                        value_574 = _Cell("maximum")
                                                                        _stmt_stack[-1].append(value_574)
                                                                        value_575 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_573, value_574)
                                                                        _stmt_stack[-1].append(value_575)
                                                                        local_t2p_l78_74f2c69a00_575 = value_575
                                                                        _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_575)
                                                                    with _roots.heap.statement_context:
                                                                        value_577 = local_t2p_l78_74f2c69a00_575
                                                                        value_578 = _Cell(value_577)
                                                                        _stmt_stack[-1].append(value_578)
                                                                        value_579 = "toString"
                                                                        value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_579,))
                                                                        _stmt_stack[-1].append(value_580)
                                                                        value_581 = _Cell(value_580)
                                                                        _stmt_stack[-1].append(value_581)
                                                                        value_582 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_578, value_581)
                                                                        _stmt_stack[-1].append(value_582)
                                                                        local_t2p_l79_e582939d8a_582 = value_582
                                                                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_582)
                                                                    with _roots.heap.statement_context:
                                                                        value_584 = local_t2p_l78_74f2c69a00_575
                                                                        value_585 = _Cell(value_584)
                                                                        _stmt_stack[-1].append(value_585)
                                                                        value_586 = local_t2p_l79_e582939d8a_582
                                                                        value_587 = _Cell(value_586)
                                                                        _stmt_stack[-1].append(value_587)
                                                                        value_588 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_585, value_587)
                                                                        _stmt_stack[-1].append(value_588)
                                                                        local_t2p_l80_57d75c6e32_588 = value_588
                                                                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_588)
                                                                    value_590 = local_t2p_l80_57d75c6e32_588
                                                                    value_591 = _Cell(value_590)
                                                                    _stmt_stack[-1].append(value_591)
                                                                    value_592 = local_t2p_l78_74f2c69a00_575
                                                                    value_593 = _Cell(value_592)
                                                                    _stmt_stack[-1].append(value_593)
                                                                    value_594 = local_t2p_l79_e582939d8a_582
                                                                    value_595 = _Cell(value_594)
                                                                    _stmt_stack[-1].append(value_595)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_596 = _Vector([], 0)
                                                                            local_t2p_l81_ac80d6242e_596 = _roots.bind(_Cell(value_596))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_598 = _roots.keep(local_t2p_l81_ac80d6242e_596)
                                                                        value_599 = value_598
                                                                    value_600 = _Cell(value_599)
                                                                    _stmt_stack[-1].append(value_600)
                                                                    value_601 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_591, value_593, value_595, value_600)
                                                                    _stmt_stack[-1].append(value_601)
                                                                    value_602 = value_601
                                                                value_603 = _Cell(value_602)
                                                                _stmt_stack[-1].append(value_603)
                                                                value_604 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_603)
                                                                _stmt_stack[-1].append(value_604)
                                                                value_605 = _Cell(value_604)
                                                                _stmt_stack[-1].append(value_605)
                                                                value_606 = " "
                                                                value_607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_606,))
                                                                _stmt_stack[-1].append(value_607)
                                                                value_608 = _Cell(value_607)
                                                                _stmt_stack[-1].append(value_608)
                                                                value_609 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_605, value_608)
                                                                _stmt_stack[-1].append(value_609)
                                                                value_610 = _Cell(value_609)
                                                                _stmt_stack[-1].append(value_610)
                                                                value_611 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_571, value_610)
                                                                _stmt_stack[-1].append(value_611)
                                                                value_612 = _Cell(value_611)
                                                                _stmt_stack[-1].append(value_612)
                                                                value_613 = local_t2p_l76_7abea40ec6_539
                                                                value_614 = _Cell(value_613)
                                                                _stmt_stack[-1].append(value_614)
                                                                value_615 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_614)
                                                                _stmt_stack[-1].append(value_615)
                                                                value_616 = _Cell(value_615)
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_617)
                                                                value_618 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_616, value_617)
                                                                _stmt_stack[-1].append(value_618)
                                                                value_619 = _Cell(value_618)
                                                                _stmt_stack[-1].append(value_619)
                                                                value_620 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                value_621 = _Cell(value_620)
                                                                _stmt_stack[-1].append(value_621)
                                                                value_622 = " "
                                                                value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_622,))
                                                                _stmt_stack[-1].append(value_623)
                                                                value_624 = _Cell(value_623)
                                                                _stmt_stack[-1].append(value_624)
                                                                value_625 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_621, value_624)
                                                                _stmt_stack[-1].append(value_625)
                                                                value_626 = _Cell(value_625)
                                                                _stmt_stack[-1].append(value_626)
                                                                value_627 = local_t2p_l76_7abea40ec6_539
                                                                value_628 = _Cell(value_627)
                                                                _stmt_stack[-1].append(value_628)
                                                                value_629 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_628)
                                                                _stmt_stack[-1].append(value_629)
                                                                value_630 = _Cell(value_629)
                                                                _stmt_stack[-1].append(value_630)
                                                                value_631 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_630, value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = _Cell(value_632)
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_633)
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = _Cell(value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = ""
                                                                value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_636,))
                                                                _stmt_stack[-1].append(value_637)
                                                                value_638 = _Cell(value_637)
                                                                _stmt_stack[-1].append(value_638)
                                                                value_639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_635, value_638)
                                                                _stmt_stack[-1].append(value_639)
                                                                value_640 = _Cell(value_639)
                                                                _stmt_stack[-1].append(value_640)
                                                                value_641 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_626, value_640)
                                                                _stmt_stack[-1].append(value_641)
                                                                value_642 = _Cell(value_641)
                                                                _stmt_stack[-1].append(value_642)
                                                                value_643 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_612, value_642)
                                                                _stmt_stack[-1].append(value_643)
                                                                raise _Return(value_643)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_644 = "پێویستە بە لایەنی زۆرەوە "
                                                        value_645 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_644,))
                                                        _stmt_stack[-1].append(value_645)
                                                        value_646 = _Cell(value_645)
                                                        _stmt_stack[-1].append(value_646)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_647 = local_t2p_l44_98e87f3811_6.get()
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = _Cell(value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                value_649 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_649)
                                                                value_650 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_648, value_649)
                                                                _stmt_stack[-1].append(value_650)
                                                                local_t2p_l82_620cd159b2_650 = value_650
                                                                _roots.scopes[-1].append(local_t2p_l82_620cd159b2_650)
                                                            with _roots.heap.statement_context:
                                                                value_652 = local_t2p_l82_620cd159b2_650
                                                                value_653 = _Cell(value_652)
                                                                _stmt_stack[-1].append(value_653)
                                                                value_654 = "toString"
                                                                value_655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_654,))
                                                                _stmt_stack[-1].append(value_655)
                                                                value_656 = _Cell(value_655)
                                                                _stmt_stack[-1].append(value_656)
                                                                value_657 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_653, value_656)
                                                                _stmt_stack[-1].append(value_657)
                                                                local_t2p_l83_8862fa430a_657 = value_657
                                                                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_657)
                                                            with _roots.heap.statement_context:
                                                                value_659 = local_t2p_l82_620cd159b2_650
                                                                value_660 = _Cell(value_659)
                                                                _stmt_stack[-1].append(value_660)
                                                                value_661 = local_t2p_l83_8862fa430a_657
                                                                value_662 = _Cell(value_661)
                                                                _stmt_stack[-1].append(value_662)
                                                                value_663 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_660, value_662)
                                                                _stmt_stack[-1].append(value_663)
                                                                local_t2p_l84_b80febd6a6_663 = value_663
                                                                _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_663)
                                                            value_665 = local_t2p_l84_b80febd6a6_663
                                                            value_666 = _Cell(value_665)
                                                            _stmt_stack[-1].append(value_666)
                                                            value_667 = local_t2p_l82_620cd159b2_650
                                                            value_668 = _Cell(value_667)
                                                            _stmt_stack[-1].append(value_668)
                                                            value_669 = local_t2p_l83_8862fa430a_657
                                                            value_670 = _Cell(value_669)
                                                            _stmt_stack[-1].append(value_670)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_671 = _Vector([], 0)
                                                                    local_t2p_l85_d19e62c43f_671 = _roots.bind(_Cell(value_671))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_673 = _roots.keep(local_t2p_l85_d19e62c43f_671)
                                                                value_674 = value_673
                                                            value_675 = _Cell(value_674)
                                                            _stmt_stack[-1].append(value_675)
                                                            value_676 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_666, value_668, value_670, value_675)
                                                            _stmt_stack[-1].append(value_676)
                                                            value_677 = value_676
                                                        value_678 = _Cell(value_677)
                                                        _stmt_stack[-1].append(value_678)
                                                        value_679 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_678)
                                                        _stmt_stack[-1].append(value_679)
                                                        value_680 = _Cell(value_679)
                                                        _stmt_stack[-1].append(value_680)
                                                        value_681 = " بێت"
                                                        value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_681,))
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = _Cell(value_682)
                                                        _stmt_stack[-1].append(value_683)
                                                        value_684 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_680, value_683)
                                                        _stmt_stack[-1].append(value_684)
                                                        value_685 = _Cell(value_684)
                                                        _stmt_stack[-1].append(value_685)
                                                        value_686 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_646, value_685)
                                                        _stmt_stack[-1].append(value_686)
                                                        raise _Return(value_686)
                                        value_536()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_687 = local_t2p_l46_1d7e83e9bb_12
                                    value_688 = value_687 <= 3
                                    if value_688:
                                        def value_689():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_690 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_690)
                                                        value_691 = _Cell(False)
                                                        _stmt_stack[-1].append(value_691)
                                                        value_692 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_690, value_691)
                                                        _stmt_stack[-1].append(value_692)
                                                        local_t2p_l86_e42fdd540d_692 = value_692
                                                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_692)
                                                    with _roots.heap.statement_context:
                                                        value_694 = local_t2p_l86_e42fdd540d_692
                                                        value_695 = _Cell(value_694)
                                                        _stmt_stack[-1].append(value_695)
                                                        value_696 = local_t2p_l38_1ba6fabe56_0.get()
                                                        _stmt_stack[-1].append(value_696)
                                                        value_697 = _Cell(value_696)
                                                        _stmt_stack[-1].append(value_697)
                                                        value_698 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_697)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = _Cell(value_698)
                                                        _stmt_stack[-1].append(value_699)
                                                        value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = _Cell(value_700)
                                                        _stmt_stack[-1].append(value_701)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_702 = local_t2p_l44_98e87f3811_6.get()
                                                                _stmt_stack[-1].append(value_702)
                                                                value_703 = _Cell(value_702)
                                                                _stmt_stack[-1].append(value_703)
                                                                value_704 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_704)
                                                                value_705 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_703, value_704)
                                                                _stmt_stack[-1].append(value_705)
                                                                value_706 = _Cell(value_705)
                                                                _stmt_stack[-1].append(value_706)
                                                                value_707 = _roots.keep(_Vector([value_706], 1))
                                                                local_t2p_l87_b8501ed3b0_707 = _roots.bind(_Cell(value_707))
                                                            value_709 = _roots.keep(local_t2p_l87_b8501ed3b0_707)
                                                            value_710 = value_709
                                                        value_711 = _Cell(value_710)
                                                        _stmt_stack[-1].append(value_711)
                                                        value_712 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_712)
                                                        value_713 = _Cell(True)
                                                        _stmt_stack[-1].append(value_713)
                                                        value_714 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_699, value_701, value_711, value_712, value_713)
                                                        _stmt_stack[-1].append(value_714)
                                                        value_715 = _Cell(value_714)
                                                        _stmt_stack[-1].append(value_715)
                                                        value_716 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_695, value_715)
                                                    with _roots.heap.statement_context:
                                                        value_717 = local_t2p_l86_e42fdd540d_692
                                                        value_718 = _Cell(value_717)
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_718)
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = _Cell(value_719)
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_720)
                                                        if value_721:
                                                            with _roots.heap.statement_context:
                                                                value_722 = "پێویستە بە لایەنی کەمەوە "
                                                                value_723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_722,))
                                                                _stmt_stack[-1].append(value_723)
                                                                value_724 = _Cell(value_723)
                                                                _stmt_stack[-1].append(value_724)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_725 = local_t2p_l44_98e87f3811_6.get()
                                                                        _stmt_stack[-1].append(value_725)
                                                                        value_726 = _Cell(value_725)
                                                                        _stmt_stack[-1].append(value_726)
                                                                        value_727 = _Cell("minimum")
                                                                        _stmt_stack[-1].append(value_727)
                                                                        value_728 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_726, value_727)
                                                                        _stmt_stack[-1].append(value_728)
                                                                        local_t2p_l88_53a4f681e3_728 = value_728
                                                                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_728)
                                                                    with _roots.heap.statement_context:
                                                                        value_730 = local_t2p_l88_53a4f681e3_728
                                                                        value_731 = _Cell(value_730)
                                                                        _stmt_stack[-1].append(value_731)
                                                                        value_732 = "toString"
                                                                        value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_732,))
                                                                        _stmt_stack[-1].append(value_733)
                                                                        value_734 = _Cell(value_733)
                                                                        _stmt_stack[-1].append(value_734)
                                                                        value_735 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_731, value_734)
                                                                        _stmt_stack[-1].append(value_735)
                                                                        local_t2p_l89_8ab40717a2_735 = value_735
                                                                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_735)
                                                                    with _roots.heap.statement_context:
                                                                        value_737 = local_t2p_l88_53a4f681e3_728
                                                                        value_738 = _Cell(value_737)
                                                                        _stmt_stack[-1].append(value_738)
                                                                        value_739 = local_t2p_l89_8ab40717a2_735
                                                                        value_740 = _Cell(value_739)
                                                                        _stmt_stack[-1].append(value_740)
                                                                        value_741 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_738, value_740)
                                                                        _stmt_stack[-1].append(value_741)
                                                                        local_t2p_l90_7eadb0def4_741 = value_741
                                                                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_741)
                                                                    value_743 = local_t2p_l90_7eadb0def4_741
                                                                    value_744 = _Cell(value_743)
                                                                    _stmt_stack[-1].append(value_744)
                                                                    value_745 = local_t2p_l88_53a4f681e3_728
                                                                    value_746 = _Cell(value_745)
                                                                    _stmt_stack[-1].append(value_746)
                                                                    value_747 = local_t2p_l89_8ab40717a2_735
                                                                    value_748 = _Cell(value_747)
                                                                    _stmt_stack[-1].append(value_748)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_749 = _Vector([], 0)
                                                                            local_t2p_l91_73f9084c56_749 = _roots.bind(_Cell(value_749))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_751 = _roots.keep(local_t2p_l91_73f9084c56_749)
                                                                        value_752 = value_751
                                                                    value_753 = _Cell(value_752)
                                                                    _stmt_stack[-1].append(value_753)
                                                                    value_754 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_744, value_746, value_748, value_753)
                                                                    _stmt_stack[-1].append(value_754)
                                                                    value_755 = value_754
                                                                value_756 = _Cell(value_755)
                                                                _stmt_stack[-1].append(value_756)
                                                                value_757 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_756)
                                                                _stmt_stack[-1].append(value_757)
                                                                value_758 = _Cell(value_757)
                                                                _stmt_stack[-1].append(value_758)
                                                                value_759 = " "
                                                                value_760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_759,))
                                                                _stmt_stack[-1].append(value_760)
                                                                value_761 = _Cell(value_760)
                                                                _stmt_stack[-1].append(value_761)
                                                                value_762 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_758, value_761)
                                                                _stmt_stack[-1].append(value_762)
                                                                value_763 = _Cell(value_762)
                                                                _stmt_stack[-1].append(value_763)
                                                                value_764 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_724, value_763)
                                                                _stmt_stack[-1].append(value_764)
                                                                value_765 = _Cell(value_764)
                                                                _stmt_stack[-1].append(value_765)
                                                                value_766 = local_t2p_l86_e42fdd540d_692
                                                                value_767 = _Cell(value_766)
                                                                _stmt_stack[-1].append(value_767)
                                                                value_768 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_767)
                                                                _stmt_stack[-1].append(value_768)
                                                                value_769 = _Cell(value_768)
                                                                _stmt_stack[-1].append(value_769)
                                                                value_770 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_770)
                                                                value_771 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_769, value_770)
                                                                _stmt_stack[-1].append(value_771)
                                                                value_772 = _Cell(value_771)
                                                                _stmt_stack[-1].append(value_772)
                                                                value_773 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_772)
                                                                _stmt_stack[-1].append(value_773)
                                                                value_774 = _Cell(value_773)
                                                                _stmt_stack[-1].append(value_774)
                                                                value_775 = " "
                                                                value_776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_775,))
                                                                _stmt_stack[-1].append(value_776)
                                                                value_777 = _Cell(value_776)
                                                                _stmt_stack[-1].append(value_777)
                                                                value_778 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_774, value_777)
                                                                _stmt_stack[-1].append(value_778)
                                                                value_779 = _Cell(value_778)
                                                                _stmt_stack[-1].append(value_779)
                                                                value_780 = local_t2p_l86_e42fdd540d_692
                                                                value_781 = _Cell(value_780)
                                                                _stmt_stack[-1].append(value_781)
                                                                value_782 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_781)
                                                                _stmt_stack[-1].append(value_782)
                                                                value_783 = _Cell(value_782)
                                                                _stmt_stack[-1].append(value_783)
                                                                value_784 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_784)
                                                                value_785 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_783, value_784)
                                                                _stmt_stack[-1].append(value_785)
                                                                value_786 = _Cell(value_785)
                                                                _stmt_stack[-1].append(value_786)
                                                                value_787 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_786)
                                                                _stmt_stack[-1].append(value_787)
                                                                value_788 = _Cell(value_787)
                                                                _stmt_stack[-1].append(value_788)
                                                                value_789 = ""
                                                                value_790 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_789,))
                                                                _stmt_stack[-1].append(value_790)
                                                                value_791 = _Cell(value_790)
                                                                _stmt_stack[-1].append(value_791)
                                                                value_792 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_788, value_791)
                                                                _stmt_stack[-1].append(value_792)
                                                                value_793 = _Cell(value_792)
                                                                _stmt_stack[-1].append(value_793)
                                                                value_794 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_779, value_793)
                                                                _stmt_stack[-1].append(value_794)
                                                                value_795 = _Cell(value_794)
                                                                _stmt_stack[-1].append(value_795)
                                                                value_796 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_765, value_795)
                                                                _stmt_stack[-1].append(value_796)
                                                                raise _Return(value_796)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_797 = "پێویستە بە لایەنی کەمەوە "
                                                        value_798 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_797,))
                                                        _stmt_stack[-1].append(value_798)
                                                        value_799 = _Cell(value_798)
                                                        _stmt_stack[-1].append(value_799)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_800 = local_t2p_l44_98e87f3811_6.get()
                                                                _stmt_stack[-1].append(value_800)
                                                                value_801 = _Cell(value_800)
                                                                _stmt_stack[-1].append(value_801)
                                                                value_802 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_802)
                                                                value_803 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_801, value_802)
                                                                _stmt_stack[-1].append(value_803)
                                                                local_t2p_l92_887e886a3b_803 = value_803
                                                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_803)
                                                            with _roots.heap.statement_context:
                                                                value_805 = local_t2p_l92_887e886a3b_803
                                                                value_806 = _Cell(value_805)
                                                                _stmt_stack[-1].append(value_806)
                                                                value_807 = "toString"
                                                                value_808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_807,))
                                                                _stmt_stack[-1].append(value_808)
                                                                value_809 = _Cell(value_808)
                                                                _stmt_stack[-1].append(value_809)
                                                                value_810 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_806, value_809)
                                                                _stmt_stack[-1].append(value_810)
                                                                local_t2p_l93_bae8f70828_810 = value_810
                                                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_810)
                                                            with _roots.heap.statement_context:
                                                                value_812 = local_t2p_l92_887e886a3b_803
                                                                value_813 = _Cell(value_812)
                                                                _stmt_stack[-1].append(value_813)
                                                                value_814 = local_t2p_l93_bae8f70828_810
                                                                value_815 = _Cell(value_814)
                                                                _stmt_stack[-1].append(value_815)
                                                                value_816 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_813, value_815)
                                                                _stmt_stack[-1].append(value_816)
                                                                local_t2p_l94_457d2acd90_816 = value_816
                                                                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_816)
                                                            value_818 = local_t2p_l94_457d2acd90_816
                                                            value_819 = _Cell(value_818)
                                                            _stmt_stack[-1].append(value_819)
                                                            value_820 = local_t2p_l92_887e886a3b_803
                                                            value_821 = _Cell(value_820)
                                                            _stmt_stack[-1].append(value_821)
                                                            value_822 = local_t2p_l93_bae8f70828_810
                                                            value_823 = _Cell(value_822)
                                                            _stmt_stack[-1].append(value_823)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_824 = _Vector([], 0)
                                                                    local_t2p_l95_83189293b8_824 = _roots.bind(_Cell(value_824))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_826 = _roots.keep(local_t2p_l95_83189293b8_824)
                                                                value_827 = value_826
                                                            value_828 = _Cell(value_827)
                                                            _stmt_stack[-1].append(value_828)
                                                            value_829 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_819, value_821, value_823, value_828)
                                                            _stmt_stack[-1].append(value_829)
                                                            value_830 = value_829
                                                        value_831 = _Cell(value_830)
                                                        _stmt_stack[-1].append(value_831)
                                                        value_832 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_831)
                                                        _stmt_stack[-1].append(value_832)
                                                        value_833 = _Cell(value_832)
                                                        _stmt_stack[-1].append(value_833)
                                                        value_834 = " بێت"
                                                        value_835 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_834,))
                                                        _stmt_stack[-1].append(value_835)
                                                        value_836 = _Cell(value_835)
                                                        _stmt_stack[-1].append(value_836)
                                                        value_837 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_833, value_836)
                                                        _stmt_stack[-1].append(value_837)
                                                        value_838 = _Cell(value_837)
                                                        _stmt_stack[-1].append(value_838)
                                                        value_839 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_799, value_838)
                                                        _stmt_stack[-1].append(value_839)
                                                        raise _Return(value_839)
                                        value_689()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_840 = local_t2p_l46_1d7e83e9bb_12
                                    value_841 = value_840 <= 4
                                    if value_841:
                                        def value_842():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_843 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_843)
                                                        value_844 = _Cell(False)
                                                        _stmt_stack[-1].append(value_844)
                                                        value_845 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_843, value_844)
                                                        _stmt_stack[-1].append(value_845)
                                                        local_t2p_l96_15cb31a92e_845 = value_845
                                                        _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_845)
                                                    with _roots.heap.statement_context:
                                                        value_847 = local_t2p_l96_15cb31a92e_845
                                                        value_848 = _Cell(value_847)
                                                        _stmt_stack[-1].append(value_848)
                                                        value_849 = local_t2p_l44_98e87f3811_6.get()
                                                        _stmt_stack[-1].append(value_849)
                                                        value_850 = _Cell(value_849)
                                                        _stmt_stack[-1].append(value_850)
                                                        value_851 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_848, value_850)
                                                    with _roots.heap.statement_context:
                                                        value_852 = local_t2p_l96_15cb31a92e_845
                                                        value_853 = _Cell(value_852)
                                                        _stmt_stack[-1].append(value_853)
                                                        value_854 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_853)
                                                        _stmt_stack[-1].append(value_854)
                                                        value_855 = _Cell(value_854)
                                                        _stmt_stack[-1].append(value_855)
                                                        value_856 = _Cell("format")
                                                        _stmt_stack[-1].append(value_856)
                                                        value_857 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_855, value_856)
                                                        _stmt_stack[-1].append(value_857)
                                                        value_858 = _Cell(value_857)
                                                        _stmt_stack[-1].append(value_858)
                                                        value_859 = "starts_with"
                                                        value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_859,))
                                                        _stmt_stack[-1].append(value_860)
                                                        value_861 = _Cell(value_860)
                                                        _stmt_stack[-1].append(value_861)
                                                        value_862 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_858, value_861)
                                                        value_863 = value_862
                                                        value_864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_863,))
                                                        _stmt_stack[-1].append(value_864)
                                                        value_865 = _Cell(value_864)
                                                        _stmt_stack[-1].append(value_865)
                                                        value_866 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_865)
                                                        if value_866:
                                                            with _roots.heap.statement_context:
                                                                value_867 = "دەقی نادروست: پێویستە دەستپێبکات بە \""
                                                                value_868 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_867,))
                                                                _stmt_stack[-1].append(value_868)
                                                                value_869 = _Cell(value_868)
                                                                _stmt_stack[-1].append(value_869)
                                                                value_870 = local_t2p_l96_15cb31a92e_845
                                                                value_871 = _Cell(value_870)
                                                                _stmt_stack[-1].append(value_871)
                                                                value_872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_871)
                                                                _stmt_stack[-1].append(value_872)
                                                                value_873 = _Cell(value_872)
                                                                _stmt_stack[-1].append(value_873)
                                                                value_874 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_874)
                                                                value_875 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_873, value_874)
                                                                _stmt_stack[-1].append(value_875)
                                                                value_876 = _Cell(value_875)
                                                                _stmt_stack[-1].append(value_876)
                                                                value_877 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_876)
                                                                _stmt_stack[-1].append(value_877)
                                                                value_878 = _Cell(value_877)
                                                                _stmt_stack[-1].append(value_878)
                                                                value_879 = "\""
                                                                value_880 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_879,))
                                                                _stmt_stack[-1].append(value_880)
                                                                value_881 = _Cell(value_880)
                                                                _stmt_stack[-1].append(value_881)
                                                                value_882 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_878, value_881)
                                                                _stmt_stack[-1].append(value_882)
                                                                value_883 = _Cell(value_882)
                                                                _stmt_stack[-1].append(value_883)
                                                                value_884 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_869, value_883)
                                                                _stmt_stack[-1].append(value_884)
                                                                raise _Return(value_884)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_885 = local_t2p_l96_15cb31a92e_845
                                                        value_886 = _Cell(value_885)
                                                        _stmt_stack[-1].append(value_886)
                                                        value_887 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_886)
                                                        _stmt_stack[-1].append(value_887)
                                                        value_888 = _Cell(value_887)
                                                        _stmt_stack[-1].append(value_888)
                                                        value_889 = _Cell("format")
                                                        _stmt_stack[-1].append(value_889)
                                                        value_890 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_888, value_889)
                                                        _stmt_stack[-1].append(value_890)
                                                        value_891 = _Cell(value_890)
                                                        _stmt_stack[-1].append(value_891)
                                                        value_892 = "ends_with"
                                                        value_893 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_892,))
                                                        _stmt_stack[-1].append(value_893)
                                                        value_894 = _Cell(value_893)
                                                        _stmt_stack[-1].append(value_894)
                                                        value_895 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_891, value_894)
                                                        value_896 = value_895
                                                        value_897 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_896,))
                                                        _stmt_stack[-1].append(value_897)
                                                        value_898 = _Cell(value_897)
                                                        _stmt_stack[-1].append(value_898)
                                                        value_899 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_898)
                                                        if value_899:
                                                            with _roots.heap.statement_context:
                                                                value_900 = "دەقی نادروست: پێویستە کۆتاییبێت بە \""
                                                                value_901 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_900,))
                                                                _stmt_stack[-1].append(value_901)
                                                                value_902 = _Cell(value_901)
                                                                _stmt_stack[-1].append(value_902)
                                                                value_903 = local_t2p_l96_15cb31a92e_845
                                                                value_904 = _Cell(value_903)
                                                                _stmt_stack[-1].append(value_904)
                                                                value_905 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_904)
                                                                _stmt_stack[-1].append(value_905)
                                                                value_906 = _Cell(value_905)
                                                                _stmt_stack[-1].append(value_906)
                                                                value_907 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_907)
                                                                value_908 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_906, value_907)
                                                                _stmt_stack[-1].append(value_908)
                                                                value_909 = _Cell(value_908)
                                                                _stmt_stack[-1].append(value_909)
                                                                value_910 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_909)
                                                                _stmt_stack[-1].append(value_910)
                                                                value_911 = _Cell(value_910)
                                                                _stmt_stack[-1].append(value_911)
                                                                value_912 = "\""
                                                                value_913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_912,))
                                                                _stmt_stack[-1].append(value_913)
                                                                value_914 = _Cell(value_913)
                                                                _stmt_stack[-1].append(value_914)
                                                                value_915 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_911, value_914)
                                                                _stmt_stack[-1].append(value_915)
                                                                value_916 = _Cell(value_915)
                                                                _stmt_stack[-1].append(value_916)
                                                                value_917 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_902, value_916)
                                                                _stmt_stack[-1].append(value_917)
                                                                raise _Return(value_917)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_918 = local_t2p_l96_15cb31a92e_845
                                                        value_919 = _Cell(value_918)
                                                        _stmt_stack[-1].append(value_919)
                                                        value_920 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_919)
                                                        _stmt_stack[-1].append(value_920)
                                                        value_921 = _Cell(value_920)
                                                        _stmt_stack[-1].append(value_921)
                                                        value_922 = _Cell("format")
                                                        _stmt_stack[-1].append(value_922)
                                                        value_923 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_921, value_922)
                                                        _stmt_stack[-1].append(value_923)
                                                        value_924 = _Cell(value_923)
                                                        _stmt_stack[-1].append(value_924)
                                                        value_925 = "includes"
                                                        value_926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_925,))
                                                        _stmt_stack[-1].append(value_926)
                                                        value_927 = _Cell(value_926)
                                                        _stmt_stack[-1].append(value_927)
                                                        value_928 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_924, value_927)
                                                        value_929 = value_928
                                                        value_930 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_929,))
                                                        _stmt_stack[-1].append(value_930)
                                                        value_931 = _Cell(value_930)
                                                        _stmt_stack[-1].append(value_931)
                                                        value_932 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_931)
                                                        if value_932:
                                                            with _roots.heap.statement_context:
                                                                value_933 = "دەقی نادروست: پێویستە \""
                                                                value_934 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_933,))
                                                                _stmt_stack[-1].append(value_934)
                                                                value_935 = _Cell(value_934)
                                                                _stmt_stack[-1].append(value_935)
                                                                value_936 = local_t2p_l96_15cb31a92e_845
                                                                value_937 = _Cell(value_936)
                                                                _stmt_stack[-1].append(value_937)
                                                                value_938 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_937)
                                                                _stmt_stack[-1].append(value_938)
                                                                value_939 = _Cell(value_938)
                                                                _stmt_stack[-1].append(value_939)
                                                                value_940 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_940)
                                                                value_941 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_939, value_940)
                                                                _stmt_stack[-1].append(value_941)
                                                                value_942 = _Cell(value_941)
                                                                _stmt_stack[-1].append(value_942)
                                                                value_943 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_942)
                                                                _stmt_stack[-1].append(value_943)
                                                                value_944 = _Cell(value_943)
                                                                _stmt_stack[-1].append(value_944)
                                                                value_945 = "\" لەخۆبگرێت"
                                                                value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_945,))
                                                                _stmt_stack[-1].append(value_946)
                                                                value_947 = _Cell(value_946)
                                                                _stmt_stack[-1].append(value_947)
                                                                value_948 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_944, value_947)
                                                                _stmt_stack[-1].append(value_948)
                                                                value_949 = _Cell(value_948)
                                                                _stmt_stack[-1].append(value_949)
                                                                value_950 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_935, value_949)
                                                                _stmt_stack[-1].append(value_950)
                                                                raise _Return(value_950)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_951 = local_t2p_l96_15cb31a92e_845
                                                        value_952 = _Cell(value_951)
                                                        _stmt_stack[-1].append(value_952)
                                                        value_953 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_952)
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = _Cell(value_953)
                                                        _stmt_stack[-1].append(value_954)
                                                        value_955 = _Cell("format")
                                                        _stmt_stack[-1].append(value_955)
                                                        value_956 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_954, value_955)
                                                        _stmt_stack[-1].append(value_956)
                                                        value_957 = _Cell(value_956)
                                                        _stmt_stack[-1].append(value_957)
                                                        value_958 = "regex"
                                                        value_959 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_958,))
                                                        _stmt_stack[-1].append(value_959)
                                                        value_960 = _Cell(value_959)
                                                        _stmt_stack[-1].append(value_960)
                                                        value_961 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_957, value_960)
                                                        value_962 = value_961
                                                        value_963 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_962,))
                                                        _stmt_stack[-1].append(value_963)
                                                        value_964 = _Cell(value_963)
                                                        _stmt_stack[-1].append(value_964)
                                                        value_965 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_964)
                                                        if value_965:
                                                            with _roots.heap.statement_context:
                                                                value_966 = "دەقی نادروست: پێویستە لەگەڵ پاتێرنی "
                                                                value_967 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_966,))
                                                                _stmt_stack[-1].append(value_967)
                                                                value_968 = _Cell(value_967)
                                                                _stmt_stack[-1].append(value_968)
                                                                value_969 = local_t2p_l96_15cb31a92e_845
                                                                value_970 = _Cell(value_969)
                                                                _stmt_stack[-1].append(value_970)
                                                                value_971 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_970)
                                                                _stmt_stack[-1].append(value_971)
                                                                value_972 = _Cell(value_971)
                                                                _stmt_stack[-1].append(value_972)
                                                                value_973 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_973)
                                                                value_974 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_972, value_973)
                                                                _stmt_stack[-1].append(value_974)
                                                                value_975 = _Cell(value_974)
                                                                _stmt_stack[-1].append(value_975)
                                                                value_976 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_975)
                                                                _stmt_stack[-1].append(value_976)
                                                                value_977 = _Cell(value_976)
                                                                _stmt_stack[-1].append(value_977)
                                                                value_978 = " بگونجێت"
                                                                value_979 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_978,))
                                                                _stmt_stack[-1].append(value_979)
                                                                value_980 = _Cell(value_979)
                                                                _stmt_stack[-1].append(value_980)
                                                                value_981 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_977, value_980)
                                                                _stmt_stack[-1].append(value_981)
                                                                value_982 = _Cell(value_981)
                                                                _stmt_stack[-1].append(value_982)
                                                                value_983 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_968, value_982)
                                                                _stmt_stack[-1].append(value_983)
                                                                raise _Return(value_983)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_984 = "بەهای "
                                                        value_985 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_984,))
                                                        _stmt_stack[-1].append(value_985)
                                                        value_986 = _Cell(value_985)
                                                        _stmt_stack[-1].append(value_986)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_987 = local_t2p_l39_f5e4bdac94_1.get()
                                                                _stmt_stack[-1].append(value_987)
                                                                value_988 = _Cell(value_987)
                                                                _stmt_stack[-1].append(value_988)
                                                                value_989 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_988)
                                                                _stmt_stack[-1].append(value_989)
                                                                value_990 = _Cell(value_989)
                                                                _stmt_stack[-1].append(value_990)
                                                                value_991 = local_t2p_l96_15cb31a92e_845
                                                                value_992 = _Cell(value_991)
                                                                _stmt_stack[-1].append(value_992)
                                                                value_993 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_992)
                                                                _stmt_stack[-1].append(value_993)
                                                                value_994 = _Cell(value_993)
                                                                _stmt_stack[-1].append(value_994)
                                                                value_995 = _Cell("format")
                                                                _stmt_stack[-1].append(value_995)
                                                                value_996 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_994, value_995)
                                                                _stmt_stack[-1].append(value_996)
                                                                value_997 = _Cell(value_996)
                                                                _stmt_stack[-1].append(value_997)
                                                                value_998 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_990, value_997)
                                                                _stmt_stack[-1].append(value_998)
                                                                local_t2p_l97_710aa6b62f_998 = value_998
                                                                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_998)
                                                            value_1000 = local_t2p_l97_710aa6b62f_998
                                                            value_1001 = value_1000.tag
                                                            value_1002 = value_1001 == 0
                                                            value_1003 = value_1002
                                                            if not value_1002:
                                                                value_1004 = local_t2p_l97_710aa6b62f_998
                                                                value_1005 = value_1004.tag
                                                                value_1006 = value_1005 == 1
                                                                value_1003 = value_1006
                                                            if value_1003:
                                                                value_1008 = local_t2p_l44_98e87f3811_6.get()
                                                                _stmt_stack[-1].append(value_1008)
                                                                value_1009 = _Cell(value_1008)
                                                                _stmt_stack[-1].append(value_1009)
                                                                value_1010 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1010)
                                                                value_1011 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1009, value_1010)
                                                                _stmt_stack[-1].append(value_1011)
                                                                value_1007 = value_1011
                                                            else:
                                                                value_1012 = local_t2p_l97_710aa6b62f_998
                                                                value_1007 = value_1012
                                                            value_1013 = _roots.keep(value_1007)
                                                        value_1014 = _Cell(value_1013)
                                                        _stmt_stack[-1].append(value_1014)
                                                        value_1015 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1014)
                                                        _stmt_stack[-1].append(value_1015)
                                                        value_1016 = _Cell(value_1015)
                                                        _stmt_stack[-1].append(value_1016)
                                                        value_1017 = " نادروستە"
                                                        value_1018 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1017,))
                                                        _stmt_stack[-1].append(value_1018)
                                                        value_1019 = _Cell(value_1018)
                                                        _stmt_stack[-1].append(value_1019)
                                                        value_1020 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1016, value_1019)
                                                        _stmt_stack[-1].append(value_1020)
                                                        value_1021 = _Cell(value_1020)
                                                        _stmt_stack[-1].append(value_1021)
                                                        value_1022 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_986, value_1021)
                                                        _stmt_stack[-1].append(value_1022)
                                                        raise _Return(value_1022)
                                        value_842()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1023 = local_t2p_l46_1d7e83e9bb_12
                                    value_1024 = value_1023 <= 5
                                    if value_1024:
                                        def value_1025():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1026 = "ژمارەی نادروست: دەبێت چەند هێندە بێت بۆ "
                                                value_1027 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1026,))
                                                _stmt_stack[-1].append(value_1027)
                                                value_1028 = _Cell(value_1027)
                                                _stmt_stack[-1].append(value_1028)
                                                value_1029 = local_t2p_l44_98e87f3811_6.get()
                                                _stmt_stack[-1].append(value_1029)
                                                value_1030 = _Cell(value_1029)
                                                _stmt_stack[-1].append(value_1030)
                                                value_1031 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1031)
                                                value_1032 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1030, value_1031)
                                                _stmt_stack[-1].append(value_1032)
                                                value_1033 = _Cell(value_1032)
                                                _stmt_stack[-1].append(value_1033)
                                                value_1034 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1033)
                                                _stmt_stack[-1].append(value_1034)
                                                value_1035 = _Cell(value_1034)
                                                _stmt_stack[-1].append(value_1035)
                                                value_1036 = ""
                                                value_1037 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1036,))
                                                _stmt_stack[-1].append(value_1037)
                                                value_1038 = _Cell(value_1037)
                                                _stmt_stack[-1].append(value_1038)
                                                value_1039 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1035, value_1038)
                                                _stmt_stack[-1].append(value_1039)
                                                value_1040 = _Cell(value_1039)
                                                _stmt_stack[-1].append(value_1040)
                                                value_1041 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1028, value_1040)
                                                _stmt_stack[-1].append(value_1041)
                                                raise _Return(value_1041)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1025()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_1042 = local_t2p_l46_1d7e83e9bb_12
                                    value_1043 = value_1042 <= 6
                                    if value_1043:
                                        def value_1044():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            with _roots.heap.statement_context:
                                                value_1045 = "کلیلی نەناسراو: "
                                                value_1046 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1045,))
                                                _stmt_stack[-1].append(value_1046)
                                                value_1047 = _Cell(value_1046)
                                                _stmt_stack[-1].append(value_1047)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1048 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_1048)
                                                        value_1049 = _Cell(value_1048)
                                                        _stmt_stack[-1].append(value_1049)
                                                        value_1050 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1049)
                                                        _stmt_stack[-1].append(value_1050)
                                                        local_t2p_l98_fb80d8a83a_1050 = value_1050
                                                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_1050)
                                                    with _roots.heap.statement_context:
                                                        value_1052 = local_t2p_l98_fb80d8a83a_1050
                                                        value_1053 = _Cell(value_1052)
                                                        _stmt_stack[-1].append(value_1053)
                                                        value_1054 = "joinValues"
                                                        value_1055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1054,))
                                                        _stmt_stack[-1].append(value_1055)
                                                        value_1056 = _Cell(value_1055)
                                                        _stmt_stack[-1].append(value_1056)
                                                        value_1057 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1053, value_1056)
                                                        _stmt_stack[-1].append(value_1057)
                                                        local_t2p_l99_92f082e013_1057 = value_1057
                                                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_1057)
                                                    with _roots.heap.statement_context:
                                                        value_1059 = local_t2p_l98_fb80d8a83a_1050
                                                        value_1060 = _Cell(value_1059)
                                                        _stmt_stack[-1].append(value_1060)
                                                        value_1061 = local_t2p_l99_92f082e013_1057
                                                        value_1062 = _Cell(value_1061)
                                                        _stmt_stack[-1].append(value_1062)
                                                        value_1063 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1060, value_1062)
                                                        _stmt_stack[-1].append(value_1063)
                                                        local_t2p_l100_b145b592de_1063 = value_1063
                                                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_1063)
                                                    value_1065 = local_t2p_l100_b145b592de_1063
                                                    value_1066 = _Cell(value_1065)
                                                    _stmt_stack[-1].append(value_1066)
                                                    value_1067 = local_t2p_l98_fb80d8a83a_1050
                                                    value_1068 = _Cell(value_1067)
                                                    _stmt_stack[-1].append(value_1068)
                                                    value_1069 = local_t2p_l99_92f082e013_1057
                                                    value_1070 = _Cell(value_1069)
                                                    _stmt_stack[-1].append(value_1070)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1071 = local_t2p_l44_98e87f3811_6.get()
                                                            _stmt_stack[-1].append(value_1071)
                                                            value_1072 = _Cell(value_1071)
                                                            _stmt_stack[-1].append(value_1072)
                                                            value_1073 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_1073)
                                                            value_1074 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1072, value_1073)
                                                            _stmt_stack[-1].append(value_1074)
                                                            value_1075 = _Cell(value_1074)
                                                            _stmt_stack[-1].append(value_1075)
                                                            value_1076 = ", "
                                                            value_1077 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1076,))
                                                            _stmt_stack[-1].append(value_1077)
                                                            value_1078 = _Cell(value_1077)
                                                            _stmt_stack[-1].append(value_1078)
                                                            value_1079 = _roots.keep(_Vector([value_1075, value_1078], 2))
                                                            local_t2p_l101_11840e347f_1079 = _roots.bind(_Cell(value_1079))
                                                        value_1081 = _roots.keep(local_t2p_l101_11840e347f_1079)
                                                        value_1082 = value_1081
                                                    value_1083 = _Cell(value_1082)
                                                    _stmt_stack[-1].append(value_1083)
                                                    value_1084 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1066, value_1068, value_1070, value_1083)
                                                    _stmt_stack[-1].append(value_1084)
                                                    value_1085 = value_1084
                                                value_1086 = _Cell(value_1085)
                                                _stmt_stack[-1].append(value_1086)
                                                value_1087 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1086)
                                                _stmt_stack[-1].append(value_1087)
                                                value_1088 = _Cell(value_1087)
                                                _stmt_stack[-1].append(value_1088)
                                                value_1089 = ""
                                                value_1090 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1089,))
                                                _stmt_stack[-1].append(value_1090)
                                                value_1091 = _Cell(value_1090)
                                                _stmt_stack[-1].append(value_1091)
                                                value_1092 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1088, value_1091)
                                                _stmt_stack[-1].append(value_1092)
                                                value_1093 = _Cell(value_1092)
                                                _stmt_stack[-1].append(value_1093)
                                                value_1094 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1047, value_1093)
                                                _stmt_stack[-1].append(value_1094)
                                                raise _Return(value_1094)
                                        value_1044()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1095 = local_t2p_l46_1d7e83e9bb_12
                                    value_1096 = value_1095 <= 7
                                    if value_1096:
                                        def value_1097():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1098 = "کلیلی نادروست لە "
                                                value_1099 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1098,))
                                                _stmt_stack[-1].append(value_1099)
                                                value_1100 = _Cell(value_1099)
                                                _stmt_stack[-1].append(value_1100)
                                                value_1101 = local_t2p_l44_98e87f3811_6.get()
                                                _stmt_stack[-1].append(value_1101)
                                                value_1102 = _Cell(value_1101)
                                                _stmt_stack[-1].append(value_1102)
                                                value_1103 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1103)
                                                value_1104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1102, value_1103)
                                                _stmt_stack[-1].append(value_1104)
                                                value_1105 = _Cell(value_1104)
                                                _stmt_stack[-1].append(value_1105)
                                                value_1106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1105)
                                                _stmt_stack[-1].append(value_1106)
                                                value_1107 = _Cell(value_1106)
                                                _stmt_stack[-1].append(value_1107)
                                                value_1108 = ""
                                                value_1109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1108,))
                                                _stmt_stack[-1].append(value_1109)
                                                value_1110 = _Cell(value_1109)
                                                _stmt_stack[-1].append(value_1110)
                                                value_1111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1107, value_1110)
                                                _stmt_stack[-1].append(value_1111)
                                                value_1112 = _Cell(value_1111)
                                                _stmt_stack[-1].append(value_1112)
                                                value_1113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1100, value_1112)
                                                _stmt_stack[-1].append(value_1113)
                                                raise _Return(value_1113)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1097()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_1114 = local_t2p_l46_1d7e83e9bb_12
                                    value_1115 = value_1114 <= 8
                                    if value_1115:
                                        def value_1116():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1117 = local_t2p_l44_98e87f3811_6.get()
                                                        _stmt_stack[-1].append(value_1117)
                                                        value_1118 = _Cell(value_1117)
                                                        _stmt_stack[-1].append(value_1118)
                                                        value_1119 = _Cell("options")
                                                        _stmt_stack[-1].append(value_1119)
                                                        value_1120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1118, value_1119)
                                                        _stmt_stack[-1].append(value_1120)
                                                        local_t2p_l102_cfdbf1cea5_1120 = _roots.bind(_Cell(value_1120))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_1122 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_1122:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_1123 = local_t2p_l102_cfdbf1cea5_1120.get()
                                                                    _stmt_stack[-1].append(value_1123)
                                                                    value_1124 = _Cell(value_1123)
                                                                    _stmt_stack[-1].append(value_1124)
                                                                    value_1125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1124)
                                                                    if value_1125:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1126 = _Cell("Array")
                                                                                    _stmt_stack[-1].append(value_1126)
                                                                                    value_1127 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_1127)
                                                                                    value_1128 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1126, value_1127)
                                                                                    _stmt_stack[-1].append(value_1128)
                                                                                    local_t2p_l103_c6600a5705_1128 = value_1128
                                                                                    _roots.scopes[-1].append(local_t2p_l103_c6600a5705_1128)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1130 = local_t2p_l103_c6600a5705_1128
                                                                                    value_1131 = _Cell(value_1130)
                                                                                    _stmt_stack[-1].append(value_1131)
                                                                                    value_1132 = "isArray"
                                                                                    value_1133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1132,))
                                                                                    _stmt_stack[-1].append(value_1133)
                                                                                    value_1134 = _Cell(value_1133)
                                                                                    _stmt_stack[-1].append(value_1134)
                                                                                    value_1135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1131, value_1134)
                                                                                    _stmt_stack[-1].append(value_1135)
                                                                                    local_t2p_l104_7e36effbcb_1135 = value_1135
                                                                                    _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_1135)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1137 = local_t2p_l103_c6600a5705_1128
                                                                                    value_1138 = _Cell(value_1137)
                                                                                    _stmt_stack[-1].append(value_1138)
                                                                                    value_1139 = local_t2p_l104_7e36effbcb_1135
                                                                                    value_1140 = _Cell(value_1139)
                                                                                    _stmt_stack[-1].append(value_1140)
                                                                                    value_1141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1138, value_1140)
                                                                                    _stmt_stack[-1].append(value_1141)
                                                                                    local_t2p_l105_94afa48e74_1141 = value_1141
                                                                                    _roots.scopes[-1].append(local_t2p_l105_94afa48e74_1141)
                                                                                value_1143 = local_t2p_l105_94afa48e74_1141
                                                                                value_1144 = _Cell(value_1143)
                                                                                _stmt_stack[-1].append(value_1144)
                                                                                value_1145 = local_t2p_l103_c6600a5705_1128
                                                                                value_1146 = _Cell(value_1145)
                                                                                _stmt_stack[-1].append(value_1146)
                                                                                value_1147 = local_t2p_l104_7e36effbcb_1135
                                                                                value_1148 = _Cell(value_1147)
                                                                                _stmt_stack[-1].append(value_1148)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1149 = local_t2p_l44_98e87f3811_6.get()
                                                                                        _stmt_stack[-1].append(value_1149)
                                                                                        value_1150 = _Cell(value_1149)
                                                                                        _stmt_stack[-1].append(value_1150)
                                                                                        value_1151 = _Cell("options")
                                                                                        _stmt_stack[-1].append(value_1151)
                                                                                        value_1152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1150, value_1151)
                                                                                        _stmt_stack[-1].append(value_1152)
                                                                                        value_1153 = _Cell(value_1152)
                                                                                        _stmt_stack[-1].append(value_1153)
                                                                                        value_1154 = _roots.keep(_Vector([value_1153], 1))
                                                                                        local_t2p_l106_ce297db04e_1154 = _roots.bind(_Cell(value_1154))
                                                                                    value_1156 = _roots.keep(local_t2p_l106_ce297db04e_1154)
                                                                                    value_1157 = value_1156
                                                                                value_1158 = _Cell(value_1157)
                                                                                _stmt_stack[-1].append(value_1158)
                                                                                value_1159 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1144, value_1146, value_1148, value_1158)
                                                                                _stmt_stack[-1].append(value_1159)
                                                                                value_1160 = value_1159
                                                                            local_t2p_l102_cfdbf1cea5_1120.value = value_1160
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_1161 = local_t2p_l102_cfdbf1cea5_1120.get()
                                                                    _stmt_stack[-1].append(value_1161)
                                                                    value_1162 = _Cell(value_1161)
                                                                    _stmt_stack[-1].append(value_1162)
                                                                    value_1163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1162)
                                                                    if value_1163:
                                                                        with _roots.heap.statement_context:
                                                                            value_1164 = local_t2p_l44_98e87f3811_6.get()
                                                                            _stmt_stack[-1].append(value_1164)
                                                                            value_1165 = _Cell(value_1164)
                                                                            _stmt_stack[-1].append(value_1165)
                                                                            value_1166 = _Cell("options")
                                                                            _stmt_stack[-1].append(value_1166)
                                                                            value_1167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1165, value_1166)
                                                                            _stmt_stack[-1].append(value_1167)
                                                                            value_1168 = _Cell(value_1167)
                                                                            _stmt_stack[-1].append(value_1168)
                                                                            value_1169 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_1169)
                                                                            value_1170 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1168, value_1169)
                                                                            _stmt_stack[-1].append(value_1170)
                                                                            value_1171 = _Cell(value_1170)
                                                                            _stmt_stack[-1].append(value_1171)
                                                                            value_1172 = 0.0
                                                                            value_1173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1172,))
                                                                            _stmt_stack[-1].append(value_1173)
                                                                            value_1174 = _Cell(value_1173)
                                                                            _stmt_stack[-1].append(value_1174)
                                                                            value_1175 = _Cell("Gt")
                                                                            _stmt_stack[-1].append(value_1175)
                                                                            value_1176 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1171, value_1174, value_1175)
                                                                            value_1177 = value_1176
                                                                            value_1178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1177,))
                                                                            _stmt_stack[-1].append(value_1178)
                                                                            local_t2p_l102_cfdbf1cea5_1120.value = value_1178
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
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
                                                    value_1179 = local_t2p_l102_cfdbf1cea5_1120.get()
                                                    _stmt_stack[-1].append(value_1179)
                                                    value_1180 = value_1179
                                                value_1181 = _Cell(value_1180)
                                                _stmt_stack[-1].append(value_1181)
                                                value_1182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1181)
                                                if value_1182:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1183 = _Cell("opts")
                                                            _stmt_stack[-1].append(value_1183)
                                                            value_1184 = _Cell(False)
                                                            _stmt_stack[-1].append(value_1184)
                                                            value_1185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1183, value_1184)
                                                            _stmt_stack[-1].append(value_1185)
                                                            local_t2p_l107_4e12ac27c8_1185 = value_1185
                                                            _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_1185)
                                                        with _roots.heap.statement_context:
                                                            value_1187 = local_t2p_l107_4e12ac27c8_1185
                                                            value_1188 = _Cell(value_1187)
                                                            _stmt_stack[-1].append(value_1188)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1189 = local_t2p_l44_98e87f3811_6.get()
                                                                            _stmt_stack[-1].append(value_1189)
                                                                            value_1190 = _Cell(value_1189)
                                                                            _stmt_stack[-1].append(value_1190)
                                                                            value_1191 = _Cell("options")
                                                                            _stmt_stack[-1].append(value_1191)
                                                                            value_1192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1190, value_1191)
                                                                            _stmt_stack[-1].append(value_1192)
                                                                            local_t2p_l108_d9cd7b3475_1192 = value_1192
                                                                            _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_1192)
                                                                        with _roots.heap.statement_context:
                                                                            value_1194 = local_t2p_l108_d9cd7b3475_1192
                                                                            value_1195 = _Cell(value_1194)
                                                                            _stmt_stack[-1].append(value_1195)
                                                                            value_1196 = "map"
                                                                            value_1197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1196,))
                                                                            _stmt_stack[-1].append(value_1197)
                                                                            value_1198 = _Cell(value_1197)
                                                                            _stmt_stack[-1].append(value_1198)
                                                                            value_1199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1195, value_1198)
                                                                            _stmt_stack[-1].append(value_1199)
                                                                            local_t2p_l109_9cb708f1bd_1199 = value_1199
                                                                            _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_1199)
                                                                        with _roots.heap.statement_context:
                                                                            value_1201 = local_t2p_l108_d9cd7b3475_1192
                                                                            value_1202 = _Cell(value_1201)
                                                                            _stmt_stack[-1].append(value_1202)
                                                                            value_1203 = local_t2p_l109_9cb708f1bd_1199
                                                                            value_1204 = _Cell(value_1203)
                                                                            _stmt_stack[-1].append(value_1204)
                                                                            value_1205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1202, value_1204)
                                                                            _stmt_stack[-1].append(value_1205)
                                                                            local_t2p_l110_ea352cdc7a_1205 = value_1205
                                                                            _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_1205)
                                                                        value_1207 = local_t2p_l110_ea352cdc7a_1205
                                                                        value_1208 = _Cell(value_1207)
                                                                        _stmt_stack[-1].append(value_1208)
                                                                        value_1209 = local_t2p_l108_d9cd7b3475_1192
                                                                        value_1210 = _Cell(value_1209)
                                                                        _stmt_stack[-1].append(value_1210)
                                                                        value_1211 = local_t2p_l109_9cb708f1bd_1199
                                                                        value_1212 = _Cell(value_1211)
                                                                        _stmt_stack[-1].append(value_1212)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1213 = _Cell("")
                                                                                _stmt_stack[-1].append(value_1213)
                                                                                value_1214 = _Cell(1.0)
                                                                                _stmt_stack[-1].append(value_1214)
                                                                                value_1215 = _Cell("(o) => `'${o}'`")
                                                                                _stmt_stack[-1].append(value_1215)
                                                                                value_1216 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_1216)
                                                                                value_1217 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_1217)
                                                                                def value_1218():
                                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                                        return fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                    def clone():
                                                                                        return value_1218()
                                                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_51c9a0aafb), (state, ))
                                                                                value_1219 = _roots.keep(value_1218())
                                                                                value_1220 = _Cell(value_1219)
                                                                                _stmt_stack[-1].append(value_1220)
                                                                                value_1221 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1213, value_1214, value_1215, value_1216, value_1217, value_1220)
                                                                                _stmt_stack[-1].append(value_1221)
                                                                                value_1222 = _Cell(value_1221)
                                                                                _stmt_stack[-1].append(value_1222)
                                                                                value_1223 = _roots.keep(_Vector([value_1222], 1))
                                                                                local_t2p_l111_90fcc95819_1223 = _roots.bind(_Cell(value_1223))
                                                                            value_1225 = _roots.keep(local_t2p_l111_90fcc95819_1223)
                                                                            value_1226 = value_1225
                                                                        value_1227 = _Cell(value_1226)
                                                                        _stmt_stack[-1].append(value_1227)
                                                                        value_1228 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1208, value_1210, value_1212, value_1227)
                                                                        _stmt_stack[-1].append(value_1228)
                                                                        value_1229 = value_1228
                                                                    local_t2p_l112_d2555c70f0_1229 = value_1229
                                                                    _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_1229)
                                                                with _roots.heap.statement_context:
                                                                    value_1231 = local_t2p_l112_d2555c70f0_1229
                                                                    value_1232 = _Cell(value_1231)
                                                                    _stmt_stack[-1].append(value_1232)
                                                                    value_1233 = "join"
                                                                    value_1234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1233,))
                                                                    _stmt_stack[-1].append(value_1234)
                                                                    value_1235 = _Cell(value_1234)
                                                                    _stmt_stack[-1].append(value_1235)
                                                                    value_1236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1232, value_1235)
                                                                    _stmt_stack[-1].append(value_1236)
                                                                    local_t2p_l113_2af19f2002_1236 = value_1236
                                                                    _roots.scopes[-1].append(local_t2p_l113_2af19f2002_1236)
                                                                with _roots.heap.statement_context:
                                                                    value_1238 = local_t2p_l112_d2555c70f0_1229
                                                                    value_1239 = _Cell(value_1238)
                                                                    _stmt_stack[-1].append(value_1239)
                                                                    value_1240 = local_t2p_l113_2af19f2002_1236
                                                                    value_1241 = _Cell(value_1240)
                                                                    _stmt_stack[-1].append(value_1241)
                                                                    value_1242 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1239, value_1241)
                                                                    _stmt_stack[-1].append(value_1242)
                                                                    local_t2p_l114_c1b047f1d0_1242 = value_1242
                                                                    _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_1242)
                                                                value_1244 = local_t2p_l114_c1b047f1d0_1242
                                                                value_1245 = _Cell(value_1244)
                                                                _stmt_stack[-1].append(value_1245)
                                                                value_1246 = local_t2p_l112_d2555c70f0_1229
                                                                value_1247 = _Cell(value_1246)
                                                                _stmt_stack[-1].append(value_1247)
                                                                value_1248 = local_t2p_l113_2af19f2002_1236
                                                                value_1249 = _Cell(value_1248)
                                                                _stmt_stack[-1].append(value_1249)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1250 = " | "
                                                                        value_1251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1250,))
                                                                        value_1252 = _Cell(value_1251)
                                                                        value_1253 = _Vector([value_1252], 1)
                                                                        local_t2p_l115_7d3eede67d_1253 = _roots.bind(_Cell(value_1253))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_1255 = _roots.keep(local_t2p_l115_7d3eede67d_1253)
                                                                    value_1256 = value_1255
                                                                value_1257 = _Cell(value_1256)
                                                                _stmt_stack[-1].append(value_1257)
                                                                value_1258 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1245, value_1247, value_1249, value_1257)
                                                                _stmt_stack[-1].append(value_1258)
                                                                value_1259 = value_1258
                                                            value_1260 = _Cell(value_1259)
                                                            _stmt_stack[-1].append(value_1260)
                                                            value_1261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1188, value_1260)
                                                        with _roots.heap.statement_context:
                                                            value_1262 = "بەهای نەناسراو هەیە. بەهای چاوەڕوانکراو: "
                                                            value_1263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1262,))
                                                            _stmt_stack[-1].append(value_1263)
                                                            value_1264 = _Cell(value_1263)
                                                            _stmt_stack[-1].append(value_1264)
                                                            value_1265 = local_t2p_l107_4e12ac27c8_1185
                                                            value_1266 = _Cell(value_1265)
                                                            _stmt_stack[-1].append(value_1266)
                                                            value_1267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1266)
                                                            _stmt_stack[-1].append(value_1267)
                                                            value_1268 = _Cell(value_1267)
                                                            _stmt_stack[-1].append(value_1268)
                                                            value_1269 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1268)
                                                            _stmt_stack[-1].append(value_1269)
                                                            value_1270 = _Cell(value_1269)
                                                            _stmt_stack[-1].append(value_1270)
                                                            value_1271 = ""
                                                            value_1272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1271,))
                                                            _stmt_stack[-1].append(value_1272)
                                                            value_1273 = _Cell(value_1272)
                                                            _stmt_stack[-1].append(value_1273)
                                                            value_1274 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1270, value_1273)
                                                            _stmt_stack[-1].append(value_1274)
                                                            value_1275 = _Cell(value_1274)
                                                            _stmt_stack[-1].append(value_1275)
                                                            value_1276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1264, value_1275)
                                                            _stmt_stack[-1].append(value_1276)
                                                            raise _Return(value_1276)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_1277 = "یەکگرتنی نادروست"
                                                value_1278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1277,))
                                                _stmt_stack[-1].append(value_1278)
                                                raise _Return(value_1278)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1116()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1279 = local_t2p_l46_1d7e83e9bb_12
                                    value_1280 = value_1279 <= 9
                                    if value_1280:
                                        def value_1281():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1282 = ""
                                                value_1283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1282,))
                                                _stmt_stack[-1].append(value_1283)
                                                value_1284 = _Cell(value_1283)
                                                _stmt_stack[-1].append(value_1284)
                                                value_1285 = local_t2p_l44_98e87f3811_6.get()
                                                _stmt_stack[-1].append(value_1285)
                                                value_1286 = _Cell(value_1285)
                                                _stmt_stack[-1].append(value_1286)
                                                value_1287 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1287)
                                                value_1288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1286, value_1287)
                                                _stmt_stack[-1].append(value_1288)
                                                value_1289 = _Cell(value_1288)
                                                _stmt_stack[-1].append(value_1289)
                                                value_1290 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1289)
                                                _stmt_stack[-1].append(value_1290)
                                                value_1291 = _Cell(value_1290)
                                                _stmt_stack[-1].append(value_1291)
                                                value_1292 = " بەهاکە نادروستە"
                                                value_1293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1292,))
                                                _stmt_stack[-1].append(value_1293)
                                                value_1294 = _Cell(value_1293)
                                                _stmt_stack[-1].append(value_1294)
                                                value_1295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1291, value_1294)
                                                _stmt_stack[-1].append(value_1295)
                                                value_1296 = _Cell(value_1295)
                                                _stmt_stack[-1].append(value_1296)
                                                value_1297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1284, value_1296)
                                                _stmt_stack[-1].append(value_1297)
                                                raise _Return(value_1297)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1281()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1298 = local_t2p_l46_1d7e83e9bb_12
                                    value_1299 = value_1298 <= 10
                                    if value_1299:
                                        def value_1300():
                                            nonlocal local_t2p_l46_1d7e83e9bb_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1301 = "تێکردەی نادروست"
                                                value_1302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1301,))
                                                _stmt_stack[-1].append(value_1302)
                                                raise _Return(value_1302)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1300()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_15:
                                if value_15.type_key == "_exception_46e4acba5d7563":
                                    with _roots.heap.scope_context:
                                        local_t2p_l116_1b5eaeac14_1302 = _roots.bind(_Cell(value_15.value))
                                else:
                                    raise
                        except BaseException as value_15:
                            value_14 = value_15
                        if not isinstance(value_14, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_14):
                                    pass
                            except BaseException as value_15:
                                value_14 = value_15
                        if value_14 is not None:
                            raise value_14
            _stmt_stack.append([])
            try:
                value_1304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1304)
                raise _Return(value_1304)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, local_t2p_l121_e79894b9e9_4, local_t2p_l122_6062ad4e09_5, local_t2p_l123_b768544202_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, local_t2p_l121_e79894b9e9_4, local_t2p_l122_6062ad4e09_5, local_t2p_l123_b768544202_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l118_0f6ac37989_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l119_ee62bc8e3f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l123_b768544202_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l120_83e9545801_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l121_e79894b9e9_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l123_b768544202_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_25ba895109(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae5125d114 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae5125d114(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae5125d114"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae5125d114, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae5125d114:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae5125d114 = True
    with state._heap.frame(state, (local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("getSizing")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l127_ca7e0756c7_6 = value_6
                _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l127_ca7e0756c7_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("Sizable")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l128_3a025aedb1_15 = value_15
                _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("FormatDictionary")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l129_56603719a4_19 = value_19
                _roots.scopes[-1].append(local_t2p_l129_56603719a4_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("TypeDictionary")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l130_57da4bd172_23 = value_23
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l127_ca7e0756c7_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("getSizing")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l128_3a025aedb1_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_90e5d45e14), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_27, value_28, value_29, value_30, value_31, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l128_3a025aedb1_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l131_8161343142_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l131_8161343142_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l131_8161343142_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("string")
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l132_5f21fb8a24_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l132_5f21fb8a24_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("unit")
                                _stmt_stack[-1].append(value_53)
                                value_54 = "پیت"
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_52, value_53, value_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l132_5f21fb8a24_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell("verb")
                                _stmt_stack[-1].append(value_60)
                                value_61 = "بێت"
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_59, value_60, value_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = local_t2p_l132_5f21fb8a24_49
                            value_66 = value_65
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l131_8161343142_44
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("file")
                        _stmt_stack[-1].append(value_71)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_72)
                                local_t2p_l133_93c8fd8dd5_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l133_93c8fd8dd5_72
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("unit")
                                _stmt_stack[-1].append(value_76)
                                value_77 = "بایت"
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_75, value_76, value_79)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_81 = local_t2p_l133_93c8fd8dd5_72
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("verb")
                                _stmt_stack[-1].append(value_83)
                                value_84 = "بێت"
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_83, value_86)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = local_t2p_l133_93c8fd8dd5_72
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l131_8161343142_44
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("array")
                        _stmt_stack[-1].append(value_94)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l134_a802cd0be7_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_95)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l134_a802cd0be7_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("unit")
                                _stmt_stack[-1].append(value_99)
                                value_100 = "دانە"
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_98, value_99, value_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l134_a802cd0be7_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell("verb")
                                _stmt_stack[-1].append(value_106)
                                value_107 = "بێت"
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_109)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_111 = local_t2p_l134_a802cd0be7_95
                            value_112 = value_111
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_93, value_94, value_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l131_8161343142_44
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("set")
                        _stmt_stack[-1].append(value_117)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l135_096085a258_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l135_096085a258_118)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l135_096085a258_118
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("unit")
                                _stmt_stack[-1].append(value_122)
                                value_123 = "دانە"
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_121, value_122, value_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_127 = local_t2p_l135_096085a258_118
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell("verb")
                                _stmt_stack[-1].append(value_129)
                                value_130 = "بێت"
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_128, value_129, value_132)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_134 = local_t2p_l135_096085a258_118
                            value_135 = value_134
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_116, value_117, value_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l131_8161343142_44
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("map")
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_141 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l136_ae846fa7aa_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_141)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l136_ae846fa7aa_141
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell("unit")
                                _stmt_stack[-1].append(value_145)
                                value_146 = "دانە"
                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_144, value_145, value_148)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l136_ae846fa7aa_141
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell("verb")
                                _stmt_stack[-1].append(value_152)
                                value_153 = "بێت"
                                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_151, value_152, value_155)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_157 = local_t2p_l136_ae846fa7aa_141
                            value_158 = value_157
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_139, value_140, value_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_161 = local_t2p_l131_8161343142_44
                    value_162 = value_161
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_163)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = local_t2p_l129_56603719a4_19
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l137_81d478ef98_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l137_81d478ef98_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l137_81d478ef98_167
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("regex")
                        _stmt_stack[-1].append(value_171)
                        value_172 = "regex"
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_170, value_171, value_174)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l137_81d478ef98_167
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("email")
                        _stmt_stack[-1].append(value_178)
                        value_179 = "ئیمەیڵ"
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_177, value_178, value_181)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l137_81d478ef98_167
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("url")
                        _stmt_stack[-1].append(value_185)
                        value_186 = "بەستەر (URL)"
                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_184, value_185, value_188)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_190 = local_t2p_l137_81d478ef98_167
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell("emoji")
                        _stmt_stack[-1].append(value_192)
                        value_193 = "ئیمۆجی"
                        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_191, value_192, value_195)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_197 = local_t2p_l137_81d478ef98_167
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("uuid")
                        _stmt_stack[-1].append(value_199)
                        value_200 = "UUID"
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_198, value_199, value_202)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_204 = local_t2p_l137_81d478ef98_167
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_206)
                        value_207 = "UUIDv4"
                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_205, value_206, value_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_211 = local_t2p_l137_81d478ef98_167
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_213)
                        value_214 = "UUIDv6"
                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_212, value_213, value_216)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_218 = local_t2p_l137_81d478ef98_167
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_220)
                        value_221 = "nanoid"
                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_219, value_220, value_223)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_225 = local_t2p_l137_81d478ef98_167
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell("guid")
                        _stmt_stack[-1].append(value_227)
                        value_228 = "GUID"
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_226, value_227, value_230)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_232 = local_t2p_l137_81d478ef98_167
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell("cuid")
                        _stmt_stack[-1].append(value_234)
                        value_235 = "cuid"
                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_233, value_234, value_237)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_239 = local_t2p_l137_81d478ef98_167
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_241)
                        value_242 = "cuid2"
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_240, value_241, value_244)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_246 = local_t2p_l137_81d478ef98_167
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell("ulid")
                        _stmt_stack[-1].append(value_248)
                        value_249 = "ULID"
                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_247, value_248, value_251)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_253 = local_t2p_l137_81d478ef98_167
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell("xid")
                        _stmt_stack[-1].append(value_255)
                        value_256 = "XID"
                        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_254, value_255, value_258)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_260 = local_t2p_l137_81d478ef98_167
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_262)
                        value_263 = "KSUID"
                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_261, value_262, value_265)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_267 = local_t2p_l137_81d478ef98_167
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("datetime")
                        _stmt_stack[-1].append(value_269)
                        value_270 = "ڕێکەوت و کات"
                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_268, value_269, value_272)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_274 = local_t2p_l137_81d478ef98_167
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell("date")
                        _stmt_stack[-1].append(value_276)
                        value_277 = "ڕێکەوت"
                        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_275, value_276, value_279)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_281 = local_t2p_l137_81d478ef98_167
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell("time")
                        _stmt_stack[-1].append(value_283)
                        value_284 = "کات"
                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_282, value_283, value_286)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l137_81d478ef98_167
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("duration")
                        _stmt_stack[-1].append(value_290)
                        value_291 = "ماوە"
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_289, value_290, value_293)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l137_81d478ef98_167
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_297)
                        value_298 = "ناونیشانی IPv4"
                        value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_296, value_297, value_300)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l137_81d478ef98_167
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_304)
                        value_305 = "ناونیشانی IPv6"
                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_303, value_304, value_307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_309 = local_t2p_l137_81d478ef98_167
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("mac")
                        _stmt_stack[-1].append(value_311)
                        value_312 = "ناونیشانی MAC"
                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_310, value_311, value_314)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_316 = local_t2p_l137_81d478ef98_167
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_318)
                        value_319 = "مەودای IPv4"
                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_317, value_318, value_321)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_323 = local_t2p_l137_81d478ef98_167
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_325)
                        value_326 = "مەودای IPv6"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_324, value_325, value_328)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_330 = local_t2p_l137_81d478ef98_167
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell("base64")
                        _stmt_stack[-1].append(value_332)
                        value_333 = "دەقی base64"
                        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_331, value_332, value_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_337 = local_t2p_l137_81d478ef98_167
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell("base64url")
                        _stmt_stack[-1].append(value_339)
                        value_340 = "دەقی base64url"
                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_338, value_339, value_342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_344 = local_t2p_l137_81d478ef98_167
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("json_string")
                        _stmt_stack[-1].append(value_346)
                        value_347 = "دەقی JSON"
                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_345, value_346, value_349)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l137_81d478ef98_167
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell("e164")
                        _stmt_stack[-1].append(value_353)
                        value_354 = "ژمارەی E.164"
                        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_352, value_353, value_356)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_358 = local_t2p_l137_81d478ef98_167
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_360)
                        value_361 = "ژمارەی کارتی کرێدیت"
                        value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_359, value_360, value_363)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_365 = local_t2p_l137_81d478ef98_167
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_367)
                        value_368 = "کۆدی دراو"
                        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_366, value_367, value_370)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_372 = local_t2p_l137_81d478ef98_167
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell("iban")
                        _stmt_stack[-1].append(value_374)
                        value_375 = "IBAN"
                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_373, value_374, value_377)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_379 = local_t2p_l137_81d478ef98_167
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell("jwt")
                        _stmt_stack[-1].append(value_381)
                        value_382 = "JWT"
                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell(value_383)
                        _stmt_stack[-1].append(value_384)
                        value_385 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_380, value_381, value_384)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_386 = local_t2p_l137_81d478ef98_167
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_388)
                        value_389 = "تێکردە"
                        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_389,))
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_387, value_388, value_391)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_393 = local_t2p_l137_81d478ef98_167
                    value_394 = value_393
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_166, value_395)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_397 = local_t2p_l130_57da4bd172_23
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_399)
                        local_t2p_l138_ca7e7b6362_399 = value_399
                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_399)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_401 = local_t2p_l138_ca7e7b6362_399
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell("nan")
                        _stmt_stack[-1].append(value_403)
                        value_404 = "NaN"
                        value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_402, value_403, value_406)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_408 = local_t2p_l138_ca7e7b6362_399
                        value_409 = _Cell(value_408)
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell("string")
                        _stmt_stack[-1].append(value_410)
                        value_411 = "نووسین"
                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_409, value_410, value_413)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_415 = local_t2p_l138_ca7e7b6362_399
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell("number")
                        _stmt_stack[-1].append(value_417)
                        value_418 = "ژمارە"
                        value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_418,))
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_416, value_417, value_420)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_422 = local_t2p_l138_ca7e7b6362_399
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell("boolean")
                        _stmt_stack[-1].append(value_424)
                        value_425 = "boolean"
                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_425,))
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_423, value_424, value_427)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_429 = local_t2p_l138_ca7e7b6362_399
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = _Cell("array")
                        _stmt_stack[-1].append(value_431)
                        value_432 = "array"
                        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell(value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_430, value_431, value_434)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_436 = local_t2p_l138_ca7e7b6362_399
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell("object")
                        _stmt_stack[-1].append(value_438)
                        value_439 = "object"
                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                        _stmt_stack[-1].append(value_440)
                        value_441 = _Cell(value_440)
                        _stmt_stack[-1].append(value_441)
                        value_442 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_437, value_438, value_441)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_443 = local_t2p_l138_ca7e7b6362_399
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = _Cell("date")
                        _stmt_stack[-1].append(value_445)
                        value_446 = "ڕێکەوت"
                        value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_446,))
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_444, value_445, value_448)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_450 = local_t2p_l138_ca7e7b6362_399
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell("integer")
                        _stmt_stack[-1].append(value_452)
                        value_453 = "ژمارە"
                        value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_453,))
                        _stmt_stack[-1].append(value_454)
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_451, value_452, value_455)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_457 = local_t2p_l138_ca7e7b6362_399
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell("float")
                        _stmt_stack[-1].append(value_459)
                        value_460 = "ژمارە"
                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_458, value_459, value_462)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_464 = local_t2p_l138_ca7e7b6362_399
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = _Cell("null")
                        _stmt_stack[-1].append(value_466)
                        value_467 = "null"
                        value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_467,))
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_465, value_466, value_469)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_471 = local_t2p_l138_ca7e7b6362_399
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell("undefined")
                        _stmt_stack[-1].append(value_473)
                        value_474 = "undefined"
                        value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
                        _stmt_stack[-1].append(value_475)
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_472, value_473, value_476)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_478 = local_t2p_l138_ca7e7b6362_399
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = _Cell("function")
                        _stmt_stack[-1].append(value_480)
                        value_481 = "function"
                        value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_479, value_480, value_483)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_485 = local_t2p_l138_ca7e7b6362_399
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = _Cell("symbol")
                        _stmt_stack[-1].append(value_487)
                        value_488 = "symbol"
                        value_489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_488,))
                        _stmt_stack[-1].append(value_489)
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        value_491 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_486, value_487, value_490)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_492 = local_t2p_l138_ca7e7b6362_399
                        value_493 = _Cell(value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = _Cell("unknown")
                        _stmt_stack[-1].append(value_494)
                        value_495 = "unknown"
                        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_495,))
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell(value_496)
                        _stmt_stack[-1].append(value_497)
                        value_498 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_493, value_494, value_497)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_499 = local_t2p_l138_ca7e7b6362_399
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        value_501 = _Cell("promise")
                        _stmt_stack[-1].append(value_501)
                        value_502 = "promise"
                        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_502,))
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        value_505 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_500, value_501, value_504)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_506 = local_t2p_l138_ca7e7b6362_399
                        value_507 = _Cell(value_506)
                        _stmt_stack[-1].append(value_507)
                        value_508 = _Cell("void")
                        _stmt_stack[-1].append(value_508)
                        value_509 = "void"
                        value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_509,))
                        _stmt_stack[-1].append(value_510)
                        value_511 = _Cell(value_510)
                        _stmt_stack[-1].append(value_511)
                        value_512 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_507, value_508, value_511)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_513 = local_t2p_l138_ca7e7b6362_399
                        value_514 = _Cell(value_513)
                        _stmt_stack[-1].append(value_514)
                        value_515 = _Cell("never")
                        _stmt_stack[-1].append(value_515)
                        value_516 = "never"
                        value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_516,))
                        _stmt_stack[-1].append(value_517)
                        value_518 = _Cell(value_517)
                        _stmt_stack[-1].append(value_518)
                        value_519 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_514, value_515, value_518)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_520 = local_t2p_l138_ca7e7b6362_399
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = _Cell("map")
                        _stmt_stack[-1].append(value_522)
                        value_523 = "map"
                        value_524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_523,))
                        _stmt_stack[-1].append(value_524)
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_521, value_522, value_525)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_527 = local_t2p_l138_ca7e7b6362_399
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = _Cell("set")
                        _stmt_stack[-1].append(value_529)
                        value_530 = "set"
                        value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_530,))
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell(value_531)
                        _stmt_stack[-1].append(value_532)
                        value_533 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_528, value_529, value_532)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_534 = local_t2p_l138_ca7e7b6362_399
                    value_535 = value_534
                value_536 = _Cell(value_535)
                _stmt_stack[-1].append(value_536)
                value_537 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_398, value_536)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_538 = _Cell("")
                _stmt_stack[-1].append(value_538)
                value_539 = _Cell(1.0)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                const postfix = [\"ا\", \"و\", \"ۆ\", \"وو\", \"ە\", \"ی\", \"ێ\"].some((p) => received.endsWith(p)) ? \"یە\" : \"ە\";\n                const isEnglish = /^[a-zA-Z]+$/.test(received);\n                if (receivedType === \"null\" || receivedType === \"undefined\")\n                    return `داواکراوە`;\n                return `چاوەڕوانکراوە ${expected} بێت، بەڵام ${received}${isEnglish ? \"\" : postfix}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `بەهاکە نادرووستە: چاوەڕوانکراوە ${util.stringifyPrimitive(issue.values[0])} بێت`;\n                return `هەڵبژاردەی نادروست: چاوەڕوانکراوە یەکێک بێت لە ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `پێویستە بە لایەنی زۆرەوە ${issue.maximum.toString()} ${sizing.unit} ${sizing.verb}`;\n                return `پێویستە بە لایەنی زۆرەوە ${issue.maximum.toString()} بێت`;\n            }\n            case \"too_small\": {\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `پێویستە بە لایەنی کەمەوە ${issue.minimum.toString()} ${sizing.unit} ${sizing.verb}`;\n                return `پێویستە بە لایەنی کەمەوە ${issue.minimum.toString()} بێت`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `دەقی نادروست: پێویستە دەستپێبکات بە \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `دەقی نادروست: پێویستە کۆتاییبێت بە \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `دەقی نادروست: پێویستە \"${_issue.includes}\" لەخۆبگرێت`;\n                if (_issue.format === \"regex\")\n                    return `دەقی نادروست: پێویستە لەگەڵ پاتێرنی ${_issue.pattern} بگونجێت`;\n                return `بەهای ${FormatDictionary[_issue.format] ?? issue.format} نادروستە`;\n            }\n            case \"not_multiple_of\":\n                return `ژمارەی نادروست: دەبێت چەند هێندە بێت بۆ ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `کلیلی نەناسراو: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `کلیلی نادروست لە ${issue.origin}`;\n            case \"invalid_union\":\n                if (issue.options && Array.isArray(issue.options) && issue.options.length > 0) {\n                    const opts = issue.options.map((o) => `'${o}'`).join(\" | \");\n                    return `بەهای نەناسراو هەیە. بەهای چاوەڕوانکراو: ${opts}`;\n                }\n                return \"یەکگرتنی نادروست\";\n            case \"invalid_element\":\n                return `${issue.origin} بەهاکە نادروستە`;\n            default:\n                return `تێکردەی نادروست`;\n        }\n    }")
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell(False)
                _stmt_stack[-1].append(value_541)
                value_542 = _Cell(True)
                _stmt_stack[-1].append(value_542)
                value_543 = local_t2p_l127_ca7e0756c7_6
                value_544 = _Cell(value_543)
                _stmt_stack[-1].append(value_544)
                value_545 = local_t2p_l129_56603719a4_19
                value_546 = _Cell(value_545)
                _stmt_stack[-1].append(value_546)
                value_547 = local_t2p_l130_57da4bd172_23
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                def value_549(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_550 = capture0.get()
                        value_551 = _Cell(value_550)
                        value_552 = capture1.get()
                        value_553 = _Cell(value_552)
                        value_554 = capture2.get()
                        value_555 = _Cell(value_554)
                        return value_549(value_551, value_553, value_555)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6bfb0998d6), (state, capture0, capture1, capture2,))
                value_556 = _roots.keep(value_549(value_544, value_546, value_548))
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_538, value_539, value_540, value_541, value_542, value_557)
                _stmt_stack[-1].append(value_558)
                _roots.operands[0].append(value_558)
                return value_558
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_559)
                return value_559
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_5e38e7fd1f(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5e38e7fd1f"
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l142_7614050236_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l140_e536a2cffc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_ae5125d114(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4aaddc2132 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4aaddc2132(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4aaddc2132"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4aaddc2132, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4aaddc2132:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4aaddc2132 = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l147_f90dc91665_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l147_f90dc91665_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l147_f90dc91665_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_1d4b2db725.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("error")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l148_6d4368a803_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l148_6d4368a803_17)
                            value_20 = value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("error")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_21, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_8, value_9, value_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l147_f90dc91665_5
                    value_28 = value_27
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_abe152bed3(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_abe152bed3"
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l152_3241db987f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l149_a3697c3e83_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l150_e87f8ce08f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l151_9fc4f6207a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_4aaddc2132(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_5921deb296(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5921deb296"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_1c60c90db2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c60c90db2"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5eb77ad576.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c688ee230 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c688ee230(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c688ee230"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c688ee230, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c688ee230:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c688ee230 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_dccd7fe976), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1d5e611f37), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bcdef64ca4), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_348694220e(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_348694220e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_348694220e), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7edc94538 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7edc94538(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7edc94538"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7edc94538, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7edc94538:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7edc94538 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("error")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26142dcd56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_26142dcd56(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26142dcd56"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26142dcd56, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26142dcd56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26142dcd56 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("default")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function () {\n    return {\n        localeError: error(),\n    };\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_abe152bed3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_abe152bed3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_abe152bed3), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, value_1, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_894eb8e993 = False
def fn____npm_cache_packages_e149b34141797f1bdf_894eb8e993(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_894eb8e993"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_894eb8e993, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_894eb8e993:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_894eb8e993 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1f242581f4(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f242581f4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_0c688ee230(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
