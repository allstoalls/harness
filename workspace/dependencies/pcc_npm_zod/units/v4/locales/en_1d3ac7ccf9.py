# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_ca49f00bbf(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f656e5f6a73_s7432705f7377697463685f627265616b5f31393138"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_ca49f00bbf._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_ca49f00bbf(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f3daf6effa.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: { unit: \"characters\", verb: \"to have\" },\n        file: { unit: \"bytes\", verb: \"to have\" },\n        array: { unit: \"items\", verb: \"to have\" },\n        set: { unit: \"items\", verb: \"to have\" },\n        map: { unit: \"entries\", verb: \"to have\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"input\",\n        email: \"email address\",\n        url: \"URL\",\n        emoji: \"emoji\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO datetime\",\n        date: \"ISO date\",\n        time: \"ISO time\",\n        duration: \"ISO duration\",\n        ipv4: \"IPv4 address\",\n        ipv6: \"IPv6 address\",\n        mac: \"MAC address\",\n        cidrv4: \"IPv4 range\",\n        cidrv6: \"IPv6 range\",\n        base64: \"base64-encoded string\",\n        base64url: \"base64url-encoded string\",\n        json_string: \"JSON string\",\n        e164: \"E.164 number\",\n        currency_code: \"currency code\",\n        credit_card: \"credit card number\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"input\",\n    };\n    // type names: missing keys = do not translate (use raw value via ?? fallback)\n    const TypeDictionary = {\n        // Compatibility: \"nan\" -> \"NaN\" for display\n        nan: \"NaN\",\n        // All other type names omitted - they fall back to raw values via ?? operator\n    };\n    function getTypeName(type, input) {\n        if (type === \"number\" && typeof input === \"number\" && !Number.isFinite(input)) {\n            return String(input);\n        }\n        return TypeDictionary[type] ?? type;\n    }\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = getTypeName(issue.expected);\n                const receivedType = util.parsedType(issue.input);\n                const received = getTypeName(receivedType, issue.input);\n                return `Invalid input: expected ${expected}, received ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Invalid input: expected ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Invalid option: expected one of ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.exact ? \"exactly \" : issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Too big: expected ${issue.origin ?? \"value\"} to have ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"elements\"}`;\n                return `Too big: expected ${issue.origin ?? \"value\"} to be ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.exact ? \"exactly \" : issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Too small: expected ${issue.origin} to have ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Too small: expected ${issue.origin} to be ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Invalid string: must start with \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Invalid string: must end with \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Invalid string: must include \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Invalid string: must match pattern ${_issue.pattern}`;\n                return `Invalid ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Invalid number: must be a multiple of ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Unrecognized key${issue.keys.length > 1 ? \"s\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Invalid key in ${issue.origin}`;\n            case \"invalid_union\":\n                if (issue.options && Array.isArray(issue.options) && issue.options.length > 0) {\n                    const opts = issue.options.map((o) => `'${o}'`).join(\" | \");\n                    return `Invalid discriminator value. Expected ${opts}`;\n                }\n                if (issue.inclusive === false) {\n                    return \"Invalid input: more than one option matched\";\n                }\n                return \"Invalid input\";\n            case \"invalid_element\":\n                return `Invalid value in ${issue.origin}`;\n            default:\n                return `Invalid input`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_c481874169(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c481874169, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c481874169), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e = False
def fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_837b8960d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_837b8960d1(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_837b8960d1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_837b8960d1, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_837b8960d1:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_837b8960d1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_97b3ea9c5a(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_97b3ea9c5a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_97b3ea9c5a), (state, ))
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

def fn____npm_cache_packages_e149b34141797f1bdf_25bbbd2634(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25bbbd2634"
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_873833500a = False
def fn____npm_cache_packages_e149b34141797f1bdf_873833500a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_873833500a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_873833500a, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_873833500a:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_873833500a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1023d78c27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1023d78c27(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1023d78c27"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1023d78c27, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1023d78c27:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1023d78c27 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc = False
def fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc = True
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
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_1023d78c27(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_acf2489167 = False
def fn____npm_cache_packages_e149b34141797f1bdf_acf2489167(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_acf2489167"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_acf2489167, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_acf2489167:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_acf2489167 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l21_5df930dc86_5.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "number"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_9, value_12)
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l23_70c7383ef8_15 = _roots.bind(_Cell(value_15))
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
                        while True:
                            try:
                                value_17 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_17:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l23_70c7383ef8_15.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                                    if value_20:
                                        def value_21():
                                            _stmt_stack.append([])
                                            try:
                                                value_22 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_22)
                                                value_23 = _Cell(value_22)
                                                _stmt_stack[-1].append(value_23)
                                                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_23)
                                                value_25 = value_24
                                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell(value_26)
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = "number"
                                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_27, value_30)
                                                value_32 = value_31
                                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                                                _stmt_stack[-1].append(value_33)
                                                local_t2p_l23_70c7383ef8_15.value = value_33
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
                                        value_21()
                                    else:
                                        def value_34():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_34()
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
                                    value_35 = local_t2p_l23_70c7383ef8_15.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                                    if value_37:
                                        def value_38():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_39 = _Cell("Number")
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = _Cell(True)
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        local_t2p_l24_80c640f929_41 = value_41
                                                        _roots.scopes[-1].append(local_t2p_l24_80c640f929_41)
                                                    with _roots.heap.statement_context:
                                                        value_43 = local_t2p_l24_80c640f929_41
                                                        value_44 = _Cell(value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = "isFinite"
                                                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        local_t2p_l25_e68f9c066f_48 = value_48
                                                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_48)
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l24_80c640f929_41
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = local_t2p_l25_e68f9c066f_48
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        local_t2p_l26_3953cfda15_54 = value_54
                                                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_54)
                                                    value_56 = local_t2p_l26_3953cfda15_54
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l24_80c640f929_41
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = local_t2p_l25_e68f9c066f_48
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_62 = local_t2p_l22_ac72df1520_6.get()
                                                            value_63 = _Cell(value_62)
                                                            value_64 = _Vector([value_63], 1)
                                                            local_t2p_l27_bbe1d21ecf_64 = _roots.bind(_Cell(value_64))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_66 = _roots.keep(local_t2p_l27_bbe1d21ecf_64)
                                                        value_67 = value_66
                                                    value_68 = _Cell(value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = value_69
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                                                value_73 = not (value_72)
                                                value_74 = value_73
                                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                                                _stmt_stack[-1].append(value_75)
                                                local_t2p_l23_70c7383ef8_15.value = value_75
                                        value_38()
                                    else:
                                        def value_76():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_76()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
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
                    value_77 = local_t2p_l23_70c7383ef8_15.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = _Cell("String")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(True)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        with _roots.heap.scope_context:
                            try:
                                value_87 = local_t2p_l22_ac72df1520_6.get()
                                value_88 = _Cell(value_87)
                                value_89 = _Vector([value_88], 1)
                                local_t2p_l28_fa5f01525c_89 = _roots.bind(_Cell(value_89))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_91 = _roots.keep(local_t2p_l28_fa5f01525c_89)
                            value_92 = value_91
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("String")
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(True)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_84, value_86, value_93, value_94, value_95)
                        _stmt_stack[-1].append(value_96)
                        _roots.operands[0].append(value_96)
                        return value_96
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l16_0ee134e0ea_0.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l21_5df930dc86_5.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_100, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l29_4c5d1997b2_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_103)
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
                    value_105 = local_t2p_l29_4c5d1997b2_103
                    value_106 = value_105.tag
                    value_107 = value_106 == 0
                    value_108 = value_107
                    if not value_107:
                        value_109 = local_t2p_l29_4c5d1997b2_103
                        value_110 = value_109.tag
                        value_111 = value_110 == 1
                        value_108 = value_111
                    if value_108:
                        value_113 = local_t2p_l21_5df930dc86_5.get()
                        _stmt_stack[-1].append(value_113)
                        value_112 = value_113
                    else:
                        value_114 = local_t2p_l29_4c5d1997b2_103
                        value_112 = value_114
                    value_115 = _roots.keep(value_112)
                _roots.operands[0].append(value_115)
                return value_115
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
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_069ade0802 = False
def fn____npm_cache_packages_e149b34141797f1bdf_069ade0802(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3, local_t2p_l34_ff37ecc8ca_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_069ade0802"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_069ade0802, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_069ade0802:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_069ade0802 = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3, local_t2p_l34_ff37ecc8ca_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l34_ff37ecc8ca_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31_c45a39a612_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l32_adacdc6612_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l33_2273933e52_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34_ff37ecc8ca_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34_ff37ecc8ca_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn____npm_cache_packages_e149b34141797f1bdf_acf2489167(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e3352f0be = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e3352f0be(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e3352f0be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e3352f0be, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e3352f0be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e3352f0be = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3,)) as _roots:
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
                value_8 = local_t2p_l38_1ba6fabe56_3.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a = False
def fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l42_cf6373f4d7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l42_cf6373f4d7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_4e3352f0be(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7463b4d1bc = False
def fn____npm_cache_packages_e149b34141797f1bdf_7463b4d1bc(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3, local_t2p_l47_e24738c294_4, local_t2p_l48_6e13c3f6c3_5, local_t2p_l49_dfa465f779_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7463b4d1bc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463b4d1bc, unit_232313f05355, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463b4d1bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463b4d1bc = True
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3, local_t2p_l47_e24738c294_4, local_t2p_l48_6e13c3f6c3_5, local_t2p_l49_dfa465f779_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l49_dfa465f779_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l50_a93244f920_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_11)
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
                        local_t2p_l51_495981ac44_12 = 11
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
                                    value_16 = local_t2p_l51_495981ac44_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l50_a93244f920_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 0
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
                                    value_24 = local_t2p_l51_495981ac44_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l50_a93244f920_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 1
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
                                    value_32 = local_t2p_l51_495981ac44_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l50_a93244f920_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 2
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
                                    value_40 = local_t2p_l51_495981ac44_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l50_a93244f920_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 3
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
                                    value_48 = local_t2p_l51_495981ac44_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l50_a93244f920_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 4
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
                                    value_56 = local_t2p_l51_495981ac44_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l50_a93244f920_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 5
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
                                    value_64 = local_t2p_l51_495981ac44_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l50_a93244f920_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 6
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
                                    value_72 = local_t2p_l51_495981ac44_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l50_a93244f920_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 7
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
                                    value_80 = local_t2p_l51_495981ac44_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l50_a93244f920_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 8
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
                                    value_88 = local_t2p_l51_495981ac44_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l50_a93244f920_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 9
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
                                    value_96 = local_t2p_l51_495981ac44_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            try:
                                                local_t2p_l51_495981ac44_12 = 10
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
                                    value_99 = local_t2p_l51_495981ac44_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l52_4223434bf1_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l53_5fc9cb59f5_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l54_0591951947_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l54_0591951947_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l52_4223434bf1_104
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = local_t2p_l45_43479e4ff3_2.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_122 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = _Cell(value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_123, value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = _roots.keep(_Vector([value_126], 1))
                                                                local_t2p_l55_88de113ff7_127 = _roots.bind(_Cell(value_127))
                                                            value_129 = _roots.keep(local_t2p_l55_88de113ff7_127)
                                                            value_130 = value_129
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = _Cell("getTypeName")
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell(True)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_119, value_121, value_131, value_132, value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_135)
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l53_5fc9cb59f5_108
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_139 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = _Cell(value_139)
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_140)
                                                                _stmt_stack[-1].append(value_141)
                                                                local_t2p_l56_3eec12e389_141 = value_141
                                                                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_141)
                                                            with _roots.heap.statement_context:
                                                                value_143 = local_t2p_l56_3eec12e389_141
                                                                value_144 = _Cell(value_143)
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = "parsedType"
                                                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = _Cell(value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_144, value_147)
                                                                _stmt_stack[-1].append(value_148)
                                                                local_t2p_l57_b6d032597d_148 = value_148
                                                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_148)
                                                            with _roots.heap.statement_context:
                                                                value_150 = local_t2p_l56_3eec12e389_141
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = local_t2p_l57_b6d032597d_148
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_151, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                local_t2p_l58_6c79e4146d_154 = value_154
                                                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_154)
                                                            value_156 = local_t2p_l58_6c79e4146d_154
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = local_t2p_l56_3eec12e389_141
                                                            value_159 = _Cell(value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = local_t2p_l57_b6d032597d_148
                                                            value_161 = _Cell(value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_162 = local_t2p_l49_dfa465f779_6.get()
                                                                    _stmt_stack[-1].append(value_162)
                                                                    value_163 = _Cell(value_162)
                                                                    _stmt_stack[-1].append(value_163)
                                                                    value_164 = _Cell("input")
                                                                    _stmt_stack[-1].append(value_164)
                                                                    value_165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_163, value_164)
                                                                    _stmt_stack[-1].append(value_165)
                                                                    value_166 = _Cell(value_165)
                                                                    _stmt_stack[-1].append(value_166)
                                                                    value_167 = _roots.keep(_Vector([value_166], 1))
                                                                    local_t2p_l59_1390630493_167 = _roots.bind(_Cell(value_167))
                                                                value_169 = _roots.keep(local_t2p_l59_1390630493_167)
                                                                value_170 = value_169
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_157, value_159, value_161, value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = value_172
                                                        value_174 = _Cell(value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_138, value_174)
                                                    with _roots.heap.statement_context:
                                                        value_176 = local_t2p_l54_0591951947_112
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = local_t2p_l45_43479e4ff3_2.get()
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l53_5fc9cb59f5_108
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = _Cell("input")
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_189, value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = _Cell(value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = _roots.keep(_Vector([value_187, value_192], 2))
                                                                local_t2p_l60_9f8a8b22eb_193 = _roots.bind(_Cell(value_193))
                                                            value_195 = _roots.keep(local_t2p_l60_9f8a8b22eb_193)
                                                            value_196 = value_195
                                                        value_197 = _Cell(value_196)
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = _Cell("getTypeName")
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = _Cell(True)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_181, value_183, value_197, value_198, value_199)
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = _Cell(value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_177, value_201)
                                                    with _roots.heap.statement_context:
                                                        value_203 = "Invalid input: expected "
                                                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = local_t2p_l52_4223434bf1_104
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = _Cell(value_208)
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_205, value_211)
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = ", received "
                                                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = _Cell(value_215)
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = local_t2p_l54_0591951947_112
                                                        value_218 = _Cell(value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = _Cell(value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = ""
                                                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = _Cell(value_224)
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_222, value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_216, value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = _Cell(value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_213, value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        raise _Return(value_230)
                                        value_101()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_231 = local_t2p_l51_495981ac44_12
                                    value_232 = value_231 <= 1
                                    if value_232:
                                        def value_233():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            with _roots.heap.statement_context:
                                                value_234 = local_t2p_l49_dfa465f779_6.get()
                                                _stmt_stack[-1].append(value_234)
                                                value_235 = _Cell(value_234)
                                                _stmt_stack[-1].append(value_235)
                                                value_236 = _Cell("values")
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_235, value_236)
                                                _stmt_stack[-1].append(value_237)
                                                value_238 = _Cell(value_237)
                                                _stmt_stack[-1].append(value_238)
                                                value_239 = _Cell("length")
                                                _stmt_stack[-1].append(value_239)
                                                value_240 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_238, value_239)
                                                _stmt_stack[-1].append(value_240)
                                                value_241 = _Cell(value_240)
                                                _stmt_stack[-1].append(value_241)
                                                value_242 = 1.0
                                                value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_242,))
                                                _stmt_stack[-1].append(value_243)
                                                value_244 = _Cell(value_243)
                                                _stmt_stack[-1].append(value_244)
                                                value_245 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_241, value_244)
                                                value_246 = value_245
                                                value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_246,))
                                                _stmt_stack[-1].append(value_247)
                                                value_248 = _Cell(value_247)
                                                _stmt_stack[-1].append(value_248)
                                                value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_248)
                                                if value_249:
                                                    with _roots.heap.statement_context:
                                                        value_250 = "Invalid input: expected "
                                                        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = _Cell(value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_253 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                local_t2p_l61_2f58a2b6a6_255 = value_255
                                                                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_255)
                                                            with _roots.heap.statement_context:
                                                                value_257 = local_t2p_l61_2f58a2b6a6_255
                                                                value_258 = _Cell(value_257)
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = "stringifyPrimitive"
                                                                value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                                                _stmt_stack[-1].append(value_260)
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_258, value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                local_t2p_l62_b3013a9588_262 = value_262
                                                                _roots.scopes[-1].append(local_t2p_l62_b3013a9588_262)
                                                            with _roots.heap.statement_context:
                                                                value_264 = local_t2p_l61_2f58a2b6a6_255
                                                                value_265 = _Cell(value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = local_t2p_l62_b3013a9588_262
                                                                value_267 = _Cell(value_266)
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_265, value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                local_t2p_l63_db453540ac_268 = value_268
                                                                _roots.scopes[-1].append(local_t2p_l63_db453540ac_268)
                                                            value_270 = local_t2p_l63_db453540ac_268
                                                            value_271 = _Cell(value_270)
                                                            _stmt_stack[-1].append(value_271)
                                                            value_272 = local_t2p_l61_2f58a2b6a6_255
                                                            value_273 = _Cell(value_272)
                                                            _stmt_stack[-1].append(value_273)
                                                            value_274 = local_t2p_l62_b3013a9588_262
                                                            value_275 = _Cell(value_274)
                                                            _stmt_stack[-1].append(value_275)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_276 = local_t2p_l49_dfa465f779_6.get()
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = _Cell(value_276)
                                                                    _stmt_stack[-1].append(value_277)
                                                                    value_278 = _Cell("values")
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_277, value_278)
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = _Cell(value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = 0.0
                                                                    value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_281,))
                                                                    _stmt_stack[-1].append(value_282)
                                                                    value_283 = _Cell(value_282)
                                                                    _stmt_stack[-1].append(value_283)
                                                                    value_284 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_280, value_283)
                                                                    _stmt_stack[-1].append(value_284)
                                                                    value_285 = _Cell(value_284)
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = _roots.keep(_Vector([value_285], 1))
                                                                    local_t2p_l64_adcd6ff785_286 = _roots.bind(_Cell(value_286))
                                                                value_288 = _roots.keep(local_t2p_l64_adcd6ff785_286)
                                                                value_289 = value_288
                                                            value_290 = _Cell(value_289)
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_271, value_273, value_275, value_290)
                                                            _stmt_stack[-1].append(value_291)
                                                            value_292 = value_291
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = _Cell(value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = ""
                                                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_295, value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_252, value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        raise _Return(value_301)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_302 = "Invalid option: expected one of "
                                                value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_302,))
                                                _stmt_stack[-1].append(value_303)
                                                value_304 = _Cell(value_303)
                                                _stmt_stack[-1].append(value_304)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_305 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_305)
                                                        value_306 = _Cell(value_305)
                                                        _stmt_stack[-1].append(value_306)
                                                        value_307 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        local_t2p_l65_f9c133897b_307 = value_307
                                                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_307)
                                                    with _roots.heap.statement_context:
                                                        value_309 = local_t2p_l65_f9c133897b_307
                                                        value_310 = _Cell(value_309)
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = "joinValues"
                                                        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                                        _stmt_stack[-1].append(value_312)
                                                        value_313 = _Cell(value_312)
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_310, value_313)
                                                        _stmt_stack[-1].append(value_314)
                                                        local_t2p_l66_5e235f308e_314 = value_314
                                                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_314)
                                                    with _roots.heap.statement_context:
                                                        value_316 = local_t2p_l65_f9c133897b_307
                                                        value_317 = _Cell(value_316)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = local_t2p_l66_5e235f308e_314
                                                        value_319 = _Cell(value_318)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_317, value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        local_t2p_l67_c324e1f797_320 = value_320
                                                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_320)
                                                    value_322 = local_t2p_l67_c324e1f797_320
                                                    value_323 = _Cell(value_322)
                                                    _stmt_stack[-1].append(value_323)
                                                    value_324 = local_t2p_l65_f9c133897b_307
                                                    value_325 = _Cell(value_324)
                                                    _stmt_stack[-1].append(value_325)
                                                    value_326 = local_t2p_l66_5e235f308e_314
                                                    value_327 = _Cell(value_326)
                                                    _stmt_stack[-1].append(value_327)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_328 = local_t2p_l49_dfa465f779_6.get()
                                                            _stmt_stack[-1].append(value_328)
                                                            value_329 = _Cell(value_328)
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = _Cell("values")
                                                            _stmt_stack[-1].append(value_330)
                                                            value_331 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_329, value_330)
                                                            _stmt_stack[-1].append(value_331)
                                                            value_332 = _Cell(value_331)
                                                            _stmt_stack[-1].append(value_332)
                                                            value_333 = "|"
                                                            value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                                                            _stmt_stack[-1].append(value_334)
                                                            value_335 = _Cell(value_334)
                                                            _stmt_stack[-1].append(value_335)
                                                            value_336 = _roots.keep(_Vector([value_332, value_335], 2))
                                                            local_t2p_l68_7c1e8a52bd_336 = _roots.bind(_Cell(value_336))
                                                        value_338 = _roots.keep(local_t2p_l68_7c1e8a52bd_336)
                                                        value_339 = value_338
                                                    value_340 = _Cell(value_339)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_323, value_325, value_327, value_340)
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = value_341
                                                value_343 = _Cell(value_342)
                                                _stmt_stack[-1].append(value_343)
                                                value_344 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_343)
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = _Cell(value_344)
                                                _stmt_stack[-1].append(value_345)
                                                value_346 = ""
                                                value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                                                _stmt_stack[-1].append(value_347)
                                                value_348 = _Cell(value_347)
                                                _stmt_stack[-1].append(value_348)
                                                value_349 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_345, value_348)
                                                _stmt_stack[-1].append(value_349)
                                                value_350 = _Cell(value_349)
                                                _stmt_stack[-1].append(value_350)
                                                value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_304, value_350)
                                                _stmt_stack[-1].append(value_351)
                                                raise _Return(value_351)
                                        value_233()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_352 = local_t2p_l51_495981ac44_12
                                    value_353 = value_352 <= 2
                                    if value_353:
                                        def value_354():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_355 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = _Cell(False)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_355, value_356)
                                                        _stmt_stack[-1].append(value_357)
                                                        local_t2p_l69_b7c6e616fa_357 = value_357
                                                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_357)
                                                    with _roots.heap.statement_context:
                                                        value_359 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = _Cell(False)
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_359, value_360)
                                                        _stmt_stack[-1].append(value_361)
                                                        local_t2p_l70_df915044d4_361 = value_361
                                                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_361)
                                                    with _roots.heap.statement_context:
                                                        value_363 = local_t2p_l69_b7c6e616fa_357
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = local_t2p_l49_dfa465f779_6.get()
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = _Cell("exact")
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_366, value_367)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_369)
                                                        if value_370:
                                                            value_372 = "exactly "
                                                            value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_372,))
                                                            _stmt_stack[-1].append(value_373)
                                                            value_371 = value_373
                                                        else:
                                                            value_374 = local_t2p_l49_dfa465f779_6.get()
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = _Cell(value_374)
                                                            _stmt_stack[-1].append(value_375)
                                                            value_376 = _Cell("inclusive")
                                                            _stmt_stack[-1].append(value_376)
                                                            value_377 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_375, value_376)
                                                            _stmt_stack[-1].append(value_377)
                                                            value_378 = _Cell(value_377)
                                                            _stmt_stack[-1].append(value_378)
                                                            value_379 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_378)
                                                            if value_379:
                                                                value_381 = "<="
                                                                value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                                                _stmt_stack[-1].append(value_382)
                                                                value_380 = value_382
                                                            else:
                                                                value_383 = "<"
                                                                value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
                                                                _stmt_stack[-1].append(value_384)
                                                                value_380 = value_384
                                                            value_371 = value_380
                                                        value_385 = _Cell(value_371)
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_364, value_385)
                                                    with _roots.heap.statement_context:
                                                        value_387 = local_t2p_l70_df915044d4_361
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = local_t2p_l43_afdf41e8b9_0.get()
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        value_392 = _Cell(value_391)
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = _Cell(value_393)
                                                        _stmt_stack[-1].append(value_394)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_395 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = _Cell(value_395)
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_397)
                                                                value_398 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_396, value_397)
                                                                _stmt_stack[-1].append(value_398)
                                                                value_399 = _Cell(value_398)
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = _roots.keep(_Vector([value_399], 1))
                                                                local_t2p_l71_410ee583b3_400 = _roots.bind(_Cell(value_400))
                                                            value_402 = _roots.keep(local_t2p_l71_410ee583b3_400)
                                                            value_403 = value_402
                                                        value_404 = _Cell(value_403)
                                                        _stmt_stack[-1].append(value_404)
                                                        value_405 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_405)
                                                        value_406 = _Cell(True)
                                                        _stmt_stack[-1].append(value_406)
                                                        value_407 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_392, value_394, value_404, value_405, value_406)
                                                        _stmt_stack[-1].append(value_407)
                                                        value_408 = _Cell(value_407)
                                                        _stmt_stack[-1].append(value_408)
                                                        value_409 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_388, value_408)
                                                    with _roots.heap.statement_context:
                                                        value_410 = local_t2p_l70_df915044d4_361
                                                        value_411 = _Cell(value_410)
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                                                        _stmt_stack[-1].append(value_412)
                                                        value_413 = _Cell(value_412)
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_413)
                                                        if value_414:
                                                            with _roots.heap.statement_context:
                                                                value_415 = "Too big: expected "
                                                                value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_415,))
                                                                _stmt_stack[-1].append(value_416)
                                                                value_417 = _Cell(value_416)
                                                                _stmt_stack[-1].append(value_417)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_418 = local_t2p_l49_dfa465f779_6.get()
                                                                        _stmt_stack[-1].append(value_418)
                                                                        value_419 = _Cell(value_418)
                                                                        _stmt_stack[-1].append(value_419)
                                                                        value_420 = _Cell("origin")
                                                                        _stmt_stack[-1].append(value_420)
                                                                        value_421 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_419, value_420)
                                                                        _stmt_stack[-1].append(value_421)
                                                                        local_t2p_l72_8a8b358134_421 = value_421
                                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_421)
                                                                    value_423 = local_t2p_l72_8a8b358134_421
                                                                    value_424 = value_423.tag
                                                                    value_425 = value_424 == 0
                                                                    value_426 = value_425
                                                                    if not value_425:
                                                                        value_427 = local_t2p_l72_8a8b358134_421
                                                                        value_428 = value_427.tag
                                                                        value_429 = value_428 == 1
                                                                        value_426 = value_429
                                                                    if value_426:
                                                                        value_431 = "value"
                                                                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                                                        _stmt_stack[-1].append(value_432)
                                                                        value_430 = value_432
                                                                    else:
                                                                        value_433 = local_t2p_l72_8a8b358134_421
                                                                        value_430 = value_433
                                                                    value_434 = _roots.keep(value_430)
                                                                value_435 = _Cell(value_434)
                                                                _stmt_stack[-1].append(value_435)
                                                                value_436 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_435)
                                                                _stmt_stack[-1].append(value_436)
                                                                value_437 = _Cell(value_436)
                                                                _stmt_stack[-1].append(value_437)
                                                                value_438 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_417, value_437)
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = _Cell(value_438)
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = " to have "
                                                                value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_440,))
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = _Cell(value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = local_t2p_l69_b7c6e616fa_357
                                                                value_444 = _Cell(value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_444)
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = _Cell(value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                value_447 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_446)
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = _Cell(value_447)
                                                                _stmt_stack[-1].append(value_448)
                                                                value_449 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_442, value_448)
                                                                _stmt_stack[-1].append(value_449)
                                                                value_450 = _Cell(value_449)
                                                                _stmt_stack[-1].append(value_450)
                                                                value_451 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_439, value_450)
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = _Cell(value_451)
                                                                _stmt_stack[-1].append(value_452)
                                                                value_453 = ""
                                                                value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_453,))
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = _Cell(value_454)
                                                                _stmt_stack[-1].append(value_455)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_456 = local_t2p_l49_dfa465f779_6.get()
                                                                        _stmt_stack[-1].append(value_456)
                                                                        value_457 = _Cell(value_456)
                                                                        _stmt_stack[-1].append(value_457)
                                                                        value_458 = _Cell("maximum")
                                                                        _stmt_stack[-1].append(value_458)
                                                                        value_459 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_457, value_458)
                                                                        _stmt_stack[-1].append(value_459)
                                                                        local_t2p_l73_0c46b7f83c_459 = value_459
                                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_459)
                                                                    with _roots.heap.statement_context:
                                                                        value_461 = local_t2p_l73_0c46b7f83c_459
                                                                        value_462 = _Cell(value_461)
                                                                        _stmt_stack[-1].append(value_462)
                                                                        value_463 = "toString"
                                                                        value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
                                                                        _stmt_stack[-1].append(value_464)
                                                                        value_465 = _Cell(value_464)
                                                                        _stmt_stack[-1].append(value_465)
                                                                        value_466 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_462, value_465)
                                                                        _stmt_stack[-1].append(value_466)
                                                                        local_t2p_l74_dfd2936577_466 = value_466
                                                                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_466)
                                                                    with _roots.heap.statement_context:
                                                                        value_468 = local_t2p_l73_0c46b7f83c_459
                                                                        value_469 = _Cell(value_468)
                                                                        _stmt_stack[-1].append(value_469)
                                                                        value_470 = local_t2p_l74_dfd2936577_466
                                                                        value_471 = _Cell(value_470)
                                                                        _stmt_stack[-1].append(value_471)
                                                                        value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_469, value_471)
                                                                        _stmt_stack[-1].append(value_472)
                                                                        local_t2p_l75_8904cfc5f1_472 = value_472
                                                                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_472)
                                                                    value_474 = local_t2p_l75_8904cfc5f1_472
                                                                    value_475 = _Cell(value_474)
                                                                    _stmt_stack[-1].append(value_475)
                                                                    value_476 = local_t2p_l73_0c46b7f83c_459
                                                                    value_477 = _Cell(value_476)
                                                                    _stmt_stack[-1].append(value_477)
                                                                    value_478 = local_t2p_l74_dfd2936577_466
                                                                    value_479 = _Cell(value_478)
                                                                    _stmt_stack[-1].append(value_479)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_480 = _Vector([], 0)
                                                                            local_t2p_l76_7abea40ec6_480 = _roots.bind(_Cell(value_480))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_482 = _roots.keep(local_t2p_l76_7abea40ec6_480)
                                                                        value_483 = value_482
                                                                    value_484 = _Cell(value_483)
                                                                    _stmt_stack[-1].append(value_484)
                                                                    value_485 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_475, value_477, value_479, value_484)
                                                                    _stmt_stack[-1].append(value_485)
                                                                    value_486 = value_485
                                                                value_487 = _Cell(value_486)
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_487)
                                                                _stmt_stack[-1].append(value_488)
                                                                value_489 = _Cell(value_488)
                                                                _stmt_stack[-1].append(value_489)
                                                                value_490 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_455, value_489)
                                                                _stmt_stack[-1].append(value_490)
                                                                value_491 = _Cell(value_490)
                                                                _stmt_stack[-1].append(value_491)
                                                                value_492 = " "
                                                                value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_492,))
                                                                _stmt_stack[-1].append(value_493)
                                                                value_494 = _Cell(value_493)
                                                                _stmt_stack[-1].append(value_494)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_495 = local_t2p_l70_df915044d4_361
                                                                        value_496 = _Cell(value_495)
                                                                        _stmt_stack[-1].append(value_496)
                                                                        value_497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_496)
                                                                        _stmt_stack[-1].append(value_497)
                                                                        value_498 = _Cell(value_497)
                                                                        _stmt_stack[-1].append(value_498)
                                                                        value_499 = _Cell("unit")
                                                                        _stmt_stack[-1].append(value_499)
                                                                        value_500 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_498, value_499)
                                                                        _stmt_stack[-1].append(value_500)
                                                                        local_t2p_l77_93acd82ba8_500 = value_500
                                                                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_500)
                                                                    value_502 = local_t2p_l77_93acd82ba8_500
                                                                    value_503 = value_502.tag
                                                                    value_504 = value_503 == 0
                                                                    value_505 = value_504
                                                                    if not value_504:
                                                                        value_506 = local_t2p_l77_93acd82ba8_500
                                                                        value_507 = value_506.tag
                                                                        value_508 = value_507 == 1
                                                                        value_505 = value_508
                                                                    if value_505:
                                                                        value_510 = "elements"
                                                                        value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
                                                                        _stmt_stack[-1].append(value_511)
                                                                        value_509 = value_511
                                                                    else:
                                                                        value_512 = local_t2p_l77_93acd82ba8_500
                                                                        value_509 = value_512
                                                                    value_513 = _roots.keep(value_509)
                                                                value_514 = _Cell(value_513)
                                                                _stmt_stack[-1].append(value_514)
                                                                value_515 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_514)
                                                                _stmt_stack[-1].append(value_515)
                                                                value_516 = _Cell(value_515)
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = ""
                                                                value_518 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_517,))
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = _Cell(value_518)
                                                                _stmt_stack[-1].append(value_519)
                                                                value_520 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_516, value_519)
                                                                _stmt_stack[-1].append(value_520)
                                                                value_521 = _Cell(value_520)
                                                                _stmt_stack[-1].append(value_521)
                                                                value_522 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_494, value_521)
                                                                _stmt_stack[-1].append(value_522)
                                                                value_523 = _Cell(value_522)
                                                                _stmt_stack[-1].append(value_523)
                                                                value_524 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_491, value_523)
                                                                _stmt_stack[-1].append(value_524)
                                                                value_525 = _Cell(value_524)
                                                                _stmt_stack[-1].append(value_525)
                                                                value_526 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_452, value_525)
                                                                _stmt_stack[-1].append(value_526)
                                                                raise _Return(value_526)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_527 = "Too big: expected "
                                                        value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_527,))
                                                        _stmt_stack[-1].append(value_528)
                                                        value_529 = _Cell(value_528)
                                                        _stmt_stack[-1].append(value_529)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_530 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = _Cell(value_530)
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_532)
                                                                value_533 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_531, value_532)
                                                                _stmt_stack[-1].append(value_533)
                                                                local_t2p_l78_74f2c69a00_533 = value_533
                                                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_533)
                                                            value_535 = local_t2p_l78_74f2c69a00_533
                                                            value_536 = value_535.tag
                                                            value_537 = value_536 == 0
                                                            value_538 = value_537
                                                            if not value_537:
                                                                value_539 = local_t2p_l78_74f2c69a00_533
                                                                value_540 = value_539.tag
                                                                value_541 = value_540 == 1
                                                                value_538 = value_541
                                                            if value_538:
                                                                value_543 = "value"
                                                                value_544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_543,))
                                                                _stmt_stack[-1].append(value_544)
                                                                value_542 = value_544
                                                            else:
                                                                value_545 = local_t2p_l78_74f2c69a00_533
                                                                value_542 = value_545
                                                            value_546 = _roots.keep(value_542)
                                                        value_547 = _Cell(value_546)
                                                        _stmt_stack[-1].append(value_547)
                                                        value_548 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_547)
                                                        _stmt_stack[-1].append(value_548)
                                                        value_549 = _Cell(value_548)
                                                        _stmt_stack[-1].append(value_549)
                                                        value_550 = " to be "
                                                        value_551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_550,))
                                                        _stmt_stack[-1].append(value_551)
                                                        value_552 = _Cell(value_551)
                                                        _stmt_stack[-1].append(value_552)
                                                        value_553 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_549, value_552)
                                                        _stmt_stack[-1].append(value_553)
                                                        value_554 = _Cell(value_553)
                                                        _stmt_stack[-1].append(value_554)
                                                        value_555 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_529, value_554)
                                                        _stmt_stack[-1].append(value_555)
                                                        value_556 = _Cell(value_555)
                                                        _stmt_stack[-1].append(value_556)
                                                        value_557 = local_t2p_l69_b7c6e616fa_357
                                                        value_558 = _Cell(value_557)
                                                        _stmt_stack[-1].append(value_558)
                                                        value_559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_558)
                                                        _stmt_stack[-1].append(value_559)
                                                        value_560 = _Cell(value_559)
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_560)
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = _Cell(value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        value_563 = ""
                                                        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
                                                        _stmt_stack[-1].append(value_564)
                                                        value_565 = _Cell(value_564)
                                                        _stmt_stack[-1].append(value_565)
                                                        value_566 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_562, value_565)
                                                        _stmt_stack[-1].append(value_566)
                                                        value_567 = _Cell(value_566)
                                                        _stmt_stack[-1].append(value_567)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_568 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = _Cell(value_568)
                                                                _stmt_stack[-1].append(value_569)
                                                                value_570 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_569, value_570)
                                                                _stmt_stack[-1].append(value_571)
                                                                local_t2p_l79_e582939d8a_571 = value_571
                                                                _roots.scopes[-1].append(local_t2p_l79_e582939d8a_571)
                                                            with _roots.heap.statement_context:
                                                                value_573 = local_t2p_l79_e582939d8a_571
                                                                value_574 = _Cell(value_573)
                                                                _stmt_stack[-1].append(value_574)
                                                                value_575 = "toString"
                                                                value_576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_575,))
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = _Cell(value_576)
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_574, value_577)
                                                                _stmt_stack[-1].append(value_578)
                                                                local_t2p_l80_57d75c6e32_578 = value_578
                                                                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_578)
                                                            with _roots.heap.statement_context:
                                                                value_580 = local_t2p_l79_e582939d8a_571
                                                                value_581 = _Cell(value_580)
                                                                _stmt_stack[-1].append(value_581)
                                                                value_582 = local_t2p_l80_57d75c6e32_578
                                                                value_583 = _Cell(value_582)
                                                                _stmt_stack[-1].append(value_583)
                                                                value_584 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_581, value_583)
                                                                _stmt_stack[-1].append(value_584)
                                                                local_t2p_l81_ac80d6242e_584 = value_584
                                                                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_584)
                                                            value_586 = local_t2p_l81_ac80d6242e_584
                                                            value_587 = _Cell(value_586)
                                                            _stmt_stack[-1].append(value_587)
                                                            value_588 = local_t2p_l79_e582939d8a_571
                                                            value_589 = _Cell(value_588)
                                                            _stmt_stack[-1].append(value_589)
                                                            value_590 = local_t2p_l80_57d75c6e32_578
                                                            value_591 = _Cell(value_590)
                                                            _stmt_stack[-1].append(value_591)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_592 = _Vector([], 0)
                                                                    local_t2p_l82_620cd159b2_592 = _roots.bind(_Cell(value_592))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_594 = _roots.keep(local_t2p_l82_620cd159b2_592)
                                                                value_595 = value_594
                                                            value_596 = _Cell(value_595)
                                                            _stmt_stack[-1].append(value_596)
                                                            value_597 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_587, value_589, value_591, value_596)
                                                            _stmt_stack[-1].append(value_597)
                                                            value_598 = value_597
                                                        value_599 = _Cell(value_598)
                                                        _stmt_stack[-1].append(value_599)
                                                        value_600 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_599)
                                                        _stmt_stack[-1].append(value_600)
                                                        value_601 = _Cell(value_600)
                                                        _stmt_stack[-1].append(value_601)
                                                        value_602 = ""
                                                        value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_602,))
                                                        _stmt_stack[-1].append(value_603)
                                                        value_604 = _Cell(value_603)
                                                        _stmt_stack[-1].append(value_604)
                                                        value_605 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_601, value_604)
                                                        _stmt_stack[-1].append(value_605)
                                                        value_606 = _Cell(value_605)
                                                        _stmt_stack[-1].append(value_606)
                                                        value_607 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_567, value_606)
                                                        _stmt_stack[-1].append(value_607)
                                                        value_608 = _Cell(value_607)
                                                        _stmt_stack[-1].append(value_608)
                                                        value_609 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_556, value_608)
                                                        _stmt_stack[-1].append(value_609)
                                                        raise _Return(value_609)
                                        value_354()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_610 = local_t2p_l51_495981ac44_12
                                    value_611 = value_610 <= 3
                                    if value_611:
                                        def value_612():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_613 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_613)
                                                        value_614 = _Cell(False)
                                                        _stmt_stack[-1].append(value_614)
                                                        value_615 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_613, value_614)
                                                        _stmt_stack[-1].append(value_615)
                                                        local_t2p_l83_8862fa430a_615 = value_615
                                                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_615)
                                                    with _roots.heap.statement_context:
                                                        value_617 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_617)
                                                        value_618 = _Cell(False)
                                                        _stmt_stack[-1].append(value_618)
                                                        value_619 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_617, value_618)
                                                        _stmt_stack[-1].append(value_619)
                                                        local_t2p_l84_b80febd6a6_619 = value_619
                                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_619)
                                                    with _roots.heap.statement_context:
                                                        value_621 = local_t2p_l83_8862fa430a_615
                                                        value_622 = _Cell(value_621)
                                                        _stmt_stack[-1].append(value_622)
                                                        value_623 = local_t2p_l49_dfa465f779_6.get()
                                                        _stmt_stack[-1].append(value_623)
                                                        value_624 = _Cell(value_623)
                                                        _stmt_stack[-1].append(value_624)
                                                        value_625 = _Cell("exact")
                                                        _stmt_stack[-1].append(value_625)
                                                        value_626 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_624, value_625)
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = _Cell(value_626)
                                                        _stmt_stack[-1].append(value_627)
                                                        value_628 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_627)
                                                        if value_628:
                                                            value_630 = "exactly "
                                                            value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_630,))
                                                            _stmt_stack[-1].append(value_631)
                                                            value_629 = value_631
                                                        else:
                                                            value_632 = local_t2p_l49_dfa465f779_6.get()
                                                            _stmt_stack[-1].append(value_632)
                                                            value_633 = _Cell(value_632)
                                                            _stmt_stack[-1].append(value_633)
                                                            value_634 = _Cell("inclusive")
                                                            _stmt_stack[-1].append(value_634)
                                                            value_635 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_633, value_634)
                                                            _stmt_stack[-1].append(value_635)
                                                            value_636 = _Cell(value_635)
                                                            _stmt_stack[-1].append(value_636)
                                                            value_637 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_636)
                                                            if value_637:
                                                                value_639 = ">="
                                                                value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_639,))
                                                                _stmt_stack[-1].append(value_640)
                                                                value_638 = value_640
                                                            else:
                                                                value_641 = ">"
                                                                value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_641,))
                                                                _stmt_stack[-1].append(value_642)
                                                                value_638 = value_642
                                                            value_629 = value_638
                                                        value_643 = _Cell(value_629)
                                                        _stmt_stack[-1].append(value_643)
                                                        value_644 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_622, value_643)
                                                    with _roots.heap.statement_context:
                                                        value_645 = local_t2p_l84_b80febd6a6_619
                                                        value_646 = _Cell(value_645)
                                                        _stmt_stack[-1].append(value_646)
                                                        value_647 = local_t2p_l43_afdf41e8b9_0.get()
                                                        _stmt_stack[-1].append(value_647)
                                                        value_648 = _Cell(value_647)
                                                        _stmt_stack[-1].append(value_648)
                                                        value_649 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_648)
                                                        _stmt_stack[-1].append(value_649)
                                                        value_650 = _Cell(value_649)
                                                        _stmt_stack[-1].append(value_650)
                                                        value_651 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_651)
                                                        value_652 = _Cell(value_651)
                                                        _stmt_stack[-1].append(value_652)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_653 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_653)
                                                                value_654 = _Cell(value_653)
                                                                _stmt_stack[-1].append(value_654)
                                                                value_655 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_655)
                                                                value_656 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_654, value_655)
                                                                _stmt_stack[-1].append(value_656)
                                                                value_657 = _Cell(value_656)
                                                                _stmt_stack[-1].append(value_657)
                                                                value_658 = _roots.keep(_Vector([value_657], 1))
                                                                local_t2p_l85_d19e62c43f_658 = _roots.bind(_Cell(value_658))
                                                            value_660 = _roots.keep(local_t2p_l85_d19e62c43f_658)
                                                            value_661 = value_660
                                                        value_662 = _Cell(value_661)
                                                        _stmt_stack[-1].append(value_662)
                                                        value_663 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_663)
                                                        value_664 = _Cell(True)
                                                        _stmt_stack[-1].append(value_664)
                                                        value_665 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_650, value_652, value_662, value_663, value_664)
                                                        _stmt_stack[-1].append(value_665)
                                                        value_666 = _Cell(value_665)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_646, value_666)
                                                    with _roots.heap.statement_context:
                                                        value_668 = local_t2p_l84_b80febd6a6_619
                                                        value_669 = _Cell(value_668)
                                                        _stmt_stack[-1].append(value_669)
                                                        value_670 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_669)
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = _Cell(value_670)
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_671)
                                                        if value_672:
                                                            with _roots.heap.statement_context:
                                                                value_673 = "Too small: expected "
                                                                value_674 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_673,))
                                                                _stmt_stack[-1].append(value_674)
                                                                value_675 = _Cell(value_674)
                                                                _stmt_stack[-1].append(value_675)
                                                                value_676 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_676)
                                                                value_677 = _Cell(value_676)
                                                                _stmt_stack[-1].append(value_677)
                                                                value_678 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_678)
                                                                value_679 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_677, value_678)
                                                                _stmt_stack[-1].append(value_679)
                                                                value_680 = _Cell(value_679)
                                                                _stmt_stack[-1].append(value_680)
                                                                value_681 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_680)
                                                                _stmt_stack[-1].append(value_681)
                                                                value_682 = _Cell(value_681)
                                                                _stmt_stack[-1].append(value_682)
                                                                value_683 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_675, value_682)
                                                                _stmt_stack[-1].append(value_683)
                                                                value_684 = _Cell(value_683)
                                                                _stmt_stack[-1].append(value_684)
                                                                value_685 = " to have "
                                                                value_686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_685,))
                                                                _stmt_stack[-1].append(value_686)
                                                                value_687 = _Cell(value_686)
                                                                _stmt_stack[-1].append(value_687)
                                                                value_688 = local_t2p_l83_8862fa430a_615
                                                                value_689 = _Cell(value_688)
                                                                _stmt_stack[-1].append(value_689)
                                                                value_690 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_689)
                                                                _stmt_stack[-1].append(value_690)
                                                                value_691 = _Cell(value_690)
                                                                _stmt_stack[-1].append(value_691)
                                                                value_692 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_691)
                                                                _stmt_stack[-1].append(value_692)
                                                                value_693 = _Cell(value_692)
                                                                _stmt_stack[-1].append(value_693)
                                                                value_694 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_687, value_693)
                                                                _stmt_stack[-1].append(value_694)
                                                                value_695 = _Cell(value_694)
                                                                _stmt_stack[-1].append(value_695)
                                                                value_696 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_684, value_695)
                                                                _stmt_stack[-1].append(value_696)
                                                                value_697 = _Cell(value_696)
                                                                _stmt_stack[-1].append(value_697)
                                                                value_698 = ""
                                                                value_699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_698,))
                                                                _stmt_stack[-1].append(value_699)
                                                                value_700 = _Cell(value_699)
                                                                _stmt_stack[-1].append(value_700)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_701 = local_t2p_l49_dfa465f779_6.get()
                                                                        _stmt_stack[-1].append(value_701)
                                                                        value_702 = _Cell(value_701)
                                                                        _stmt_stack[-1].append(value_702)
                                                                        value_703 = _Cell("minimum")
                                                                        _stmt_stack[-1].append(value_703)
                                                                        value_704 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_702, value_703)
                                                                        _stmt_stack[-1].append(value_704)
                                                                        local_t2p_l86_e42fdd540d_704 = value_704
                                                                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_704)
                                                                    with _roots.heap.statement_context:
                                                                        value_706 = local_t2p_l86_e42fdd540d_704
                                                                        value_707 = _Cell(value_706)
                                                                        _stmt_stack[-1].append(value_707)
                                                                        value_708 = "toString"
                                                                        value_709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_708,))
                                                                        _stmt_stack[-1].append(value_709)
                                                                        value_710 = _Cell(value_709)
                                                                        _stmt_stack[-1].append(value_710)
                                                                        value_711 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_707, value_710)
                                                                        _stmt_stack[-1].append(value_711)
                                                                        local_t2p_l87_b8501ed3b0_711 = value_711
                                                                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_711)
                                                                    with _roots.heap.statement_context:
                                                                        value_713 = local_t2p_l86_e42fdd540d_704
                                                                        value_714 = _Cell(value_713)
                                                                        _stmt_stack[-1].append(value_714)
                                                                        value_715 = local_t2p_l87_b8501ed3b0_711
                                                                        value_716 = _Cell(value_715)
                                                                        _stmt_stack[-1].append(value_716)
                                                                        value_717 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_714, value_716)
                                                                        _stmt_stack[-1].append(value_717)
                                                                        local_t2p_l88_53a4f681e3_717 = value_717
                                                                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_717)
                                                                    value_719 = local_t2p_l88_53a4f681e3_717
                                                                    value_720 = _Cell(value_719)
                                                                    _stmt_stack[-1].append(value_720)
                                                                    value_721 = local_t2p_l86_e42fdd540d_704
                                                                    value_722 = _Cell(value_721)
                                                                    _stmt_stack[-1].append(value_722)
                                                                    value_723 = local_t2p_l87_b8501ed3b0_711
                                                                    value_724 = _Cell(value_723)
                                                                    _stmt_stack[-1].append(value_724)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_725 = _Vector([], 0)
                                                                            local_t2p_l89_8ab40717a2_725 = _roots.bind(_Cell(value_725))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_727 = _roots.keep(local_t2p_l89_8ab40717a2_725)
                                                                        value_728 = value_727
                                                                    value_729 = _Cell(value_728)
                                                                    _stmt_stack[-1].append(value_729)
                                                                    value_730 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_720, value_722, value_724, value_729)
                                                                    _stmt_stack[-1].append(value_730)
                                                                    value_731 = value_730
                                                                value_732 = _Cell(value_731)
                                                                _stmt_stack[-1].append(value_732)
                                                                value_733 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_732)
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = _Cell(value_733)
                                                                _stmt_stack[-1].append(value_734)
                                                                value_735 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_700, value_734)
                                                                _stmt_stack[-1].append(value_735)
                                                                value_736 = _Cell(value_735)
                                                                _stmt_stack[-1].append(value_736)
                                                                value_737 = " "
                                                                value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_737,))
                                                                _stmt_stack[-1].append(value_738)
                                                                value_739 = _Cell(value_738)
                                                                _stmt_stack[-1].append(value_739)
                                                                value_740 = local_t2p_l84_b80febd6a6_619
                                                                value_741 = _Cell(value_740)
                                                                _stmt_stack[-1].append(value_741)
                                                                value_742 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_741)
                                                                _stmt_stack[-1].append(value_742)
                                                                value_743 = _Cell(value_742)
                                                                _stmt_stack[-1].append(value_743)
                                                                value_744 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_744)
                                                                value_745 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_743, value_744)
                                                                _stmt_stack[-1].append(value_745)
                                                                value_746 = _Cell(value_745)
                                                                _stmt_stack[-1].append(value_746)
                                                                value_747 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_746)
                                                                _stmt_stack[-1].append(value_747)
                                                                value_748 = _Cell(value_747)
                                                                _stmt_stack[-1].append(value_748)
                                                                value_749 = ""
                                                                value_750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_749,))
                                                                _stmt_stack[-1].append(value_750)
                                                                value_751 = _Cell(value_750)
                                                                _stmt_stack[-1].append(value_751)
                                                                value_752 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_748, value_751)
                                                                _stmt_stack[-1].append(value_752)
                                                                value_753 = _Cell(value_752)
                                                                _stmt_stack[-1].append(value_753)
                                                                value_754 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_739, value_753)
                                                                _stmt_stack[-1].append(value_754)
                                                                value_755 = _Cell(value_754)
                                                                _stmt_stack[-1].append(value_755)
                                                                value_756 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_736, value_755)
                                                                _stmt_stack[-1].append(value_756)
                                                                value_757 = _Cell(value_756)
                                                                _stmt_stack[-1].append(value_757)
                                                                value_758 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_697, value_757)
                                                                _stmt_stack[-1].append(value_758)
                                                                raise _Return(value_758)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_759 = "Too small: expected "
                                                        value_760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_759,))
                                                        _stmt_stack[-1].append(value_760)
                                                        value_761 = _Cell(value_760)
                                                        _stmt_stack[-1].append(value_761)
                                                        value_762 = local_t2p_l49_dfa465f779_6.get()
                                                        _stmt_stack[-1].append(value_762)
                                                        value_763 = _Cell(value_762)
                                                        _stmt_stack[-1].append(value_763)
                                                        value_764 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_764)
                                                        value_765 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_763, value_764)
                                                        _stmt_stack[-1].append(value_765)
                                                        value_766 = _Cell(value_765)
                                                        _stmt_stack[-1].append(value_766)
                                                        value_767 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_766)
                                                        _stmt_stack[-1].append(value_767)
                                                        value_768 = _Cell(value_767)
                                                        _stmt_stack[-1].append(value_768)
                                                        value_769 = " to be "
                                                        value_770 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_769,))
                                                        _stmt_stack[-1].append(value_770)
                                                        value_771 = _Cell(value_770)
                                                        _stmt_stack[-1].append(value_771)
                                                        value_772 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_768, value_771)
                                                        _stmt_stack[-1].append(value_772)
                                                        value_773 = _Cell(value_772)
                                                        _stmt_stack[-1].append(value_773)
                                                        value_774 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_761, value_773)
                                                        _stmt_stack[-1].append(value_774)
                                                        value_775 = _Cell(value_774)
                                                        _stmt_stack[-1].append(value_775)
                                                        value_776 = local_t2p_l83_8862fa430a_615
                                                        value_777 = _Cell(value_776)
                                                        _stmt_stack[-1].append(value_777)
                                                        value_778 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_777)
                                                        _stmt_stack[-1].append(value_778)
                                                        value_779 = _Cell(value_778)
                                                        _stmt_stack[-1].append(value_779)
                                                        value_780 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_779)
                                                        _stmt_stack[-1].append(value_780)
                                                        value_781 = _Cell(value_780)
                                                        _stmt_stack[-1].append(value_781)
                                                        value_782 = ""
                                                        value_783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_782,))
                                                        _stmt_stack[-1].append(value_783)
                                                        value_784 = _Cell(value_783)
                                                        _stmt_stack[-1].append(value_784)
                                                        value_785 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_781, value_784)
                                                        _stmt_stack[-1].append(value_785)
                                                        value_786 = _Cell(value_785)
                                                        _stmt_stack[-1].append(value_786)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_787 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_787)
                                                                value_788 = _Cell(value_787)
                                                                _stmt_stack[-1].append(value_788)
                                                                value_789 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_789)
                                                                value_790 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_788, value_789)
                                                                _stmt_stack[-1].append(value_790)
                                                                local_t2p_l90_7eadb0def4_790 = value_790
                                                                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_790)
                                                            with _roots.heap.statement_context:
                                                                value_792 = local_t2p_l90_7eadb0def4_790
                                                                value_793 = _Cell(value_792)
                                                                _stmt_stack[-1].append(value_793)
                                                                value_794 = "toString"
                                                                value_795 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_794,))
                                                                _stmt_stack[-1].append(value_795)
                                                                value_796 = _Cell(value_795)
                                                                _stmt_stack[-1].append(value_796)
                                                                value_797 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_793, value_796)
                                                                _stmt_stack[-1].append(value_797)
                                                                local_t2p_l91_73f9084c56_797 = value_797
                                                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_797)
                                                            with _roots.heap.statement_context:
                                                                value_799 = local_t2p_l90_7eadb0def4_790
                                                                value_800 = _Cell(value_799)
                                                                _stmt_stack[-1].append(value_800)
                                                                value_801 = local_t2p_l91_73f9084c56_797
                                                                value_802 = _Cell(value_801)
                                                                _stmt_stack[-1].append(value_802)
                                                                value_803 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_800, value_802)
                                                                _stmt_stack[-1].append(value_803)
                                                                local_t2p_l92_887e886a3b_803 = value_803
                                                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_803)
                                                            value_805 = local_t2p_l92_887e886a3b_803
                                                            value_806 = _Cell(value_805)
                                                            _stmt_stack[-1].append(value_806)
                                                            value_807 = local_t2p_l90_7eadb0def4_790
                                                            value_808 = _Cell(value_807)
                                                            _stmt_stack[-1].append(value_808)
                                                            value_809 = local_t2p_l91_73f9084c56_797
                                                            value_810 = _Cell(value_809)
                                                            _stmt_stack[-1].append(value_810)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_811 = _Vector([], 0)
                                                                    local_t2p_l93_bae8f70828_811 = _roots.bind(_Cell(value_811))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_813 = _roots.keep(local_t2p_l93_bae8f70828_811)
                                                                value_814 = value_813
                                                            value_815 = _Cell(value_814)
                                                            _stmt_stack[-1].append(value_815)
                                                            value_816 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_806, value_808, value_810, value_815)
                                                            _stmt_stack[-1].append(value_816)
                                                            value_817 = value_816
                                                        value_818 = _Cell(value_817)
                                                        _stmt_stack[-1].append(value_818)
                                                        value_819 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_818)
                                                        _stmt_stack[-1].append(value_819)
                                                        value_820 = _Cell(value_819)
                                                        _stmt_stack[-1].append(value_820)
                                                        value_821 = ""
                                                        value_822 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_821,))
                                                        _stmt_stack[-1].append(value_822)
                                                        value_823 = _Cell(value_822)
                                                        _stmt_stack[-1].append(value_823)
                                                        value_824 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_820, value_823)
                                                        _stmt_stack[-1].append(value_824)
                                                        value_825 = _Cell(value_824)
                                                        _stmt_stack[-1].append(value_825)
                                                        value_826 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_786, value_825)
                                                        _stmt_stack[-1].append(value_826)
                                                        value_827 = _Cell(value_826)
                                                        _stmt_stack[-1].append(value_827)
                                                        value_828 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_775, value_827)
                                                        _stmt_stack[-1].append(value_828)
                                                        raise _Return(value_828)
                                        value_612()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_829 = local_t2p_l51_495981ac44_12
                                    value_830 = value_829 <= 4
                                    if value_830:
                                        def value_831():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_832 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_832)
                                                        value_833 = _Cell(False)
                                                        _stmt_stack[-1].append(value_833)
                                                        value_834 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_832, value_833)
                                                        _stmt_stack[-1].append(value_834)
                                                        local_t2p_l94_457d2acd90_834 = value_834
                                                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_834)
                                                    with _roots.heap.statement_context:
                                                        value_836 = local_t2p_l94_457d2acd90_834
                                                        value_837 = _Cell(value_836)
                                                        _stmt_stack[-1].append(value_837)
                                                        value_838 = local_t2p_l49_dfa465f779_6.get()
                                                        _stmt_stack[-1].append(value_838)
                                                        value_839 = _Cell(value_838)
                                                        _stmt_stack[-1].append(value_839)
                                                        value_840 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_837, value_839)
                                                    with _roots.heap.statement_context:
                                                        value_841 = local_t2p_l94_457d2acd90_834
                                                        value_842 = _Cell(value_841)
                                                        _stmt_stack[-1].append(value_842)
                                                        value_843 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_842)
                                                        _stmt_stack[-1].append(value_843)
                                                        value_844 = _Cell(value_843)
                                                        _stmt_stack[-1].append(value_844)
                                                        value_845 = _Cell("format")
                                                        _stmt_stack[-1].append(value_845)
                                                        value_846 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_844, value_845)
                                                        _stmt_stack[-1].append(value_846)
                                                        value_847 = _Cell(value_846)
                                                        _stmt_stack[-1].append(value_847)
                                                        value_848 = "starts_with"
                                                        value_849 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_848,))
                                                        _stmt_stack[-1].append(value_849)
                                                        value_850 = _Cell(value_849)
                                                        _stmt_stack[-1].append(value_850)
                                                        value_851 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_847, value_850)
                                                        value_852 = value_851
                                                        value_853 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_852,))
                                                        _stmt_stack[-1].append(value_853)
                                                        value_854 = _Cell(value_853)
                                                        _stmt_stack[-1].append(value_854)
                                                        value_855 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_854)
                                                        if value_855:
                                                            with _roots.heap.statement_context:
                                                                value_856 = "Invalid string: must start with \""
                                                                value_857 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_856,))
                                                                _stmt_stack[-1].append(value_857)
                                                                value_858 = _Cell(value_857)
                                                                _stmt_stack[-1].append(value_858)
                                                                value_859 = local_t2p_l94_457d2acd90_834
                                                                value_860 = _Cell(value_859)
                                                                _stmt_stack[-1].append(value_860)
                                                                value_861 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_860)
                                                                _stmt_stack[-1].append(value_861)
                                                                value_862 = _Cell(value_861)
                                                                _stmt_stack[-1].append(value_862)
                                                                value_863 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_863)
                                                                value_864 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_862, value_863)
                                                                _stmt_stack[-1].append(value_864)
                                                                value_865 = _Cell(value_864)
                                                                _stmt_stack[-1].append(value_865)
                                                                value_866 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_865)
                                                                _stmt_stack[-1].append(value_866)
                                                                value_867 = _Cell(value_866)
                                                                _stmt_stack[-1].append(value_867)
                                                                value_868 = "\""
                                                                value_869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_868,))
                                                                _stmt_stack[-1].append(value_869)
                                                                value_870 = _Cell(value_869)
                                                                _stmt_stack[-1].append(value_870)
                                                                value_871 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_867, value_870)
                                                                _stmt_stack[-1].append(value_871)
                                                                value_872 = _Cell(value_871)
                                                                _stmt_stack[-1].append(value_872)
                                                                value_873 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_858, value_872)
                                                                _stmt_stack[-1].append(value_873)
                                                                raise _Return(value_873)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_874 = local_t2p_l94_457d2acd90_834
                                                        value_875 = _Cell(value_874)
                                                        _stmt_stack[-1].append(value_875)
                                                        value_876 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_875)
                                                        _stmt_stack[-1].append(value_876)
                                                        value_877 = _Cell(value_876)
                                                        _stmt_stack[-1].append(value_877)
                                                        value_878 = _Cell("format")
                                                        _stmt_stack[-1].append(value_878)
                                                        value_879 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_877, value_878)
                                                        _stmt_stack[-1].append(value_879)
                                                        value_880 = _Cell(value_879)
                                                        _stmt_stack[-1].append(value_880)
                                                        value_881 = "ends_with"
                                                        value_882 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_881,))
                                                        _stmt_stack[-1].append(value_882)
                                                        value_883 = _Cell(value_882)
                                                        _stmt_stack[-1].append(value_883)
                                                        value_884 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_880, value_883)
                                                        value_885 = value_884
                                                        value_886 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_885,))
                                                        _stmt_stack[-1].append(value_886)
                                                        value_887 = _Cell(value_886)
                                                        _stmt_stack[-1].append(value_887)
                                                        value_888 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_887)
                                                        if value_888:
                                                            with _roots.heap.statement_context:
                                                                value_889 = "Invalid string: must end with \""
                                                                value_890 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_889,))
                                                                _stmt_stack[-1].append(value_890)
                                                                value_891 = _Cell(value_890)
                                                                _stmt_stack[-1].append(value_891)
                                                                value_892 = local_t2p_l94_457d2acd90_834
                                                                value_893 = _Cell(value_892)
                                                                _stmt_stack[-1].append(value_893)
                                                                value_894 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_893)
                                                                _stmt_stack[-1].append(value_894)
                                                                value_895 = _Cell(value_894)
                                                                _stmt_stack[-1].append(value_895)
                                                                value_896 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_896)
                                                                value_897 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_895, value_896)
                                                                _stmt_stack[-1].append(value_897)
                                                                value_898 = _Cell(value_897)
                                                                _stmt_stack[-1].append(value_898)
                                                                value_899 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_898)
                                                                _stmt_stack[-1].append(value_899)
                                                                value_900 = _Cell(value_899)
                                                                _stmt_stack[-1].append(value_900)
                                                                value_901 = "\""
                                                                value_902 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_901,))
                                                                _stmt_stack[-1].append(value_902)
                                                                value_903 = _Cell(value_902)
                                                                _stmt_stack[-1].append(value_903)
                                                                value_904 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_900, value_903)
                                                                _stmt_stack[-1].append(value_904)
                                                                value_905 = _Cell(value_904)
                                                                _stmt_stack[-1].append(value_905)
                                                                value_906 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_891, value_905)
                                                                _stmt_stack[-1].append(value_906)
                                                                raise _Return(value_906)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_907 = local_t2p_l94_457d2acd90_834
                                                        value_908 = _Cell(value_907)
                                                        _stmt_stack[-1].append(value_908)
                                                        value_909 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_908)
                                                        _stmt_stack[-1].append(value_909)
                                                        value_910 = _Cell(value_909)
                                                        _stmt_stack[-1].append(value_910)
                                                        value_911 = _Cell("format")
                                                        _stmt_stack[-1].append(value_911)
                                                        value_912 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_910, value_911)
                                                        _stmt_stack[-1].append(value_912)
                                                        value_913 = _Cell(value_912)
                                                        _stmt_stack[-1].append(value_913)
                                                        value_914 = "includes"
                                                        value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_914,))
                                                        _stmt_stack[-1].append(value_915)
                                                        value_916 = _Cell(value_915)
                                                        _stmt_stack[-1].append(value_916)
                                                        value_917 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_913, value_916)
                                                        value_918 = value_917
                                                        value_919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_918,))
                                                        _stmt_stack[-1].append(value_919)
                                                        value_920 = _Cell(value_919)
                                                        _stmt_stack[-1].append(value_920)
                                                        value_921 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_920)
                                                        if value_921:
                                                            with _roots.heap.statement_context:
                                                                value_922 = "Invalid string: must include \""
                                                                value_923 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_922,))
                                                                _stmt_stack[-1].append(value_923)
                                                                value_924 = _Cell(value_923)
                                                                _stmt_stack[-1].append(value_924)
                                                                value_925 = local_t2p_l94_457d2acd90_834
                                                                value_926 = _Cell(value_925)
                                                                _stmt_stack[-1].append(value_926)
                                                                value_927 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_926)
                                                                _stmt_stack[-1].append(value_927)
                                                                value_928 = _Cell(value_927)
                                                                _stmt_stack[-1].append(value_928)
                                                                value_929 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_929)
                                                                value_930 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_928, value_929)
                                                                _stmt_stack[-1].append(value_930)
                                                                value_931 = _Cell(value_930)
                                                                _stmt_stack[-1].append(value_931)
                                                                value_932 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_931)
                                                                _stmt_stack[-1].append(value_932)
                                                                value_933 = _Cell(value_932)
                                                                _stmt_stack[-1].append(value_933)
                                                                value_934 = "\""
                                                                value_935 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_934,))
                                                                _stmt_stack[-1].append(value_935)
                                                                value_936 = _Cell(value_935)
                                                                _stmt_stack[-1].append(value_936)
                                                                value_937 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_933, value_936)
                                                                _stmt_stack[-1].append(value_937)
                                                                value_938 = _Cell(value_937)
                                                                _stmt_stack[-1].append(value_938)
                                                                value_939 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_924, value_938)
                                                                _stmt_stack[-1].append(value_939)
                                                                raise _Return(value_939)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_940 = local_t2p_l94_457d2acd90_834
                                                        value_941 = _Cell(value_940)
                                                        _stmt_stack[-1].append(value_941)
                                                        value_942 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_941)
                                                        _stmt_stack[-1].append(value_942)
                                                        value_943 = _Cell(value_942)
                                                        _stmt_stack[-1].append(value_943)
                                                        value_944 = _Cell("format")
                                                        _stmt_stack[-1].append(value_944)
                                                        value_945 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_943, value_944)
                                                        _stmt_stack[-1].append(value_945)
                                                        value_946 = _Cell(value_945)
                                                        _stmt_stack[-1].append(value_946)
                                                        value_947 = "regex"
                                                        value_948 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_947,))
                                                        _stmt_stack[-1].append(value_948)
                                                        value_949 = _Cell(value_948)
                                                        _stmt_stack[-1].append(value_949)
                                                        value_950 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_946, value_949)
                                                        value_951 = value_950
                                                        value_952 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_951,))
                                                        _stmt_stack[-1].append(value_952)
                                                        value_953 = _Cell(value_952)
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_953)
                                                        if value_954:
                                                            with _roots.heap.statement_context:
                                                                value_955 = "Invalid string: must match pattern "
                                                                value_956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_955,))
                                                                _stmt_stack[-1].append(value_956)
                                                                value_957 = _Cell(value_956)
                                                                _stmt_stack[-1].append(value_957)
                                                                value_958 = local_t2p_l94_457d2acd90_834
                                                                value_959 = _Cell(value_958)
                                                                _stmt_stack[-1].append(value_959)
                                                                value_960 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_959)
                                                                _stmt_stack[-1].append(value_960)
                                                                value_961 = _Cell(value_960)
                                                                _stmt_stack[-1].append(value_961)
                                                                value_962 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_962)
                                                                value_963 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_961, value_962)
                                                                _stmt_stack[-1].append(value_963)
                                                                value_964 = _Cell(value_963)
                                                                _stmt_stack[-1].append(value_964)
                                                                value_965 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_964)
                                                                _stmt_stack[-1].append(value_965)
                                                                value_966 = _Cell(value_965)
                                                                _stmt_stack[-1].append(value_966)
                                                                value_967 = ""
                                                                value_968 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_967,))
                                                                _stmt_stack[-1].append(value_968)
                                                                value_969 = _Cell(value_968)
                                                                _stmt_stack[-1].append(value_969)
                                                                value_970 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_966, value_969)
                                                                _stmt_stack[-1].append(value_970)
                                                                value_971 = _Cell(value_970)
                                                                _stmt_stack[-1].append(value_971)
                                                                value_972 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_957, value_971)
                                                                _stmt_stack[-1].append(value_972)
                                                                raise _Return(value_972)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_973 = "Invalid "
                                                        value_974 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_973,))
                                                        _stmt_stack[-1].append(value_974)
                                                        value_975 = _Cell(value_974)
                                                        _stmt_stack[-1].append(value_975)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_976 = local_t2p_l44_98e87f3811_1.get()
                                                                _stmt_stack[-1].append(value_976)
                                                                value_977 = _Cell(value_976)
                                                                _stmt_stack[-1].append(value_977)
                                                                value_978 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_977)
                                                                _stmt_stack[-1].append(value_978)
                                                                value_979 = _Cell(value_978)
                                                                _stmt_stack[-1].append(value_979)
                                                                value_980 = local_t2p_l94_457d2acd90_834
                                                                value_981 = _Cell(value_980)
                                                                _stmt_stack[-1].append(value_981)
                                                                value_982 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_981)
                                                                _stmt_stack[-1].append(value_982)
                                                                value_983 = _Cell(value_982)
                                                                _stmt_stack[-1].append(value_983)
                                                                value_984 = _Cell("format")
                                                                _stmt_stack[-1].append(value_984)
                                                                value_985 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_983, value_984)
                                                                _stmt_stack[-1].append(value_985)
                                                                value_986 = _Cell(value_985)
                                                                _stmt_stack[-1].append(value_986)
                                                                value_987 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_979, value_986)
                                                                _stmt_stack[-1].append(value_987)
                                                                local_t2p_l95_83189293b8_987 = value_987
                                                                _roots.scopes[-1].append(local_t2p_l95_83189293b8_987)
                                                            value_989 = local_t2p_l95_83189293b8_987
                                                            value_990 = value_989.tag
                                                            value_991 = value_990 == 0
                                                            value_992 = value_991
                                                            if not value_991:
                                                                value_993 = local_t2p_l95_83189293b8_987
                                                                value_994 = value_993.tag
                                                                value_995 = value_994 == 1
                                                                value_992 = value_995
                                                            if value_992:
                                                                value_997 = local_t2p_l49_dfa465f779_6.get()
                                                                _stmt_stack[-1].append(value_997)
                                                                value_998 = _Cell(value_997)
                                                                _stmt_stack[-1].append(value_998)
                                                                value_999 = _Cell("format")
                                                                _stmt_stack[-1].append(value_999)
                                                                value_1000 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_998, value_999)
                                                                _stmt_stack[-1].append(value_1000)
                                                                value_996 = value_1000
                                                            else:
                                                                value_1001 = local_t2p_l95_83189293b8_987
                                                                value_996 = value_1001
                                                            value_1002 = _roots.keep(value_996)
                                                        value_1003 = _Cell(value_1002)
                                                        _stmt_stack[-1].append(value_1003)
                                                        value_1004 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1003)
                                                        _stmt_stack[-1].append(value_1004)
                                                        value_1005 = _Cell(value_1004)
                                                        _stmt_stack[-1].append(value_1005)
                                                        value_1006 = ""
                                                        value_1007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1006,))
                                                        _stmt_stack[-1].append(value_1007)
                                                        value_1008 = _Cell(value_1007)
                                                        _stmt_stack[-1].append(value_1008)
                                                        value_1009 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1005, value_1008)
                                                        _stmt_stack[-1].append(value_1009)
                                                        value_1010 = _Cell(value_1009)
                                                        _stmt_stack[-1].append(value_1010)
                                                        value_1011 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_975, value_1010)
                                                        _stmt_stack[-1].append(value_1011)
                                                        raise _Return(value_1011)
                                        value_831()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1012 = local_t2p_l51_495981ac44_12
                                    value_1013 = value_1012 <= 5
                                    if value_1013:
                                        def value_1014():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1015 = "Invalid number: must be a multiple of "
                                                value_1016 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1015,))
                                                _stmt_stack[-1].append(value_1016)
                                                value_1017 = _Cell(value_1016)
                                                _stmt_stack[-1].append(value_1017)
                                                value_1018 = local_t2p_l49_dfa465f779_6.get()
                                                _stmt_stack[-1].append(value_1018)
                                                value_1019 = _Cell(value_1018)
                                                _stmt_stack[-1].append(value_1019)
                                                value_1020 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1020)
                                                value_1021 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1019, value_1020)
                                                _stmt_stack[-1].append(value_1021)
                                                value_1022 = _Cell(value_1021)
                                                _stmt_stack[-1].append(value_1022)
                                                value_1023 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1022)
                                                _stmt_stack[-1].append(value_1023)
                                                value_1024 = _Cell(value_1023)
                                                _stmt_stack[-1].append(value_1024)
                                                value_1025 = ""
                                                value_1026 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1025,))
                                                _stmt_stack[-1].append(value_1026)
                                                value_1027 = _Cell(value_1026)
                                                _stmt_stack[-1].append(value_1027)
                                                value_1028 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1024, value_1027)
                                                _stmt_stack[-1].append(value_1028)
                                                value_1029 = _Cell(value_1028)
                                                _stmt_stack[-1].append(value_1029)
                                                value_1030 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1017, value_1029)
                                                _stmt_stack[-1].append(value_1030)
                                                raise _Return(value_1030)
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
                                        value_1014()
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
                                    value_1031 = local_t2p_l51_495981ac44_12
                                    value_1032 = value_1031 <= 6
                                    if value_1032:
                                        def value_1033():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            with _roots.heap.statement_context:
                                                value_1034 = "Unrecognized key"
                                                value_1035 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1034,))
                                                _stmt_stack[-1].append(value_1035)
                                                value_1036 = _Cell(value_1035)
                                                _stmt_stack[-1].append(value_1036)
                                                value_1037 = local_t2p_l49_dfa465f779_6.get()
                                                _stmt_stack[-1].append(value_1037)
                                                value_1038 = _Cell(value_1037)
                                                _stmt_stack[-1].append(value_1038)
                                                value_1039 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1039)
                                                value_1040 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1038, value_1039)
                                                _stmt_stack[-1].append(value_1040)
                                                value_1041 = _Cell(value_1040)
                                                _stmt_stack[-1].append(value_1041)
                                                value_1042 = _Cell("length")
                                                _stmt_stack[-1].append(value_1042)
                                                value_1043 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1041, value_1042)
                                                _stmt_stack[-1].append(value_1043)
                                                value_1044 = _Cell(value_1043)
                                                _stmt_stack[-1].append(value_1044)
                                                value_1045 = 1.0
                                                value_1046 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1045,))
                                                _stmt_stack[-1].append(value_1046)
                                                value_1047 = _Cell(value_1046)
                                                _stmt_stack[-1].append(value_1047)
                                                value_1048 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1048)
                                                value_1049 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1044, value_1047, value_1048)
                                                value_1050 = value_1049
                                                value_1051 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1050,))
                                                _stmt_stack[-1].append(value_1051)
                                                value_1052 = _Cell(value_1051)
                                                _stmt_stack[-1].append(value_1052)
                                                value_1053 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1052)
                                                if value_1053:
                                                    value_1055 = "s"
                                                    value_1056 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1055,))
                                                    _stmt_stack[-1].append(value_1056)
                                                    value_1054 = value_1056
                                                else:
                                                    value_1057 = ""
                                                    value_1058 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1057,))
                                                    _stmt_stack[-1].append(value_1058)
                                                    value_1054 = value_1058
                                                value_1059 = _Cell(value_1054)
                                                _stmt_stack[-1].append(value_1059)
                                                value_1060 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1059)
                                                _stmt_stack[-1].append(value_1060)
                                                value_1061 = _Cell(value_1060)
                                                _stmt_stack[-1].append(value_1061)
                                                value_1062 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1036, value_1061)
                                                _stmt_stack[-1].append(value_1062)
                                                value_1063 = _Cell(value_1062)
                                                _stmt_stack[-1].append(value_1063)
                                                value_1064 = ": "
                                                value_1065 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1064,))
                                                _stmt_stack[-1].append(value_1065)
                                                value_1066 = _Cell(value_1065)
                                                _stmt_stack[-1].append(value_1066)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1067 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_1067)
                                                        value_1068 = _Cell(value_1067)
                                                        _stmt_stack[-1].append(value_1068)
                                                        value_1069 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1068)
                                                        _stmt_stack[-1].append(value_1069)
                                                        local_t2p_l96_15cb31a92e_1069 = value_1069
                                                        _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_1069)
                                                    with _roots.heap.statement_context:
                                                        value_1071 = local_t2p_l96_15cb31a92e_1069
                                                        value_1072 = _Cell(value_1071)
                                                        _stmt_stack[-1].append(value_1072)
                                                        value_1073 = "joinValues"
                                                        value_1074 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1073,))
                                                        _stmt_stack[-1].append(value_1074)
                                                        value_1075 = _Cell(value_1074)
                                                        _stmt_stack[-1].append(value_1075)
                                                        value_1076 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1072, value_1075)
                                                        _stmt_stack[-1].append(value_1076)
                                                        local_t2p_l97_710aa6b62f_1076 = value_1076
                                                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_1076)
                                                    with _roots.heap.statement_context:
                                                        value_1078 = local_t2p_l96_15cb31a92e_1069
                                                        value_1079 = _Cell(value_1078)
                                                        _stmt_stack[-1].append(value_1079)
                                                        value_1080 = local_t2p_l97_710aa6b62f_1076
                                                        value_1081 = _Cell(value_1080)
                                                        _stmt_stack[-1].append(value_1081)
                                                        value_1082 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1079, value_1081)
                                                        _stmt_stack[-1].append(value_1082)
                                                        local_t2p_l98_fb80d8a83a_1082 = value_1082
                                                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_1082)
                                                    value_1084 = local_t2p_l98_fb80d8a83a_1082
                                                    value_1085 = _Cell(value_1084)
                                                    _stmt_stack[-1].append(value_1085)
                                                    value_1086 = local_t2p_l96_15cb31a92e_1069
                                                    value_1087 = _Cell(value_1086)
                                                    _stmt_stack[-1].append(value_1087)
                                                    value_1088 = local_t2p_l97_710aa6b62f_1076
                                                    value_1089 = _Cell(value_1088)
                                                    _stmt_stack[-1].append(value_1089)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1090 = local_t2p_l49_dfa465f779_6.get()
                                                            _stmt_stack[-1].append(value_1090)
                                                            value_1091 = _Cell(value_1090)
                                                            _stmt_stack[-1].append(value_1091)
                                                            value_1092 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_1092)
                                                            value_1093 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1091, value_1092)
                                                            _stmt_stack[-1].append(value_1093)
                                                            value_1094 = _Cell(value_1093)
                                                            _stmt_stack[-1].append(value_1094)
                                                            value_1095 = ", "
                                                            value_1096 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1095,))
                                                            _stmt_stack[-1].append(value_1096)
                                                            value_1097 = _Cell(value_1096)
                                                            _stmt_stack[-1].append(value_1097)
                                                            value_1098 = _roots.keep(_Vector([value_1094, value_1097], 2))
                                                            local_t2p_l99_92f082e013_1098 = _roots.bind(_Cell(value_1098))
                                                        value_1100 = _roots.keep(local_t2p_l99_92f082e013_1098)
                                                        value_1101 = value_1100
                                                    value_1102 = _Cell(value_1101)
                                                    _stmt_stack[-1].append(value_1102)
                                                    value_1103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1085, value_1087, value_1089, value_1102)
                                                    _stmt_stack[-1].append(value_1103)
                                                    value_1104 = value_1103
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
                                                value_1113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1066, value_1112)
                                                _stmt_stack[-1].append(value_1113)
                                                value_1114 = _Cell(value_1113)
                                                _stmt_stack[-1].append(value_1114)
                                                value_1115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1063, value_1114)
                                                _stmt_stack[-1].append(value_1115)
                                                raise _Return(value_1115)
                                        value_1033()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1116 = local_t2p_l51_495981ac44_12
                                    value_1117 = value_1116 <= 7
                                    if value_1117:
                                        def value_1118():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1119 = "Invalid key in "
                                                value_1120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1119,))
                                                _stmt_stack[-1].append(value_1120)
                                                value_1121 = _Cell(value_1120)
                                                _stmt_stack[-1].append(value_1121)
                                                value_1122 = local_t2p_l49_dfa465f779_6.get()
                                                _stmt_stack[-1].append(value_1122)
                                                value_1123 = _Cell(value_1122)
                                                _stmt_stack[-1].append(value_1123)
                                                value_1124 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1124)
                                                value_1125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1123, value_1124)
                                                _stmt_stack[-1].append(value_1125)
                                                value_1126 = _Cell(value_1125)
                                                _stmt_stack[-1].append(value_1126)
                                                value_1127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1126)
                                                _stmt_stack[-1].append(value_1127)
                                                value_1128 = _Cell(value_1127)
                                                _stmt_stack[-1].append(value_1128)
                                                value_1129 = ""
                                                value_1130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1129,))
                                                _stmt_stack[-1].append(value_1130)
                                                value_1131 = _Cell(value_1130)
                                                _stmt_stack[-1].append(value_1131)
                                                value_1132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1128, value_1131)
                                                _stmt_stack[-1].append(value_1132)
                                                value_1133 = _Cell(value_1132)
                                                _stmt_stack[-1].append(value_1133)
                                                value_1134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1121, value_1133)
                                                _stmt_stack[-1].append(value_1134)
                                                raise _Return(value_1134)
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
                                        value_1118()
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
                                    value_1135 = local_t2p_l51_495981ac44_12
                                    value_1136 = value_1135 <= 8
                                    if value_1136:
                                        def value_1137():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1138 = local_t2p_l49_dfa465f779_6.get()
                                                        _stmt_stack[-1].append(value_1138)
                                                        value_1139 = _Cell(value_1138)
                                                        _stmt_stack[-1].append(value_1139)
                                                        value_1140 = _Cell("options")
                                                        _stmt_stack[-1].append(value_1140)
                                                        value_1141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1139, value_1140)
                                                        _stmt_stack[-1].append(value_1141)
                                                        local_t2p_l100_b145b592de_1141 = _roots.bind(_Cell(value_1141))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_1143 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_1143:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_1144 = local_t2p_l100_b145b592de_1141.get()
                                                                    _stmt_stack[-1].append(value_1144)
                                                                    value_1145 = _Cell(value_1144)
                                                                    _stmt_stack[-1].append(value_1145)
                                                                    value_1146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1145)
                                                                    if value_1146:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1147 = _Cell("Array")
                                                                                    _stmt_stack[-1].append(value_1147)
                                                                                    value_1148 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_1148)
                                                                                    value_1149 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1147, value_1148)
                                                                                    _stmt_stack[-1].append(value_1149)
                                                                                    local_t2p_l101_11840e347f_1149 = value_1149
                                                                                    _roots.scopes[-1].append(local_t2p_l101_11840e347f_1149)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1151 = local_t2p_l101_11840e347f_1149
                                                                                    value_1152 = _Cell(value_1151)
                                                                                    _stmt_stack[-1].append(value_1152)
                                                                                    value_1153 = "isArray"
                                                                                    value_1154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1153,))
                                                                                    _stmt_stack[-1].append(value_1154)
                                                                                    value_1155 = _Cell(value_1154)
                                                                                    _stmt_stack[-1].append(value_1155)
                                                                                    value_1156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1152, value_1155)
                                                                                    _stmt_stack[-1].append(value_1156)
                                                                                    local_t2p_l102_cfdbf1cea5_1156 = value_1156
                                                                                    _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_1156)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1158 = local_t2p_l101_11840e347f_1149
                                                                                    value_1159 = _Cell(value_1158)
                                                                                    _stmt_stack[-1].append(value_1159)
                                                                                    value_1160 = local_t2p_l102_cfdbf1cea5_1156
                                                                                    value_1161 = _Cell(value_1160)
                                                                                    _stmt_stack[-1].append(value_1161)
                                                                                    value_1162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1159, value_1161)
                                                                                    _stmt_stack[-1].append(value_1162)
                                                                                    local_t2p_l103_c6600a5705_1162 = value_1162
                                                                                    _roots.scopes[-1].append(local_t2p_l103_c6600a5705_1162)
                                                                                value_1164 = local_t2p_l103_c6600a5705_1162
                                                                                value_1165 = _Cell(value_1164)
                                                                                _stmt_stack[-1].append(value_1165)
                                                                                value_1166 = local_t2p_l101_11840e347f_1149
                                                                                value_1167 = _Cell(value_1166)
                                                                                _stmt_stack[-1].append(value_1167)
                                                                                value_1168 = local_t2p_l102_cfdbf1cea5_1156
                                                                                value_1169 = _Cell(value_1168)
                                                                                _stmt_stack[-1].append(value_1169)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1170 = local_t2p_l49_dfa465f779_6.get()
                                                                                        _stmt_stack[-1].append(value_1170)
                                                                                        value_1171 = _Cell(value_1170)
                                                                                        _stmt_stack[-1].append(value_1171)
                                                                                        value_1172 = _Cell("options")
                                                                                        _stmt_stack[-1].append(value_1172)
                                                                                        value_1173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1171, value_1172)
                                                                                        _stmt_stack[-1].append(value_1173)
                                                                                        value_1174 = _Cell(value_1173)
                                                                                        _stmt_stack[-1].append(value_1174)
                                                                                        value_1175 = _roots.keep(_Vector([value_1174], 1))
                                                                                        local_t2p_l104_7e36effbcb_1175 = _roots.bind(_Cell(value_1175))
                                                                                    value_1177 = _roots.keep(local_t2p_l104_7e36effbcb_1175)
                                                                                    value_1178 = value_1177
                                                                                value_1179 = _Cell(value_1178)
                                                                                _stmt_stack[-1].append(value_1179)
                                                                                value_1180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1165, value_1167, value_1169, value_1179)
                                                                                _stmt_stack[-1].append(value_1180)
                                                                                value_1181 = value_1180
                                                                            local_t2p_l100_b145b592de_1141.value = value_1181
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_1182 = local_t2p_l100_b145b592de_1141.get()
                                                                    _stmt_stack[-1].append(value_1182)
                                                                    value_1183 = _Cell(value_1182)
                                                                    _stmt_stack[-1].append(value_1183)
                                                                    value_1184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1183)
                                                                    if value_1184:
                                                                        with _roots.heap.statement_context:
                                                                            value_1185 = local_t2p_l49_dfa465f779_6.get()
                                                                            _stmt_stack[-1].append(value_1185)
                                                                            value_1186 = _Cell(value_1185)
                                                                            _stmt_stack[-1].append(value_1186)
                                                                            value_1187 = _Cell("options")
                                                                            _stmt_stack[-1].append(value_1187)
                                                                            value_1188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1186, value_1187)
                                                                            _stmt_stack[-1].append(value_1188)
                                                                            value_1189 = _Cell(value_1188)
                                                                            _stmt_stack[-1].append(value_1189)
                                                                            value_1190 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_1190)
                                                                            value_1191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1189, value_1190)
                                                                            _stmt_stack[-1].append(value_1191)
                                                                            value_1192 = _Cell(value_1191)
                                                                            _stmt_stack[-1].append(value_1192)
                                                                            value_1193 = 0.0
                                                                            value_1194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1193,))
                                                                            _stmt_stack[-1].append(value_1194)
                                                                            value_1195 = _Cell(value_1194)
                                                                            _stmt_stack[-1].append(value_1195)
                                                                            value_1196 = _Cell("Gt")
                                                                            _stmt_stack[-1].append(value_1196)
                                                                            value_1197 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1192, value_1195, value_1196)
                                                                            value_1198 = value_1197
                                                                            value_1199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1198,))
                                                                            _stmt_stack[-1].append(value_1199)
                                                                            local_t2p_l100_b145b592de_1141.value = value_1199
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
                                                    value_1200 = local_t2p_l100_b145b592de_1141.get()
                                                    _stmt_stack[-1].append(value_1200)
                                                    value_1201 = value_1200
                                                value_1202 = _Cell(value_1201)
                                                _stmt_stack[-1].append(value_1202)
                                                value_1203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1202)
                                                if value_1203:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1204 = _Cell("opts")
                                                            _stmt_stack[-1].append(value_1204)
                                                            value_1205 = _Cell(False)
                                                            _stmt_stack[-1].append(value_1205)
                                                            value_1206 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1204, value_1205)
                                                            _stmt_stack[-1].append(value_1206)
                                                            local_t2p_l105_94afa48e74_1206 = value_1206
                                                            _roots.scopes[-1].append(local_t2p_l105_94afa48e74_1206)
                                                        with _roots.heap.statement_context:
                                                            value_1208 = local_t2p_l105_94afa48e74_1206
                                                            value_1209 = _Cell(value_1208)
                                                            _stmt_stack[-1].append(value_1209)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1210 = local_t2p_l49_dfa465f779_6.get()
                                                                            _stmt_stack[-1].append(value_1210)
                                                                            value_1211 = _Cell(value_1210)
                                                                            _stmt_stack[-1].append(value_1211)
                                                                            value_1212 = _Cell("options")
                                                                            _stmt_stack[-1].append(value_1212)
                                                                            value_1213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1211, value_1212)
                                                                            _stmt_stack[-1].append(value_1213)
                                                                            local_t2p_l106_ce297db04e_1213 = value_1213
                                                                            _roots.scopes[-1].append(local_t2p_l106_ce297db04e_1213)
                                                                        with _roots.heap.statement_context:
                                                                            value_1215 = local_t2p_l106_ce297db04e_1213
                                                                            value_1216 = _Cell(value_1215)
                                                                            _stmt_stack[-1].append(value_1216)
                                                                            value_1217 = "map"
                                                                            value_1218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1217,))
                                                                            _stmt_stack[-1].append(value_1218)
                                                                            value_1219 = _Cell(value_1218)
                                                                            _stmt_stack[-1].append(value_1219)
                                                                            value_1220 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1216, value_1219)
                                                                            _stmt_stack[-1].append(value_1220)
                                                                            local_t2p_l107_4e12ac27c8_1220 = value_1220
                                                                            _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_1220)
                                                                        with _roots.heap.statement_context:
                                                                            value_1222 = local_t2p_l106_ce297db04e_1213
                                                                            value_1223 = _Cell(value_1222)
                                                                            _stmt_stack[-1].append(value_1223)
                                                                            value_1224 = local_t2p_l107_4e12ac27c8_1220
                                                                            value_1225 = _Cell(value_1224)
                                                                            _stmt_stack[-1].append(value_1225)
                                                                            value_1226 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1223, value_1225)
                                                                            _stmt_stack[-1].append(value_1226)
                                                                            local_t2p_l108_d9cd7b3475_1226 = value_1226
                                                                            _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_1226)
                                                                        value_1228 = local_t2p_l108_d9cd7b3475_1226
                                                                        value_1229 = _Cell(value_1228)
                                                                        _stmt_stack[-1].append(value_1229)
                                                                        value_1230 = local_t2p_l106_ce297db04e_1213
                                                                        value_1231 = _Cell(value_1230)
                                                                        _stmt_stack[-1].append(value_1231)
                                                                        value_1232 = local_t2p_l107_4e12ac27c8_1220
                                                                        value_1233 = _Cell(value_1232)
                                                                        _stmt_stack[-1].append(value_1233)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1234 = _Cell("")
                                                                                _stmt_stack[-1].append(value_1234)
                                                                                value_1235 = _Cell(1.0)
                                                                                _stmt_stack[-1].append(value_1235)
                                                                                value_1236 = _Cell("(o) => `'${o}'`")
                                                                                _stmt_stack[-1].append(value_1236)
                                                                                value_1237 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_1237)
                                                                                value_1238 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_1238)
                                                                                def value_1239():
                                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                                        return fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                    def clone():
                                                                                        return value_1239()
                                                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_0313cb121a), (state, ))
                                                                                value_1240 = _roots.keep(value_1239())
                                                                                value_1241 = _Cell(value_1240)
                                                                                _stmt_stack[-1].append(value_1241)
                                                                                value_1242 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1234, value_1235, value_1236, value_1237, value_1238, value_1241)
                                                                                _stmt_stack[-1].append(value_1242)
                                                                                value_1243 = _Cell(value_1242)
                                                                                _stmt_stack[-1].append(value_1243)
                                                                                value_1244 = _roots.keep(_Vector([value_1243], 1))
                                                                                local_t2p_l109_9cb708f1bd_1244 = _roots.bind(_Cell(value_1244))
                                                                            value_1246 = _roots.keep(local_t2p_l109_9cb708f1bd_1244)
                                                                            value_1247 = value_1246
                                                                        value_1248 = _Cell(value_1247)
                                                                        _stmt_stack[-1].append(value_1248)
                                                                        value_1249 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1229, value_1231, value_1233, value_1248)
                                                                        _stmt_stack[-1].append(value_1249)
                                                                        value_1250 = value_1249
                                                                    local_t2p_l110_ea352cdc7a_1250 = value_1250
                                                                    _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_1250)
                                                                with _roots.heap.statement_context:
                                                                    value_1252 = local_t2p_l110_ea352cdc7a_1250
                                                                    value_1253 = _Cell(value_1252)
                                                                    _stmt_stack[-1].append(value_1253)
                                                                    value_1254 = "join"
                                                                    value_1255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1254,))
                                                                    _stmt_stack[-1].append(value_1255)
                                                                    value_1256 = _Cell(value_1255)
                                                                    _stmt_stack[-1].append(value_1256)
                                                                    value_1257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1253, value_1256)
                                                                    _stmt_stack[-1].append(value_1257)
                                                                    local_t2p_l111_90fcc95819_1257 = value_1257
                                                                    _roots.scopes[-1].append(local_t2p_l111_90fcc95819_1257)
                                                                with _roots.heap.statement_context:
                                                                    value_1259 = local_t2p_l110_ea352cdc7a_1250
                                                                    value_1260 = _Cell(value_1259)
                                                                    _stmt_stack[-1].append(value_1260)
                                                                    value_1261 = local_t2p_l111_90fcc95819_1257
                                                                    value_1262 = _Cell(value_1261)
                                                                    _stmt_stack[-1].append(value_1262)
                                                                    value_1263 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1260, value_1262)
                                                                    _stmt_stack[-1].append(value_1263)
                                                                    local_t2p_l112_d2555c70f0_1263 = value_1263
                                                                    _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_1263)
                                                                value_1265 = local_t2p_l112_d2555c70f0_1263
                                                                value_1266 = _Cell(value_1265)
                                                                _stmt_stack[-1].append(value_1266)
                                                                value_1267 = local_t2p_l110_ea352cdc7a_1250
                                                                value_1268 = _Cell(value_1267)
                                                                _stmt_stack[-1].append(value_1268)
                                                                value_1269 = local_t2p_l111_90fcc95819_1257
                                                                value_1270 = _Cell(value_1269)
                                                                _stmt_stack[-1].append(value_1270)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1271 = " | "
                                                                        value_1272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1271,))
                                                                        value_1273 = _Cell(value_1272)
                                                                        value_1274 = _Vector([value_1273], 1)
                                                                        local_t2p_l113_2af19f2002_1274 = _roots.bind(_Cell(value_1274))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_1276 = _roots.keep(local_t2p_l113_2af19f2002_1274)
                                                                    value_1277 = value_1276
                                                                value_1278 = _Cell(value_1277)
                                                                _stmt_stack[-1].append(value_1278)
                                                                value_1279 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1266, value_1268, value_1270, value_1278)
                                                                _stmt_stack[-1].append(value_1279)
                                                                value_1280 = value_1279
                                                            value_1281 = _Cell(value_1280)
                                                            _stmt_stack[-1].append(value_1281)
                                                            value_1282 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1209, value_1281)
                                                        with _roots.heap.statement_context:
                                                            value_1283 = "Invalid discriminator value. Expected "
                                                            value_1284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1283,))
                                                            _stmt_stack[-1].append(value_1284)
                                                            value_1285 = _Cell(value_1284)
                                                            _stmt_stack[-1].append(value_1285)
                                                            value_1286 = local_t2p_l105_94afa48e74_1206
                                                            value_1287 = _Cell(value_1286)
                                                            _stmt_stack[-1].append(value_1287)
                                                            value_1288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1287)
                                                            _stmt_stack[-1].append(value_1288)
                                                            value_1289 = _Cell(value_1288)
                                                            _stmt_stack[-1].append(value_1289)
                                                            value_1290 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1289)
                                                            _stmt_stack[-1].append(value_1290)
                                                            value_1291 = _Cell(value_1290)
                                                            _stmt_stack[-1].append(value_1291)
                                                            value_1292 = ""
                                                            value_1293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1292,))
                                                            _stmt_stack[-1].append(value_1293)
                                                            value_1294 = _Cell(value_1293)
                                                            _stmt_stack[-1].append(value_1294)
                                                            value_1295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1291, value_1294)
                                                            _stmt_stack[-1].append(value_1295)
                                                            value_1296 = _Cell(value_1295)
                                                            _stmt_stack[-1].append(value_1296)
                                                            value_1297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1285, value_1296)
                                                            _stmt_stack[-1].append(value_1297)
                                                            raise _Return(value_1297)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_1298 = local_t2p_l49_dfa465f779_6.get()
                                                _stmt_stack[-1].append(value_1298)
                                                value_1299 = _Cell(value_1298)
                                                _stmt_stack[-1].append(value_1299)
                                                value_1300 = _Cell("inclusive")
                                                _stmt_stack[-1].append(value_1300)
                                                value_1301 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1299, value_1300)
                                                _stmt_stack[-1].append(value_1301)
                                                value_1302 = _Cell(value_1301)
                                                _stmt_stack[-1].append(value_1302)
                                                value_1303 = False
                                                value_1304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1303,))
                                                _stmt_stack[-1].append(value_1304)
                                                value_1305 = _Cell(value_1304)
                                                _stmt_stack[-1].append(value_1305)
                                                value_1306 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1302, value_1305)
                                                value_1307 = value_1306
                                                value_1308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1307,))
                                                _stmt_stack[-1].append(value_1308)
                                                value_1309 = _Cell(value_1308)
                                                _stmt_stack[-1].append(value_1309)
                                                value_1310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1309)
                                                if value_1310:
                                                    with _roots.heap.statement_context:
                                                        value_1311 = "Invalid input: more than one option matched"
                                                        value_1312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1311,))
                                                        _stmt_stack[-1].append(value_1312)
                                                        raise _Return(value_1312)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_1313 = "Invalid input"
                                                value_1314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1313,))
                                                _stmt_stack[-1].append(value_1314)
                                                raise _Return(value_1314)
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
                                        value_1137()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1315 = local_t2p_l51_495981ac44_12
                                    value_1316 = value_1315 <= 9
                                    if value_1316:
                                        def value_1317():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1318 = "Invalid value in "
                                                value_1319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1318,))
                                                _stmt_stack[-1].append(value_1319)
                                                value_1320 = _Cell(value_1319)
                                                _stmt_stack[-1].append(value_1320)
                                                value_1321 = local_t2p_l49_dfa465f779_6.get()
                                                _stmt_stack[-1].append(value_1321)
                                                value_1322 = _Cell(value_1321)
                                                _stmt_stack[-1].append(value_1322)
                                                value_1323 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1323)
                                                value_1324 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1322, value_1323)
                                                _stmt_stack[-1].append(value_1324)
                                                value_1325 = _Cell(value_1324)
                                                _stmt_stack[-1].append(value_1325)
                                                value_1326 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1325)
                                                _stmt_stack[-1].append(value_1326)
                                                value_1327 = _Cell(value_1326)
                                                _stmt_stack[-1].append(value_1327)
                                                value_1328 = ""
                                                value_1329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1328,))
                                                _stmt_stack[-1].append(value_1329)
                                                value_1330 = _Cell(value_1329)
                                                _stmt_stack[-1].append(value_1330)
                                                value_1331 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1327, value_1330)
                                                _stmt_stack[-1].append(value_1331)
                                                value_1332 = _Cell(value_1331)
                                                _stmt_stack[-1].append(value_1332)
                                                value_1333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1320, value_1332)
                                                _stmt_stack[-1].append(value_1333)
                                                raise _Return(value_1333)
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
                                        value_1317()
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
                                    value_1334 = local_t2p_l51_495981ac44_12
                                    value_1335 = value_1334 <= 10
                                    if value_1335:
                                        def value_1336():
                                            nonlocal local_t2p_l51_495981ac44_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1337 = "Invalid input"
                                                value_1338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1337,))
                                                _stmt_stack[-1].append(value_1338)
                                                raise _Return(value_1338)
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
                                        value_1336()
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
                                if value_15.type_key == "_exception_4daf2451857d6c":
                                    with _roots.heap.scope_context:
                                        local_t2p_l114_c1b047f1d0_1338 = _roots.bind(_Cell(value_15.value))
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
                value_1340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1340)
                raise _Return(value_1340)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e = False
def fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2, local_t2p_l118_0f6ac37989_3, local_t2p_l119_ee62bc8e3f_4, local_t2p_l120_83e9545801_5, local_t2p_l121_e79894b9e9_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e = True
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2, local_t2p_l118_0f6ac37989_3, local_t2p_l119_ee62bc8e3f_4, local_t2p_l120_83e9545801_5, local_t2p_l121_e79894b9e9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l116_1b5eaeac14_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l117_eddef7ff3e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l121_e79894b9e9_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l118_0f6ac37989_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l119_ee62bc8e3f_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l121_e79894b9e9_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_7463b4d1bc(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9af9773b33 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9af9773b33(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9af9773b33"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9af9773b33, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9af9773b33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9af9773b33 = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2,)) as _roots:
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
                local_t2p_l125_dfc203f750_6 = value_6
                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_6)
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
                value_8 = local_t2p_l125_dfc203f750_6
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
                value_13 = _Cell("getTypeName")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l126_a538c967b7_15 = value_15
                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_15)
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
                value_17 = local_t2p_l126_a538c967b7_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_20)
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
                value_22 = _Cell("Sizable")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l127_ca7e0756c7_24 = value_24
                _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_24)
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
                value_26 = _Cell("FormatDictionary")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l128_3a025aedb1_28 = value_28
                _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_28)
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
                value_30 = _Cell("TypeDictionary")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l129_56603719a4_32 = value_32
                _roots.scopes[-1].append(local_t2p_l129_56603719a4_32)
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
                value_34 = local_t2p_l125_dfc203f750_6
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("getSizing")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(1.0)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l127_ca7e0756c7_24
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        return value_43(value_45)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_05af8f09bc), (state, capture0,))
                value_46 = _roots.keep(value_43(value_42))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_36, value_37, value_38, value_39, value_40, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_35, value_49)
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
                value_51 = local_t2p_l126_a538c967b7_15
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("getTypeName")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(2.0)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("function getTypeName(type, input) {\n        if (type === \"number\" && typeof input === \"number\" && !Number.isFinite(input)) {\n            return String(input);\n        }\n        return TypeDictionary[type] ?? type;\n    }")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l129_56603719a4_32
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_069ade0802(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        return value_60(value_62)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_069ade0802, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_069ade0802), (state, capture0,))
                value_63 = _roots.keep(value_60(value_59))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_53, value_54, value_55, value_56, value_57, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_52, value_66)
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
                value_68 = local_t2p_l127_ca7e0756c7_24
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l130_57da4bd172_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l130_57da4bd172_70)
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
                        value_72 = local_t2p_l130_57da4bd172_70
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("string")
                        _stmt_stack[-1].append(value_74)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_75 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_75)
                                local_t2p_l131_8161343142_75 = value_75
                                _roots.scopes[-1].append(local_t2p_l131_8161343142_75)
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
                                value_77 = local_t2p_l131_8161343142_75
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("unit")
                                _stmt_stack[-1].append(value_79)
                                value_80 = "characters"
                                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_78, value_79, value_82)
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
                                value_84 = local_t2p_l131_8161343142_75
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell("verb")
                                _stmt_stack[-1].append(value_86)
                                value_87 = "to have"
                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_85, value_86, value_89)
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
                            value_91 = local_t2p_l131_8161343142_75
                            value_92 = value_91
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_73, value_74, value_93)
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
                        value_95 = local_t2p_l130_57da4bd172_70
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("file")
                        _stmt_stack[-1].append(value_97)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_98)
                                local_t2p_l132_5f21fb8a24_98 = value_98
                                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_98)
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
                                value_100 = local_t2p_l132_5f21fb8a24_98
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell("unit")
                                _stmt_stack[-1].append(value_102)
                                value_103 = "bytes"
                                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_101, value_102, value_105)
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
                                value_107 = local_t2p_l132_5f21fb8a24_98
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("verb")
                                _stmt_stack[-1].append(value_109)
                                value_110 = "to have"
                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_108, value_109, value_112)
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
                            value_114 = local_t2p_l132_5f21fb8a24_98
                            value_115 = value_114
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_116)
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
                        value_118 = local_t2p_l130_57da4bd172_70
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("array")
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_121 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_121)
                                local_t2p_l133_93c8fd8dd5_121 = value_121
                                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_121)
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
                                value_123 = local_t2p_l133_93c8fd8dd5_121
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell("unit")
                                _stmt_stack[-1].append(value_125)
                                value_126 = "items"
                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_124, value_125, value_128)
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
                                value_130 = local_t2p_l133_93c8fd8dd5_121
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell("verb")
                                _stmt_stack[-1].append(value_132)
                                value_133 = "to have"
                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_131, value_132, value_135)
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
                            value_137 = local_t2p_l133_93c8fd8dd5_121
                            value_138 = value_137
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_119, value_120, value_139)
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
                        value_141 = local_t2p_l130_57da4bd172_70
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell("set")
                        _stmt_stack[-1].append(value_143)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_144 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_144)
                                local_t2p_l134_a802cd0be7_144 = value_144
                                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_144)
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
                                value_146 = local_t2p_l134_a802cd0be7_144
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("unit")
                                _stmt_stack[-1].append(value_148)
                                value_149 = "items"
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_147, value_148, value_151)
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
                                value_153 = local_t2p_l134_a802cd0be7_144
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell("verb")
                                _stmt_stack[-1].append(value_155)
                                value_156 = "to have"
                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_154, value_155, value_158)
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
                            value_160 = local_t2p_l134_a802cd0be7_144
                            value_161 = value_160
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_142, value_143, value_162)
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
                        value_164 = local_t2p_l130_57da4bd172_70
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("map")
                        _stmt_stack[-1].append(value_166)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_167)
                                local_t2p_l135_096085a258_167 = value_167
                                _roots.scopes[-1].append(local_t2p_l135_096085a258_167)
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
                                value_169 = local_t2p_l135_096085a258_167
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell("unit")
                                _stmt_stack[-1].append(value_171)
                                value_172 = "entries"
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
                                value_176 = local_t2p_l135_096085a258_167
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell("verb")
                                _stmt_stack[-1].append(value_178)
                                value_179 = "to have"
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
                            value_183 = local_t2p_l135_096085a258_167
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_165, value_166, value_185)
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
                    value_187 = local_t2p_l130_57da4bd172_70
                    value_188 = value_187
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_189)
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
                value_191 = local_t2p_l128_3a025aedb1_28
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_193 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_193)
                        local_t2p_l136_ae846fa7aa_193 = value_193
                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_193)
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
                        value_195 = local_t2p_l136_ae846fa7aa_193
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("regex")
                        _stmt_stack[-1].append(value_197)
                        value_198 = "input"
                        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_196, value_197, value_200)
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
                        value_202 = local_t2p_l136_ae846fa7aa_193
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell("email")
                        _stmt_stack[-1].append(value_204)
                        value_205 = "email address"
                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_203, value_204, value_207)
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
                        value_209 = local_t2p_l136_ae846fa7aa_193
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell("url")
                        _stmt_stack[-1].append(value_211)
                        value_212 = "URL"
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_210, value_211, value_214)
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
                        value_216 = local_t2p_l136_ae846fa7aa_193
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell("emoji")
                        _stmt_stack[-1].append(value_218)
                        value_219 = "emoji"
                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_217, value_218, value_221)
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
                        value_223 = local_t2p_l136_ae846fa7aa_193
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell("uuid")
                        _stmt_stack[-1].append(value_225)
                        value_226 = "UUID"
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_224, value_225, value_228)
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
                        value_230 = local_t2p_l136_ae846fa7aa_193
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_232)
                        value_233 = "UUIDv4"
                        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_231, value_232, value_235)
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
                        value_237 = local_t2p_l136_ae846fa7aa_193
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_239)
                        value_240 = "UUIDv6"
                        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_238, value_239, value_242)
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
                        value_244 = local_t2p_l136_ae846fa7aa_193
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_246)
                        value_247 = "nanoid"
                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_245, value_246, value_249)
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
                        value_251 = local_t2p_l136_ae846fa7aa_193
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell("guid")
                        _stmt_stack[-1].append(value_253)
                        value_254 = "GUID"
                        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_252, value_253, value_256)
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
                        value_258 = local_t2p_l136_ae846fa7aa_193
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell("cuid")
                        _stmt_stack[-1].append(value_260)
                        value_261 = "cuid"
                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_259, value_260, value_263)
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
                        value_265 = local_t2p_l136_ae846fa7aa_193
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_267)
                        value_268 = "cuid2"
                        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_266, value_267, value_270)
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
                        value_272 = local_t2p_l136_ae846fa7aa_193
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell("ulid")
                        _stmt_stack[-1].append(value_274)
                        value_275 = "ULID"
                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_273, value_274, value_277)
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
                        value_279 = local_t2p_l136_ae846fa7aa_193
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell("xid")
                        _stmt_stack[-1].append(value_281)
                        value_282 = "XID"
                        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_280, value_281, value_284)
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
                        value_286 = local_t2p_l136_ae846fa7aa_193
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_288)
                        value_289 = "KSUID"
                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_287, value_288, value_291)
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
                        value_293 = local_t2p_l136_ae846fa7aa_193
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell("datetime")
                        _stmt_stack[-1].append(value_295)
                        value_296 = "ISO datetime"
                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_294, value_295, value_298)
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
                        value_300 = local_t2p_l136_ae846fa7aa_193
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell("date")
                        _stmt_stack[-1].append(value_302)
                        value_303 = "ISO date"
                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_301, value_302, value_305)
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
                        value_307 = local_t2p_l136_ae846fa7aa_193
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell("time")
                        _stmt_stack[-1].append(value_309)
                        value_310 = "ISO time"
                        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_308, value_309, value_312)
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
                        value_314 = local_t2p_l136_ae846fa7aa_193
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell("duration")
                        _stmt_stack[-1].append(value_316)
                        value_317 = "ISO duration"
                        value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_317,))
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_315, value_316, value_319)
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
                        value_321 = local_t2p_l136_ae846fa7aa_193
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_323)
                        value_324 = "IPv4 address"
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_322, value_323, value_326)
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
                        value_328 = local_t2p_l136_ae846fa7aa_193
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_330)
                        value_331 = "IPv6 address"
                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
                        _stmt_stack[-1].append(value_332)
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_329, value_330, value_333)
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
                        value_335 = local_t2p_l136_ae846fa7aa_193
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell("mac")
                        _stmt_stack[-1].append(value_337)
                        value_338 = "MAC address"
                        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_338,))
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_336, value_337, value_340)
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
                        value_342 = local_t2p_l136_ae846fa7aa_193
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_344)
                        value_345 = "IPv4 range"
                        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_343, value_344, value_347)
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
                        value_349 = local_t2p_l136_ae846fa7aa_193
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_351)
                        value_352 = "IPv6 range"
                        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_352,))
                        _stmt_stack[-1].append(value_353)
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_350, value_351, value_354)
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
                        value_356 = local_t2p_l136_ae846fa7aa_193
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell("base64")
                        _stmt_stack[-1].append(value_358)
                        value_359 = "base64-encoded string"
                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell(value_360)
                        _stmt_stack[-1].append(value_361)
                        value_362 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_357, value_358, value_361)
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
                        value_363 = local_t2p_l136_ae846fa7aa_193
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell("base64url")
                        _stmt_stack[-1].append(value_365)
                        value_366 = "base64url-encoded string"
                        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_366,))
                        _stmt_stack[-1].append(value_367)
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_364, value_365, value_368)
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
                        value_370 = local_t2p_l136_ae846fa7aa_193
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell("json_string")
                        _stmt_stack[-1].append(value_372)
                        value_373 = "JSON string"
                        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_371, value_372, value_375)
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
                        value_377 = local_t2p_l136_ae846fa7aa_193
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell("e164")
                        _stmt_stack[-1].append(value_379)
                        value_380 = "E.164 number"
                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_380,))
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell(value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_378, value_379, value_382)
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
                        value_384 = local_t2p_l136_ae846fa7aa_193
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_386)
                        value_387 = "currency code"
                        value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_385, value_386, value_389)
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
                        value_391 = local_t2p_l136_ae846fa7aa_193
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_393)
                        value_394 = "credit card number"
                        value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                        _stmt_stack[-1].append(value_395)
                        value_396 = _Cell(value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_392, value_393, value_396)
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
                        value_398 = local_t2p_l136_ae846fa7aa_193
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell("iban")
                        _stmt_stack[-1].append(value_400)
                        value_401 = "IBAN"
                        value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_401,))
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_399, value_400, value_403)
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
                        value_405 = local_t2p_l136_ae846fa7aa_193
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = _Cell("jwt")
                        _stmt_stack[-1].append(value_407)
                        value_408 = "JWT"
                        value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_408,))
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell(value_409)
                        _stmt_stack[-1].append(value_410)
                        value_411 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_406, value_407, value_410)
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
                        value_412 = local_t2p_l136_ae846fa7aa_193
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_414)
                        value_415 = "input"
                        value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_415,))
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell(value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_413, value_414, value_417)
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
                    value_419 = local_t2p_l136_ae846fa7aa_193
                    value_420 = value_419
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_192, value_421)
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
                value_423 = local_t2p_l129_56603719a4_32
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_425 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_425)
                        local_t2p_l137_81d478ef98_425 = value_425
                        _roots.scopes[-1].append(local_t2p_l137_81d478ef98_425)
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
                        value_427 = local_t2p_l137_81d478ef98_425
                        value_428 = _Cell(value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell("nan")
                        _stmt_stack[-1].append(value_429)
                        value_430 = "NaN"
                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                        _stmt_stack[-1].append(value_431)
                        value_432 = _Cell(value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_428, value_429, value_432)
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
                    value_434 = local_t2p_l137_81d478ef98_425
                    value_435 = value_434
                value_436 = _Cell(value_435)
                _stmt_stack[-1].append(value_436)
                value_437 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_424, value_436)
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
                value_438 = _Cell("")
                _stmt_stack[-1].append(value_438)
                value_439 = _Cell(1.0)
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = getTypeName(issue.expected);\n                const receivedType = util.parsedType(issue.input);\n                const received = getTypeName(receivedType, issue.input);\n                return `Invalid input: expected ${expected}, received ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Invalid input: expected ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Invalid option: expected one of ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.exact ? \"exactly \" : issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Too big: expected ${issue.origin ?? \"value\"} to have ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"elements\"}`;\n                return `Too big: expected ${issue.origin ?? \"value\"} to be ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.exact ? \"exactly \" : issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Too small: expected ${issue.origin} to have ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Too small: expected ${issue.origin} to be ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Invalid string: must start with \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Invalid string: must end with \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Invalid string: must include \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Invalid string: must match pattern ${_issue.pattern}`;\n                return `Invalid ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Invalid number: must be a multiple of ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Unrecognized key${issue.keys.length > 1 ? \"s\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Invalid key in ${issue.origin}`;\n            case \"invalid_union\":\n                if (issue.options && Array.isArray(issue.options) && issue.options.length > 0) {\n                    const opts = issue.options.map((o) => `'${o}'`).join(\" | \");\n                    return `Invalid discriminator value. Expected ${opts}`;\n                }\n                if (issue.inclusive === false) {\n                    return \"Invalid input: more than one option matched\";\n                }\n                return \"Invalid input\";\n            case \"invalid_element\":\n                return `Invalid value in ${issue.origin}`;\n            default:\n                return `Invalid input`;\n        }\n    }")
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(False)
                _stmt_stack[-1].append(value_441)
                value_442 = _Cell(True)
                _stmt_stack[-1].append(value_442)
                value_443 = local_t2p_l125_dfc203f750_6
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = local_t2p_l128_3a025aedb1_28
                value_446 = _Cell(value_445)
                _stmt_stack[-1].append(value_446)
                value_447 = local_t2p_l126_a538c967b7_15
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                def value_449(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_450 = capture0.get()
                        value_451 = _Cell(value_450)
                        value_452 = capture1.get()
                        value_453 = _Cell(value_452)
                        value_454 = capture2.get()
                        value_455 = _Cell(value_454)
                        return value_449(value_451, value_453, value_455)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_aab91c5e7e), (state, capture0, capture1, capture2,))
                value_456 = _roots.keep(value_449(value_444, value_446, value_448))
                value_457 = _Cell(value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_438, value_439, value_440, value_441, value_442, value_457)
                _stmt_stack[-1].append(value_458)
                _roots.operands[0].append(value_458)
                return value_458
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
                value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_459)
                return value_459
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_c481874169(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c481874169"
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l141_870182163f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l139_5521bc3a57_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_9af9773b33(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_228689747c = False
def fn____npm_cache_packages_e149b34141797f1bdf_228689747c(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_228689747c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_228689747c, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_228689747c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_228689747c = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3,)) as _roots:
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
                        local_t2p_l146_e0c98ecf34_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_5)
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
                        value_7 = local_t2p_l146_e0c98ecf34_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_f3daf6effa.get()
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
                                local_t2p_l147_f90dc91665_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l147_f90dc91665_17)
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
                    value_27 = local_t2p_l146_e0c98ecf34_5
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

def fn____npm_cache_packages_e149b34141797f1bdf_00e00cd5c3(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00e00cd5c3"
    with state._heap.frame(state, (local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l151_9fc4f6207a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l148_6d4368a803_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l149_a3697c3e83_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l150_e87f8ce08f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_228689747c(state, value_6, value_8, value_10, value_12)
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

def fn____npm_cache_packages_e149b34141797f1bdf_6708ea0553(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6708ea0553"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_97b3ea9c5a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97b3ea9c5a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_24507fff86.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_89ed809192 = False
def fn____npm_cache_packages_e149b34141797f1bdf_89ed809192(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_89ed809192"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_89ed809192, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_89ed809192:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_89ed809192 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b38ee4b52e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7e1aad4c5f), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_036e3772fe), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_25bbbd2634(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_25bbbd2634, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_25bbbd2634), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5da7832a5e = False
def fn____npm_cache_packages_e149b34141797f1bdf_5da7832a5e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5da7832a5e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5da7832a5e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5da7832a5e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5da7832a5e = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8fc5e38009 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8fc5e38009(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8fc5e38009"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fc5e38009, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fc5e38009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fc5e38009 = True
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
                        return fn____npm_cache_packages_e149b34141797f1bdf_00e00cd5c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_00e00cd5c3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_00e00cd5c3), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_505a2bed61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_505a2bed61(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_505a2bed61"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_505a2bed61, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_505a2bed61:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_505a2bed61 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_2f6ddaecc1(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f6ddaecc1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_89ed809192(state)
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
