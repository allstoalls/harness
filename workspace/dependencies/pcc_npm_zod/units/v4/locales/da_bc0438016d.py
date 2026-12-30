# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_4165be185c(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f64615f6a73_s7432705f7377697463685f627265616b5f31363632"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_4165be185c._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_4165be185c(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6e024cb39f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: { unit: \"tegn\", verb: \"havde\" },\n        file: { unit: \"bytes\", verb: \"havde\" },\n        array: { unit: \"elementer\", verb: \"indeholdt\" },\n        set: { unit: \"elementer\", verb: \"indeholdt\" },\n        map: { unit: \"elementer\", verb: \"indeholdt\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"input\",\n        email: \"e-mailadresse\",\n        url: \"URL\",\n        emoji: \"emoji\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO dato- og klokkeslæt\",\n        date: \"ISO-dato\",\n        time: \"ISO-klokkeslæt\",\n        duration: \"ISO-varighed\",\n        ipv4: \"IPv4-adresse\",\n        ipv6: \"IPv6-adresse\",\n        mac: \"MAC-adresse\",\n        cidrv4: \"IPv4-spektrum\",\n        cidrv6: \"IPv6-spektrum\",\n        base64: \"base64-kodet streng\",\n        base64url: \"base64url-kodet streng\",\n        json_string: \"JSON-streng\",\n        e164: \"E.164-nummer\",\n        credit_card: \"kreditkortnummer\",\n        currency_code: \"valutakode\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"input\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        string: \"streng\",\n        number: \"tal\",\n        boolean: \"boolean\",\n        array: \"liste\",\n        object: \"objekt\",\n        set: \"sæt\",\n        file: \"fil\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Ugyldigt input: forventede instanceof ${issue.expected}, fik ${received}`;\n                }\n                return `Ugyldigt input: forventede ${expected}, fik ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Ugyldig værdi: forventede ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Ugyldigt valg: forventede en af følgende ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing)\n                    return `For stor: forventede ${origin ?? \"value\"} ${sizing.verb} ${adj} ${issue.maximum.toString()} ${sizing.unit ?? \"elementer\"}`;\n                return `For stor: forventede ${origin ?? \"value\"} havde ${adj} ${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing) {\n                    return `For lille: forventede ${origin} ${sizing.verb} ${adj} ${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `For lille: forventede ${origin} havde ${adj} ${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Ugyldig streng: skal starte med \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Ugyldig streng: skal ende med \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Ugyldig streng: skal indeholde \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Ugyldig streng: skal matche mønsteret ${_issue.pattern}`;\n                return `Ugyldig ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Ugyldigt tal: skal være deleligt med ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `${issue.keys.length > 1 ? \"Ukendte nøgler\" : \"Ukendt nøgle\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Ugyldig nøgle i ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Ugyldigt input: matcher ingen af de tilladte typer\";\n            case \"invalid_element\":\n                return `Ugyldig værdi i ${issue.origin}`;\n            default:\n                return `Ugyldigt input`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_a206ab97ab(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a206ab97ab, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a206ab97ab), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_386d9bfcdb = False
def fn____npm_cache_packages_e149b34141797f1bdf_386d9bfcdb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_386d9bfcdb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_386d9bfcdb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_386d9bfcdb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_386d9bfcdb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b = False
def fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_04d8fed2c5(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_04d8fed2c5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_04d8fed2c5), (state, ))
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

def fn____npm_cache_packages_e149b34141797f1bdf_9a491a8884(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a491a8884"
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b3a323e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7b3a323e6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7b3a323e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b3a323e6, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b3a323e6:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b3a323e6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_992f22e131 = False
def fn____npm_cache_packages_e149b34141797f1bdf_992f22e131(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_992f22e131"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_992f22e131, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_992f22e131:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_992f22e131 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_440258da37 = False
def fn____npm_cache_packages_e149b34141797f1bdf_440258da37(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_440258da37"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_440258da37, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_440258da37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_440258da37 = True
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
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_992f22e131(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a70b967ecc = False
def fn____npm_cache_packages_e149b34141797f1bdf_a70b967ecc(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a70b967ecc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a70b967ecc, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a70b967ecc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a70b967ecc = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l22_ac72df1520_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l23_70c7383ef8_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_11)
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
                        local_t2p_l24_80c640f929_12 = 11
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
                                    value_16 = local_t2p_l24_80c640f929_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l23_70c7383ef8_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 0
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
                                    value_24 = local_t2p_l24_80c640f929_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l23_70c7383ef8_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 1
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
                                    value_32 = local_t2p_l24_80c640f929_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l23_70c7383ef8_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 2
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
                                    value_40 = local_t2p_l24_80c640f929_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l23_70c7383ef8_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 3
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
                                    value_48 = local_t2p_l24_80c640f929_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l23_70c7383ef8_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 4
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
                                    value_56 = local_t2p_l24_80c640f929_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l23_70c7383ef8_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 5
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
                                    value_64 = local_t2p_l24_80c640f929_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l23_70c7383ef8_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 6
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
                                    value_72 = local_t2p_l24_80c640f929_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l23_70c7383ef8_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 7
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
                                    value_80 = local_t2p_l24_80c640f929_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l23_70c7383ef8_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 8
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
                                    value_88 = local_t2p_l24_80c640f929_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l23_70c7383ef8_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 9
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
                                    value_96 = local_t2p_l24_80c640f929_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 10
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
                                    value_99 = local_t2p_l24_80c640f929_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l25_e68f9c066f_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l26_3953cfda15_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l27_bbe1d21ecf_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l25_e68f9c066f_104
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_116 = local_t2p_l18_8601e4b9fd_2.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell(value_120)
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_119, value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                local_t2p_l28_fa5f01525c_125 = value_125
                                                                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_125)
                                                            value_127 = local_t2p_l28_fa5f01525c_125
                                                            value_128 = value_127.tag
                                                            value_129 = value_128 == 0
                                                            value_130 = value_129
                                                            if not value_129:
                                                                value_131 = local_t2p_l28_fa5f01525c_125
                                                                value_132 = value_131.tag
                                                                value_133 = value_132 == 1
                                                                value_130 = value_133
                                                            if value_130:
                                                                value_135 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_134 = value_138
                                                            else:
                                                                value_139 = local_t2p_l28_fa5f01525c_125
                                                                value_134 = value_139
                                                            value_140 = _roots.keep(value_134)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_141)
                                                    with _roots.heap.statement_context:
                                                        value_143 = local_t2p_l26_3953cfda15_108
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_145 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                local_t2p_l29_4c5d1997b2_147 = value_147
                                                                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_147)
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l29_4c5d1997b2_147
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = "parsedType"
                                                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_150, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                local_t2p_l30_f4b3324412_154 = value_154
                                                                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_154)
                                                            with _roots.heap.statement_context:
                                                                value_156 = local_t2p_l29_4c5d1997b2_147
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = local_t2p_l30_f4b3324412_154
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_157, value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                local_t2p_l31_c45a39a612_160 = value_160
                                                                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_160)
                                                            value_162 = local_t2p_l31_c45a39a612_160
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = local_t2p_l29_4c5d1997b2_147
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = local_t2p_l30_f4b3324412_154
                                                            value_167 = _Cell(value_166)
                                                            _stmt_stack[-1].append(value_167)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_168 = local_t2p_l22_ac72df1520_6.get()
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = _Cell(value_168)
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = _Cell("input")
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                                    _stmt_stack[-1].append(value_171)
                                                                    value_172 = _Cell(value_171)
                                                                    _stmt_stack[-1].append(value_172)
                                                                    value_173 = _roots.keep(_Vector([value_172], 1))
                                                                    local_t2p_l32_adacdc6612_173 = _roots.bind(_Cell(value_173))
                                                                value_175 = _roots.keep(local_t2p_l32_adacdc6612_173)
                                                                value_176 = value_175
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_163, value_165, value_167, value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = value_178
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l27_bbe1d21ecf_112
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l18_8601e4b9fd_2.get()
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = local_t2p_l26_3953cfda15_108
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_187, value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                local_t2p_l33_2273933e52_192 = value_192
                                                                _roots.scopes[-1].append(local_t2p_l33_2273933e52_192)
                                                            value_194 = local_t2p_l33_2273933e52_192
                                                            value_195 = value_194.tag
                                                            value_196 = value_195 == 0
                                                            value_197 = value_196
                                                            if not value_196:
                                                                value_198 = local_t2p_l33_2273933e52_192
                                                                value_199 = value_198.tag
                                                                value_200 = value_199 == 1
                                                                value_197 = value_200
                                                            if value_197:
                                                                value_202 = local_t2p_l26_3953cfda15_108
                                                                value_203 = _Cell(value_202)
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_201 = value_204
                                                            else:
                                                                value_205 = local_t2p_l33_2273933e52_192
                                                                value_201 = value_205
                                                            value_206 = _roots.keep(value_201)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_207)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_209 = _Cell("/^[A-Z]/")
                                                                _stmt_stack[-1].append(value_209)
                                                                value_210 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_209)
                                                                _stmt_stack[-1].append(value_210)
                                                                local_t2p_l34_ff37ecc8ca_210 = value_210
                                                                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_210)
                                                            with _roots.heap.statement_context:
                                                                value_212 = local_t2p_l34_ff37ecc8ca_210
                                                                value_213 = _Cell(value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = "test"
                                                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = _Cell(value_215)
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_213, value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                local_t2p_l35_b2aa569bbd_217 = value_217
                                                                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_217)
                                                            with _roots.heap.statement_context:
                                                                value_219 = local_t2p_l34_ff37ecc8ca_210
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = local_t2p_l35_b2aa569bbd_217
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_220, value_222)
                                                                _stmt_stack[-1].append(value_223)
                                                                local_t2p_l36_817f2a98e4_223 = value_223
                                                                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_223)
                                                            value_225 = local_t2p_l36_817f2a98e4_223
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = local_t2p_l34_ff37ecc8ca_210
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = local_t2p_l35_b2aa569bbd_217
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_231 = local_t2p_l22_ac72df1520_6.get()
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = _Cell("expected")
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = _Cell(value_234)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = _roots.keep(_Vector([value_235], 1))
                                                                    local_t2p_l37_91a9f6584d_236 = _roots.bind(_Cell(value_236))
                                                                value_238 = _roots.keep(local_t2p_l37_91a9f6584d_236)
                                                                value_239 = value_238
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_226, value_228, value_230, value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = value_241
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                                                        if value_244:
                                                            with _roots.heap.statement_context:
                                                                value_245 = "Ugyldigt input: forventede instanceof "
                                                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell(value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_249, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_247, value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = _Cell(value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = ", fik "
                                                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = local_t2p_l27_bbe1d21ecf_112
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = _Cell(value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_263)
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = _Cell(value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = ""
                                                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_265, value_268)
                                                                _stmt_stack[-1].append(value_269)
                                                                value_270 = _Cell(value_269)
                                                                _stmt_stack[-1].append(value_270)
                                                                value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_259, value_270)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = _Cell(value_271)
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_256, value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                raise _Return(value_273)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_274 = "Ugyldigt input: forventede "
                                                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = local_t2p_l25_e68f9c066f_104
                                                        value_278 = _Cell(value_277)
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_276, value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = ", fik "
                                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = local_t2p_l27_bbe1d21ecf_112
                                                        value_289 = _Cell(value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = _Cell(value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = ""
                                                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_293, value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_287, value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_284, value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        raise _Return(value_301)
                                        value_101()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_302 = local_t2p_l24_80c640f929_12
                                    value_303 = value_302 <= 1
                                    if value_303:
                                        def value_304():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                value_305 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_305)
                                                value_306 = _Cell(value_305)
                                                _stmt_stack[-1].append(value_306)
                                                value_307 = _Cell("values")
                                                _stmt_stack[-1].append(value_307)
                                                value_308 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_306, value_307)
                                                _stmt_stack[-1].append(value_308)
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = _Cell("length")
                                                _stmt_stack[-1].append(value_310)
                                                value_311 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_309, value_310)
                                                _stmt_stack[-1].append(value_311)
                                                value_312 = _Cell(value_311)
                                                _stmt_stack[-1].append(value_312)
                                                value_313 = 1.0
                                                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_313,))
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = _Cell(value_314)
                                                _stmt_stack[-1].append(value_315)
                                                value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_312, value_315)
                                                value_317 = value_316
                                                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                                                _stmt_stack[-1].append(value_318)
                                                value_319 = _Cell(value_318)
                                                _stmt_stack[-1].append(value_319)
                                                value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_319)
                                                if value_320:
                                                    with _roots.heap.statement_context:
                                                        value_321 = "Ugyldig værdi: forventede "
                                                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_324 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_324)
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                value_326 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_325)
                                                                _stmt_stack[-1].append(value_326)
                                                                local_t2p_l38_1ba6fabe56_326 = value_326
                                                                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_326)
                                                            with _roots.heap.statement_context:
                                                                value_328 = local_t2p_l38_1ba6fabe56_326
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = "stringifyPrimitive"
                                                                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_329, value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                local_t2p_l39_f5e4bdac94_333 = value_333
                                                                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_333)
                                                            with _roots.heap.statement_context:
                                                                value_335 = local_t2p_l38_1ba6fabe56_326
                                                                value_336 = _Cell(value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = local_t2p_l39_f5e4bdac94_333
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_336, value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                local_t2p_l40_8779ef86a9_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_339)
                                                            value_341 = local_t2p_l40_8779ef86a9_339
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = local_t2p_l38_1ba6fabe56_326
                                                            value_344 = _Cell(value_343)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = local_t2p_l39_f5e4bdac94_333
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_347 = local_t2p_l22_ac72df1520_6.get()
                                                                    _stmt_stack[-1].append(value_347)
                                                                    value_348 = _Cell(value_347)
                                                                    _stmt_stack[-1].append(value_348)
                                                                    value_349 = _Cell("values")
                                                                    _stmt_stack[-1].append(value_349)
                                                                    value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_348, value_349)
                                                                    _stmt_stack[-1].append(value_350)
                                                                    value_351 = _Cell(value_350)
                                                                    _stmt_stack[-1].append(value_351)
                                                                    value_352 = 0.0
                                                                    value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_352,))
                                                                    _stmt_stack[-1].append(value_353)
                                                                    value_354 = _Cell(value_353)
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_351, value_354)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = _Cell(value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    value_357 = _roots.keep(_Vector([value_356], 1))
                                                                    local_t2p_l41_2e65edf862_357 = _roots.bind(_Cell(value_357))
                                                                value_359 = _roots.keep(local_t2p_l41_2e65edf862_357)
                                                                value_360 = value_359
                                                            value_361 = _Cell(value_360)
                                                            _stmt_stack[-1].append(value_361)
                                                            value_362 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_342, value_344, value_346, value_361)
                                                            _stmt_stack[-1].append(value_362)
                                                            value_363 = value_362
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = ""
                                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_366, value_369)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = _Cell(value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_323, value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        raise _Return(value_372)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_373 = "Ugyldigt valg: forventede en af følgende "
                                                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = _Cell(value_374)
                                                _stmt_stack[-1].append(value_375)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_376 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        local_t2p_l42_cf6373f4d7_378 = value_378
                                                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_378)
                                                    with _roots.heap.statement_context:
                                                        value_380 = local_t2p_l42_cf6373f4d7_378
                                                        value_381 = _Cell(value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = "joinValues"
                                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_381, value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        local_t2p_l43_afdf41e8b9_385 = value_385
                                                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_385)
                                                    with _roots.heap.statement_context:
                                                        value_387 = local_t2p_l42_cf6373f4d7_378
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = local_t2p_l43_afdf41e8b9_385
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_388, value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        local_t2p_l44_98e87f3811_391 = value_391
                                                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_391)
                                                    value_393 = local_t2p_l44_98e87f3811_391
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = local_t2p_l42_cf6373f4d7_378
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = local_t2p_l43_afdf41e8b9_385
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_399 = local_t2p_l22_ac72df1520_6.get()
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = _Cell("values")
                                                            _stmt_stack[-1].append(value_401)
                                                            value_402 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_400, value_401)
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = _Cell(value_402)
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = "|"
                                                            value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = _Cell(value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = _roots.keep(_Vector([value_403, value_406], 2))
                                                            local_t2p_l45_43479e4ff3_407 = _roots.bind(_Cell(value_407))
                                                        value_409 = _roots.keep(local_t2p_l45_43479e4ff3_407)
                                                        value_410 = value_409
                                                    value_411 = _Cell(value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_394, value_396, value_398, value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = value_412
                                                value_414 = _Cell(value_413)
                                                _stmt_stack[-1].append(value_414)
                                                value_415 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_414)
                                                _stmt_stack[-1].append(value_415)
                                                value_416 = _Cell(value_415)
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = ""
                                                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                                _stmt_stack[-1].append(value_418)
                                                value_419 = _Cell(value_418)
                                                _stmt_stack[-1].append(value_419)
                                                value_420 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_416, value_419)
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = _Cell(value_420)
                                                _stmt_stack[-1].append(value_421)
                                                value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_375, value_421)
                                                _stmt_stack[-1].append(value_422)
                                                raise _Return(value_422)
                                        value_304()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_423 = local_t2p_l24_80c640f929_12
                                    value_424 = value_423 <= 2
                                    if value_424:
                                        def value_425():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_426 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell(False)
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_426, value_427)
                                                        _stmt_stack[-1].append(value_428)
                                                        local_t2p_l46_1d7e83e9bb_428 = value_428
                                                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_428)
                                                    with _roots.heap.statement_context:
                                                        value_430 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell(False)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_430, value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        local_t2p_l47_e24738c294_432 = value_432
                                                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_432)
                                                    with _roots.heap.statement_context:
                                                        value_434 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_434)
                                                        value_435 = _Cell(False)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_434, value_435)
                                                        _stmt_stack[-1].append(value_436)
                                                        local_t2p_l48_6e13c3f6c3_436 = value_436
                                                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_436)
                                                    with _roots.heap.statement_context:
                                                        value_438 = local_t2p_l46_1d7e83e9bb_428
                                                        value_439 = _Cell(value_438)
                                                        _stmt_stack[-1].append(value_439)
                                                        value_440 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_440)
                                                        value_441 = _Cell(value_440)
                                                        _stmt_stack[-1].append(value_441)
                                                        value_442 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_442)
                                                        value_443 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_441, value_442)
                                                        _stmt_stack[-1].append(value_443)
                                                        value_444 = _Cell(value_443)
                                                        _stmt_stack[-1].append(value_444)
                                                        value_445 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_444)
                                                        if value_445:
                                                            value_447 = "<="
                                                            value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_447,))
                                                            _stmt_stack[-1].append(value_448)
                                                            value_446 = value_448
                                                        else:
                                                            value_449 = "<"
                                                            value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                                                            _stmt_stack[-1].append(value_450)
                                                            value_446 = value_450
                                                        value_451 = _Cell(value_446)
                                                        _stmt_stack[-1].append(value_451)
                                                        value_452 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_439, value_451)
                                                    with _roots.heap.statement_context:
                                                        value_453 = local_t2p_l47_e24738c294_432
                                                        value_454 = _Cell(value_453)
                                                        _stmt_stack[-1].append(value_454)
                                                        value_455 = local_t2p_l16_0ee134e0ea_0.get()
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = _Cell(value_455)
                                                        _stmt_stack[-1].append(value_456)
                                                        value_457 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_456)
                                                        _stmt_stack[-1].append(value_457)
                                                        value_458 = _Cell(value_457)
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = _Cell(value_459)
                                                        _stmt_stack[-1].append(value_460)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_461 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = _Cell(value_461)
                                                                _stmt_stack[-1].append(value_462)
                                                                value_463 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_463)
                                                                value_464 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_462, value_463)
                                                                _stmt_stack[-1].append(value_464)
                                                                value_465 = _Cell(value_464)
                                                                _stmt_stack[-1].append(value_465)
                                                                value_466 = _roots.keep(_Vector([value_465], 1))
                                                                local_t2p_l49_dfa465f779_466 = _roots.bind(_Cell(value_466))
                                                            value_468 = _roots.keep(local_t2p_l49_dfa465f779_466)
                                                            value_469 = value_468
                                                        value_470 = _Cell(value_469)
                                                        _stmt_stack[-1].append(value_470)
                                                        value_471 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_471)
                                                        value_472 = _Cell(True)
                                                        _stmt_stack[-1].append(value_472)
                                                        value_473 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_458, value_460, value_470, value_471, value_472)
                                                        _stmt_stack[-1].append(value_473)
                                                        value_474 = _Cell(value_473)
                                                        _stmt_stack[-1].append(value_474)
                                                        value_475 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_454, value_474)
                                                    with _roots.heap.statement_context:
                                                        value_476 = local_t2p_l48_6e13c3f6c3_436
                                                        value_477 = _Cell(value_476)
                                                        _stmt_stack[-1].append(value_477)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_478 = local_t2p_l18_8601e4b9fd_2.get()
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = _Cell(value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479)
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = _Cell(value_480)
                                                                _stmt_stack[-1].append(value_481)
                                                                value_482 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = _Cell(value_482)
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_483, value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = _Cell(value_485)
                                                                _stmt_stack[-1].append(value_486)
                                                                value_487 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_481, value_486)
                                                                _stmt_stack[-1].append(value_487)
                                                                local_t2p_l50_a93244f920_487 = value_487
                                                                _roots.scopes[-1].append(local_t2p_l50_a93244f920_487)
                                                            value_489 = local_t2p_l50_a93244f920_487
                                                            value_490 = value_489.tag
                                                            value_491 = value_490 == 0
                                                            value_492 = value_491
                                                            if not value_491:
                                                                value_493 = local_t2p_l50_a93244f920_487
                                                                value_494 = value_493.tag
                                                                value_495 = value_494 == 1
                                                                value_492 = value_495
                                                            if value_492:
                                                                value_497 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_497)
                                                                value_498 = _Cell(value_497)
                                                                _stmt_stack[-1].append(value_498)
                                                                value_499 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_499)
                                                                value_500 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_498, value_499)
                                                                _stmt_stack[-1].append(value_500)
                                                                value_496 = value_500
                                                            else:
                                                                value_501 = local_t2p_l50_a93244f920_487
                                                                value_496 = value_501
                                                            value_502 = _roots.keep(value_496)
                                                        value_503 = _Cell(value_502)
                                                        _stmt_stack[-1].append(value_503)
                                                        value_504 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_477, value_503)
                                                    with _roots.heap.statement_context:
                                                        value_505 = local_t2p_l47_e24738c294_432
                                                        value_506 = _Cell(value_505)
                                                        _stmt_stack[-1].append(value_506)
                                                        value_507 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_506)
                                                        _stmt_stack[-1].append(value_507)
                                                        value_508 = _Cell(value_507)
                                                        _stmt_stack[-1].append(value_508)
                                                        value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_508)
                                                        if value_509:
                                                            with _roots.heap.statement_context:
                                                                value_510 = "For stor: forventede "
                                                                value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
                                                                _stmt_stack[-1].append(value_511)
                                                                value_512 = _Cell(value_511)
                                                                _stmt_stack[-1].append(value_512)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_513 = local_t2p_l48_6e13c3f6c3_436
                                                                        value_514 = _Cell(value_513)
                                                                        _stmt_stack[-1].append(value_514)
                                                                        value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_514)
                                                                        _stmt_stack[-1].append(value_515)
                                                                        local_t2p_l51_495981ac44_515 = value_515
                                                                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_515)
                                                                    value_517 = local_t2p_l51_495981ac44_515
                                                                    value_518 = value_517.tag
                                                                    value_519 = value_518 == 0
                                                                    value_520 = value_519
                                                                    if not value_519:
                                                                        value_521 = local_t2p_l51_495981ac44_515
                                                                        value_522 = value_521.tag
                                                                        value_523 = value_522 == 1
                                                                        value_520 = value_523
                                                                    if value_520:
                                                                        value_525 = "value"
                                                                        value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_525,))
                                                                        _stmt_stack[-1].append(value_526)
                                                                        value_524 = value_526
                                                                    else:
                                                                        value_527 = local_t2p_l51_495981ac44_515
                                                                        value_524 = value_527
                                                                    value_528 = _roots.keep(value_524)
                                                                value_529 = _Cell(value_528)
                                                                _stmt_stack[-1].append(value_529)
                                                                value_530 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_529)
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = _Cell(value_530)
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_512, value_531)
                                                                _stmt_stack[-1].append(value_532)
                                                                value_533 = _Cell(value_532)
                                                                _stmt_stack[-1].append(value_533)
                                                                value_534 = " "
                                                                value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_534,))
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = _Cell(value_535)
                                                                _stmt_stack[-1].append(value_536)
                                                                value_537 = local_t2p_l47_e24738c294_432
                                                                value_538 = _Cell(value_537)
                                                                _stmt_stack[-1].append(value_538)
                                                                value_539 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_538)
                                                                _stmt_stack[-1].append(value_539)
                                                                value_540 = _Cell(value_539)
                                                                _stmt_stack[-1].append(value_540)
                                                                value_541 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_541)
                                                                value_542 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_540, value_541)
                                                                _stmt_stack[-1].append(value_542)
                                                                value_543 = _Cell(value_542)
                                                                _stmt_stack[-1].append(value_543)
                                                                value_544 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_543)
                                                                _stmt_stack[-1].append(value_544)
                                                                value_545 = _Cell(value_544)
                                                                _stmt_stack[-1].append(value_545)
                                                                value_546 = " "
                                                                value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_546,))
                                                                _stmt_stack[-1].append(value_547)
                                                                value_548 = _Cell(value_547)
                                                                _stmt_stack[-1].append(value_548)
                                                                value_549 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_545, value_548)
                                                                _stmt_stack[-1].append(value_549)
                                                                value_550 = _Cell(value_549)
                                                                _stmt_stack[-1].append(value_550)
                                                                value_551 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_536, value_550)
                                                                _stmt_stack[-1].append(value_551)
                                                                value_552 = _Cell(value_551)
                                                                _stmt_stack[-1].append(value_552)
                                                                value_553 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_533, value_552)
                                                                _stmt_stack[-1].append(value_553)
                                                                value_554 = _Cell(value_553)
                                                                _stmt_stack[-1].append(value_554)
                                                                value_555 = local_t2p_l46_1d7e83e9bb_428
                                                                value_556 = _Cell(value_555)
                                                                _stmt_stack[-1].append(value_556)
                                                                value_557 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_556)
                                                                _stmt_stack[-1].append(value_557)
                                                                value_558 = _Cell(value_557)
                                                                _stmt_stack[-1].append(value_558)
                                                                value_559 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_558)
                                                                _stmt_stack[-1].append(value_559)
                                                                value_560 = _Cell(value_559)
                                                                _stmt_stack[-1].append(value_560)
                                                                value_561 = " "
                                                                value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_561,))
                                                                _stmt_stack[-1].append(value_562)
                                                                value_563 = _Cell(value_562)
                                                                _stmt_stack[-1].append(value_563)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_564 = local_t2p_l22_ac72df1520_6.get()
                                                                        _stmt_stack[-1].append(value_564)
                                                                        value_565 = _Cell(value_564)
                                                                        _stmt_stack[-1].append(value_565)
                                                                        value_566 = _Cell("maximum")
                                                                        _stmt_stack[-1].append(value_566)
                                                                        value_567 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_565, value_566)
                                                                        _stmt_stack[-1].append(value_567)
                                                                        local_t2p_l52_4223434bf1_567 = value_567
                                                                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_567)
                                                                    with _roots.heap.statement_context:
                                                                        value_569 = local_t2p_l52_4223434bf1_567
                                                                        value_570 = _Cell(value_569)
                                                                        _stmt_stack[-1].append(value_570)
                                                                        value_571 = "toString"
                                                                        value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_571,))
                                                                        _stmt_stack[-1].append(value_572)
                                                                        value_573 = _Cell(value_572)
                                                                        _stmt_stack[-1].append(value_573)
                                                                        value_574 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_570, value_573)
                                                                        _stmt_stack[-1].append(value_574)
                                                                        local_t2p_l53_5fc9cb59f5_574 = value_574
                                                                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_574)
                                                                    with _roots.heap.statement_context:
                                                                        value_576 = local_t2p_l52_4223434bf1_567
                                                                        value_577 = _Cell(value_576)
                                                                        _stmt_stack[-1].append(value_577)
                                                                        value_578 = local_t2p_l53_5fc9cb59f5_574
                                                                        value_579 = _Cell(value_578)
                                                                        _stmt_stack[-1].append(value_579)
                                                                        value_580 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_577, value_579)
                                                                        _stmt_stack[-1].append(value_580)
                                                                        local_t2p_l54_0591951947_580 = value_580
                                                                        _roots.scopes[-1].append(local_t2p_l54_0591951947_580)
                                                                    value_582 = local_t2p_l54_0591951947_580
                                                                    value_583 = _Cell(value_582)
                                                                    _stmt_stack[-1].append(value_583)
                                                                    value_584 = local_t2p_l52_4223434bf1_567
                                                                    value_585 = _Cell(value_584)
                                                                    _stmt_stack[-1].append(value_585)
                                                                    value_586 = local_t2p_l53_5fc9cb59f5_574
                                                                    value_587 = _Cell(value_586)
                                                                    _stmt_stack[-1].append(value_587)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_588 = _Vector([], 0)
                                                                            local_t2p_l55_88de113ff7_588 = _roots.bind(_Cell(value_588))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_590 = _roots.keep(local_t2p_l55_88de113ff7_588)
                                                                        value_591 = value_590
                                                                    value_592 = _Cell(value_591)
                                                                    _stmt_stack[-1].append(value_592)
                                                                    value_593 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_583, value_585, value_587, value_592)
                                                                    _stmt_stack[-1].append(value_593)
                                                                    value_594 = value_593
                                                                value_595 = _Cell(value_594)
                                                                _stmt_stack[-1].append(value_595)
                                                                value_596 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_595)
                                                                _stmt_stack[-1].append(value_596)
                                                                value_597 = _Cell(value_596)
                                                                _stmt_stack[-1].append(value_597)
                                                                value_598 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_563, value_597)
                                                                _stmt_stack[-1].append(value_598)
                                                                value_599 = _Cell(value_598)
                                                                _stmt_stack[-1].append(value_599)
                                                                value_600 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_560, value_599)
                                                                _stmt_stack[-1].append(value_600)
                                                                value_601 = _Cell(value_600)
                                                                _stmt_stack[-1].append(value_601)
                                                                value_602 = " "
                                                                value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_602,))
                                                                _stmt_stack[-1].append(value_603)
                                                                value_604 = _Cell(value_603)
                                                                _stmt_stack[-1].append(value_604)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_605 = local_t2p_l47_e24738c294_432
                                                                        value_606 = _Cell(value_605)
                                                                        _stmt_stack[-1].append(value_606)
                                                                        value_607 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_606)
                                                                        _stmt_stack[-1].append(value_607)
                                                                        value_608 = _Cell(value_607)
                                                                        _stmt_stack[-1].append(value_608)
                                                                        value_609 = _Cell("unit")
                                                                        _stmt_stack[-1].append(value_609)
                                                                        value_610 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_608, value_609)
                                                                        _stmt_stack[-1].append(value_610)
                                                                        local_t2p_l56_3eec12e389_610 = value_610
                                                                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_610)
                                                                    value_612 = local_t2p_l56_3eec12e389_610
                                                                    value_613 = value_612.tag
                                                                    value_614 = value_613 == 0
                                                                    value_615 = value_614
                                                                    if not value_614:
                                                                        value_616 = local_t2p_l56_3eec12e389_610
                                                                        value_617 = value_616.tag
                                                                        value_618 = value_617 == 1
                                                                        value_615 = value_618
                                                                    if value_615:
                                                                        value_620 = "elementer"
                                                                        value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_620,))
                                                                        _stmt_stack[-1].append(value_621)
                                                                        value_619 = value_621
                                                                    else:
                                                                        value_622 = local_t2p_l56_3eec12e389_610
                                                                        value_619 = value_622
                                                                    value_623 = _roots.keep(value_619)
                                                                value_624 = _Cell(value_623)
                                                                _stmt_stack[-1].append(value_624)
                                                                value_625 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_624)
                                                                _stmt_stack[-1].append(value_625)
                                                                value_626 = _Cell(value_625)
                                                                _stmt_stack[-1].append(value_626)
                                                                value_627 = ""
                                                                value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_627,))
                                                                _stmt_stack[-1].append(value_628)
                                                                value_629 = _Cell(value_628)
                                                                _stmt_stack[-1].append(value_629)
                                                                value_630 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_626, value_629)
                                                                _stmt_stack[-1].append(value_630)
                                                                value_631 = _Cell(value_630)
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_604, value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = _Cell(value_632)
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_601, value_633)
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = _Cell(value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_554, value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                raise _Return(value_636)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_637 = "For stor: forventede "
                                                        value_638 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_637,))
                                                        _stmt_stack[-1].append(value_638)
                                                        value_639 = _Cell(value_638)
                                                        _stmt_stack[-1].append(value_639)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_640 = local_t2p_l48_6e13c3f6c3_436
                                                                value_641 = _Cell(value_640)
                                                                _stmt_stack[-1].append(value_641)
                                                                value_642 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_641)
                                                                _stmt_stack[-1].append(value_642)
                                                                local_t2p_l57_b6d032597d_642 = value_642
                                                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_642)
                                                            value_644 = local_t2p_l57_b6d032597d_642
                                                            value_645 = value_644.tag
                                                            value_646 = value_645 == 0
                                                            value_647 = value_646
                                                            if not value_646:
                                                                value_648 = local_t2p_l57_b6d032597d_642
                                                                value_649 = value_648.tag
                                                                value_650 = value_649 == 1
                                                                value_647 = value_650
                                                            if value_647:
                                                                value_652 = "value"
                                                                value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
                                                                _stmt_stack[-1].append(value_653)
                                                                value_651 = value_653
                                                            else:
                                                                value_654 = local_t2p_l57_b6d032597d_642
                                                                value_651 = value_654
                                                            value_655 = _roots.keep(value_651)
                                                        value_656 = _Cell(value_655)
                                                        _stmt_stack[-1].append(value_656)
                                                        value_657 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_656)
                                                        _stmt_stack[-1].append(value_657)
                                                        value_658 = _Cell(value_657)
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = " havde "
                                                        value_660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_659,))
                                                        _stmt_stack[-1].append(value_660)
                                                        value_661 = _Cell(value_660)
                                                        _stmt_stack[-1].append(value_661)
                                                        value_662 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_658, value_661)
                                                        _stmt_stack[-1].append(value_662)
                                                        value_663 = _Cell(value_662)
                                                        _stmt_stack[-1].append(value_663)
                                                        value_664 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_639, value_663)
                                                        _stmt_stack[-1].append(value_664)
                                                        value_665 = _Cell(value_664)
                                                        _stmt_stack[-1].append(value_665)
                                                        value_666 = local_t2p_l46_1d7e83e9bb_428
                                                        value_667 = _Cell(value_666)
                                                        _stmt_stack[-1].append(value_667)
                                                        value_668 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_667)
                                                        _stmt_stack[-1].append(value_668)
                                                        value_669 = _Cell(value_668)
                                                        _stmt_stack[-1].append(value_669)
                                                        value_670 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_669)
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = _Cell(value_670)
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = " "
                                                        value_673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_672,))
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = _Cell(value_673)
                                                        _stmt_stack[-1].append(value_674)
                                                        value_675 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_671, value_674)
                                                        _stmt_stack[-1].append(value_675)
                                                        value_676 = _Cell(value_675)
                                                        _stmt_stack[-1].append(value_676)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_677 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_677)
                                                                value_678 = _Cell(value_677)
                                                                _stmt_stack[-1].append(value_678)
                                                                value_679 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_679)
                                                                value_680 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_678, value_679)
                                                                _stmt_stack[-1].append(value_680)
                                                                local_t2p_l58_6c79e4146d_680 = value_680
                                                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_680)
                                                            with _roots.heap.statement_context:
                                                                value_682 = local_t2p_l58_6c79e4146d_680
                                                                value_683 = _Cell(value_682)
                                                                _stmt_stack[-1].append(value_683)
                                                                value_684 = "toString"
                                                                value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_684,))
                                                                _stmt_stack[-1].append(value_685)
                                                                value_686 = _Cell(value_685)
                                                                _stmt_stack[-1].append(value_686)
                                                                value_687 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_683, value_686)
                                                                _stmt_stack[-1].append(value_687)
                                                                local_t2p_l59_1390630493_687 = value_687
                                                                _roots.scopes[-1].append(local_t2p_l59_1390630493_687)
                                                            with _roots.heap.statement_context:
                                                                value_689 = local_t2p_l58_6c79e4146d_680
                                                                value_690 = _Cell(value_689)
                                                                _stmt_stack[-1].append(value_690)
                                                                value_691 = local_t2p_l59_1390630493_687
                                                                value_692 = _Cell(value_691)
                                                                _stmt_stack[-1].append(value_692)
                                                                value_693 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_690, value_692)
                                                                _stmt_stack[-1].append(value_693)
                                                                local_t2p_l60_9f8a8b22eb_693 = value_693
                                                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_693)
                                                            value_695 = local_t2p_l60_9f8a8b22eb_693
                                                            value_696 = _Cell(value_695)
                                                            _stmt_stack[-1].append(value_696)
                                                            value_697 = local_t2p_l58_6c79e4146d_680
                                                            value_698 = _Cell(value_697)
                                                            _stmt_stack[-1].append(value_698)
                                                            value_699 = local_t2p_l59_1390630493_687
                                                            value_700 = _Cell(value_699)
                                                            _stmt_stack[-1].append(value_700)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_701 = _Vector([], 0)
                                                                    local_t2p_l61_2f58a2b6a6_701 = _roots.bind(_Cell(value_701))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_703 = _roots.keep(local_t2p_l61_2f58a2b6a6_701)
                                                                value_704 = value_703
                                                            value_705 = _Cell(value_704)
                                                            _stmt_stack[-1].append(value_705)
                                                            value_706 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_696, value_698, value_700, value_705)
                                                            _stmt_stack[-1].append(value_706)
                                                            value_707 = value_706
                                                        value_708 = _Cell(value_707)
                                                        _stmt_stack[-1].append(value_708)
                                                        value_709 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_708)
                                                        _stmt_stack[-1].append(value_709)
                                                        value_710 = _Cell(value_709)
                                                        _stmt_stack[-1].append(value_710)
                                                        value_711 = ""
                                                        value_712 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_711,))
                                                        _stmt_stack[-1].append(value_712)
                                                        value_713 = _Cell(value_712)
                                                        _stmt_stack[-1].append(value_713)
                                                        value_714 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_710, value_713)
                                                        _stmt_stack[-1].append(value_714)
                                                        value_715 = _Cell(value_714)
                                                        _stmt_stack[-1].append(value_715)
                                                        value_716 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_676, value_715)
                                                        _stmt_stack[-1].append(value_716)
                                                        value_717 = _Cell(value_716)
                                                        _stmt_stack[-1].append(value_717)
                                                        value_718 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_665, value_717)
                                                        _stmt_stack[-1].append(value_718)
                                                        raise _Return(value_718)
                                        value_425()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_719 = local_t2p_l24_80c640f929_12
                                    value_720 = value_719 <= 3
                                    if value_720:
                                        def value_721():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_722 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = _Cell(False)
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_722, value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        local_t2p_l62_b3013a9588_724 = value_724
                                                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_724)
                                                    with _roots.heap.statement_context:
                                                        value_726 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_726)
                                                        value_727 = _Cell(False)
                                                        _stmt_stack[-1].append(value_727)
                                                        value_728 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_726, value_727)
                                                        _stmt_stack[-1].append(value_728)
                                                        local_t2p_l63_db453540ac_728 = value_728
                                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_728)
                                                    with _roots.heap.statement_context:
                                                        value_730 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_730)
                                                        value_731 = _Cell(False)
                                                        _stmt_stack[-1].append(value_731)
                                                        value_732 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_730, value_731)
                                                        _stmt_stack[-1].append(value_732)
                                                        local_t2p_l64_adcd6ff785_732 = value_732
                                                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_732)
                                                    with _roots.heap.statement_context:
                                                        value_734 = local_t2p_l62_b3013a9588_724
                                                        value_735 = _Cell(value_734)
                                                        _stmt_stack[-1].append(value_735)
                                                        value_736 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_736)
                                                        value_737 = _Cell(value_736)
                                                        _stmt_stack[-1].append(value_737)
                                                        value_738 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_738)
                                                        value_739 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_737, value_738)
                                                        _stmt_stack[-1].append(value_739)
                                                        value_740 = _Cell(value_739)
                                                        _stmt_stack[-1].append(value_740)
                                                        value_741 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_740)
                                                        if value_741:
                                                            value_743 = ">="
                                                            value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_743,))
                                                            _stmt_stack[-1].append(value_744)
                                                            value_742 = value_744
                                                        else:
                                                            value_745 = ">"
                                                            value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_745,))
                                                            _stmt_stack[-1].append(value_746)
                                                            value_742 = value_746
                                                        value_747 = _Cell(value_742)
                                                        _stmt_stack[-1].append(value_747)
                                                        value_748 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_735, value_747)
                                                    with _roots.heap.statement_context:
                                                        value_749 = local_t2p_l63_db453540ac_728
                                                        value_750 = _Cell(value_749)
                                                        _stmt_stack[-1].append(value_750)
                                                        value_751 = local_t2p_l16_0ee134e0ea_0.get()
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = _Cell(value_751)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_752)
                                                        _stmt_stack[-1].append(value_753)
                                                        value_754 = _Cell(value_753)
                                                        _stmt_stack[-1].append(value_754)
                                                        value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_755)
                                                        value_756 = _Cell(value_755)
                                                        _stmt_stack[-1].append(value_756)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_757 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_757)
                                                                value_758 = _Cell(value_757)
                                                                _stmt_stack[-1].append(value_758)
                                                                value_759 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_759)
                                                                value_760 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_758, value_759)
                                                                _stmt_stack[-1].append(value_760)
                                                                value_761 = _Cell(value_760)
                                                                _stmt_stack[-1].append(value_761)
                                                                value_762 = _roots.keep(_Vector([value_761], 1))
                                                                local_t2p_l65_f9c133897b_762 = _roots.bind(_Cell(value_762))
                                                            value_764 = _roots.keep(local_t2p_l65_f9c133897b_762)
                                                            value_765 = value_764
                                                        value_766 = _Cell(value_765)
                                                        _stmt_stack[-1].append(value_766)
                                                        value_767 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_767)
                                                        value_768 = _Cell(True)
                                                        _stmt_stack[-1].append(value_768)
                                                        value_769 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_754, value_756, value_766, value_767, value_768)
                                                        _stmt_stack[-1].append(value_769)
                                                        value_770 = _Cell(value_769)
                                                        _stmt_stack[-1].append(value_770)
                                                        value_771 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_750, value_770)
                                                    with _roots.heap.statement_context:
                                                        value_772 = local_t2p_l64_adcd6ff785_732
                                                        value_773 = _Cell(value_772)
                                                        _stmt_stack[-1].append(value_773)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_774 = local_t2p_l18_8601e4b9fd_2.get()
                                                                _stmt_stack[-1].append(value_774)
                                                                value_775 = _Cell(value_774)
                                                                _stmt_stack[-1].append(value_775)
                                                                value_776 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_775)
                                                                _stmt_stack[-1].append(value_776)
                                                                value_777 = _Cell(value_776)
                                                                _stmt_stack[-1].append(value_777)
                                                                value_778 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_778)
                                                                value_779 = _Cell(value_778)
                                                                _stmt_stack[-1].append(value_779)
                                                                value_780 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_780)
                                                                value_781 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_779, value_780)
                                                                _stmt_stack[-1].append(value_781)
                                                                value_782 = _Cell(value_781)
                                                                _stmt_stack[-1].append(value_782)
                                                                value_783 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_777, value_782)
                                                                _stmt_stack[-1].append(value_783)
                                                                local_t2p_l66_5e235f308e_783 = value_783
                                                                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_783)
                                                            value_785 = local_t2p_l66_5e235f308e_783
                                                            value_786 = value_785.tag
                                                            value_787 = value_786 == 0
                                                            value_788 = value_787
                                                            if not value_787:
                                                                value_789 = local_t2p_l66_5e235f308e_783
                                                                value_790 = value_789.tag
                                                                value_791 = value_790 == 1
                                                                value_788 = value_791
                                                            if value_788:
                                                                value_793 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_793)
                                                                value_794 = _Cell(value_793)
                                                                _stmt_stack[-1].append(value_794)
                                                                value_795 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_795)
                                                                value_796 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_794, value_795)
                                                                _stmt_stack[-1].append(value_796)
                                                                value_792 = value_796
                                                            else:
                                                                value_797 = local_t2p_l66_5e235f308e_783
                                                                value_792 = value_797
                                                            value_798 = _roots.keep(value_792)
                                                        value_799 = _Cell(value_798)
                                                        _stmt_stack[-1].append(value_799)
                                                        value_800 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_773, value_799)
                                                    with _roots.heap.statement_context:
                                                        value_801 = local_t2p_l63_db453540ac_728
                                                        value_802 = _Cell(value_801)
                                                        _stmt_stack[-1].append(value_802)
                                                        value_803 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_802)
                                                        _stmt_stack[-1].append(value_803)
                                                        value_804 = _Cell(value_803)
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_804)
                                                        if value_805:
                                                            with _roots.heap.statement_context:
                                                                value_806 = "For lille: forventede "
                                                                value_807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_806,))
                                                                _stmt_stack[-1].append(value_807)
                                                                value_808 = _Cell(value_807)
                                                                _stmt_stack[-1].append(value_808)
                                                                value_809 = local_t2p_l64_adcd6ff785_732
                                                                value_810 = _Cell(value_809)
                                                                _stmt_stack[-1].append(value_810)
                                                                value_811 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_810)
                                                                _stmt_stack[-1].append(value_811)
                                                                value_812 = _Cell(value_811)
                                                                _stmt_stack[-1].append(value_812)
                                                                value_813 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_812)
                                                                _stmt_stack[-1].append(value_813)
                                                                value_814 = _Cell(value_813)
                                                                _stmt_stack[-1].append(value_814)
                                                                value_815 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_808, value_814)
                                                                _stmt_stack[-1].append(value_815)
                                                                value_816 = _Cell(value_815)
                                                                _stmt_stack[-1].append(value_816)
                                                                value_817 = " "
                                                                value_818 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_817,))
                                                                _stmt_stack[-1].append(value_818)
                                                                value_819 = _Cell(value_818)
                                                                _stmt_stack[-1].append(value_819)
                                                                value_820 = local_t2p_l63_db453540ac_728
                                                                value_821 = _Cell(value_820)
                                                                _stmt_stack[-1].append(value_821)
                                                                value_822 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_821)
                                                                _stmt_stack[-1].append(value_822)
                                                                value_823 = _Cell(value_822)
                                                                _stmt_stack[-1].append(value_823)
                                                                value_824 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_824)
                                                                value_825 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_823, value_824)
                                                                _stmt_stack[-1].append(value_825)
                                                                value_826 = _Cell(value_825)
                                                                _stmt_stack[-1].append(value_826)
                                                                value_827 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_826)
                                                                _stmt_stack[-1].append(value_827)
                                                                value_828 = _Cell(value_827)
                                                                _stmt_stack[-1].append(value_828)
                                                                value_829 = " "
                                                                value_830 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_829,))
                                                                _stmt_stack[-1].append(value_830)
                                                                value_831 = _Cell(value_830)
                                                                _stmt_stack[-1].append(value_831)
                                                                value_832 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_828, value_831)
                                                                _stmt_stack[-1].append(value_832)
                                                                value_833 = _Cell(value_832)
                                                                _stmt_stack[-1].append(value_833)
                                                                value_834 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_819, value_833)
                                                                _stmt_stack[-1].append(value_834)
                                                                value_835 = _Cell(value_834)
                                                                _stmt_stack[-1].append(value_835)
                                                                value_836 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_816, value_835)
                                                                _stmt_stack[-1].append(value_836)
                                                                value_837 = _Cell(value_836)
                                                                _stmt_stack[-1].append(value_837)
                                                                value_838 = local_t2p_l62_b3013a9588_724
                                                                value_839 = _Cell(value_838)
                                                                _stmt_stack[-1].append(value_839)
                                                                value_840 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_839)
                                                                _stmt_stack[-1].append(value_840)
                                                                value_841 = _Cell(value_840)
                                                                _stmt_stack[-1].append(value_841)
                                                                value_842 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_841)
                                                                _stmt_stack[-1].append(value_842)
                                                                value_843 = _Cell(value_842)
                                                                _stmt_stack[-1].append(value_843)
                                                                value_844 = " "
                                                                value_845 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_844,))
                                                                _stmt_stack[-1].append(value_845)
                                                                value_846 = _Cell(value_845)
                                                                _stmt_stack[-1].append(value_846)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_847 = local_t2p_l22_ac72df1520_6.get()
                                                                        _stmt_stack[-1].append(value_847)
                                                                        value_848 = _Cell(value_847)
                                                                        _stmt_stack[-1].append(value_848)
                                                                        value_849 = _Cell("minimum")
                                                                        _stmt_stack[-1].append(value_849)
                                                                        value_850 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_848, value_849)
                                                                        _stmt_stack[-1].append(value_850)
                                                                        local_t2p_l67_c324e1f797_850 = value_850
                                                                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_850)
                                                                    with _roots.heap.statement_context:
                                                                        value_852 = local_t2p_l67_c324e1f797_850
                                                                        value_853 = _Cell(value_852)
                                                                        _stmt_stack[-1].append(value_853)
                                                                        value_854 = "toString"
                                                                        value_855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_854,))
                                                                        _stmt_stack[-1].append(value_855)
                                                                        value_856 = _Cell(value_855)
                                                                        _stmt_stack[-1].append(value_856)
                                                                        value_857 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_853, value_856)
                                                                        _stmt_stack[-1].append(value_857)
                                                                        local_t2p_l68_7c1e8a52bd_857 = value_857
                                                                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_857)
                                                                    with _roots.heap.statement_context:
                                                                        value_859 = local_t2p_l67_c324e1f797_850
                                                                        value_860 = _Cell(value_859)
                                                                        _stmt_stack[-1].append(value_860)
                                                                        value_861 = local_t2p_l68_7c1e8a52bd_857
                                                                        value_862 = _Cell(value_861)
                                                                        _stmt_stack[-1].append(value_862)
                                                                        value_863 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_860, value_862)
                                                                        _stmt_stack[-1].append(value_863)
                                                                        local_t2p_l69_b7c6e616fa_863 = value_863
                                                                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_863)
                                                                    value_865 = local_t2p_l69_b7c6e616fa_863
                                                                    value_866 = _Cell(value_865)
                                                                    _stmt_stack[-1].append(value_866)
                                                                    value_867 = local_t2p_l67_c324e1f797_850
                                                                    value_868 = _Cell(value_867)
                                                                    _stmt_stack[-1].append(value_868)
                                                                    value_869 = local_t2p_l68_7c1e8a52bd_857
                                                                    value_870 = _Cell(value_869)
                                                                    _stmt_stack[-1].append(value_870)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_871 = _Vector([], 0)
                                                                            local_t2p_l70_df915044d4_871 = _roots.bind(_Cell(value_871))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_873 = _roots.keep(local_t2p_l70_df915044d4_871)
                                                                        value_874 = value_873
                                                                    value_875 = _Cell(value_874)
                                                                    _stmt_stack[-1].append(value_875)
                                                                    value_876 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_866, value_868, value_870, value_875)
                                                                    _stmt_stack[-1].append(value_876)
                                                                    value_877 = value_876
                                                                value_878 = _Cell(value_877)
                                                                _stmt_stack[-1].append(value_878)
                                                                value_879 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_878)
                                                                _stmt_stack[-1].append(value_879)
                                                                value_880 = _Cell(value_879)
                                                                _stmt_stack[-1].append(value_880)
                                                                value_881 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_846, value_880)
                                                                _stmt_stack[-1].append(value_881)
                                                                value_882 = _Cell(value_881)
                                                                _stmt_stack[-1].append(value_882)
                                                                value_883 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_843, value_882)
                                                                _stmt_stack[-1].append(value_883)
                                                                value_884 = _Cell(value_883)
                                                                _stmt_stack[-1].append(value_884)
                                                                value_885 = " "
                                                                value_886 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_885,))
                                                                _stmt_stack[-1].append(value_886)
                                                                value_887 = _Cell(value_886)
                                                                _stmt_stack[-1].append(value_887)
                                                                value_888 = local_t2p_l63_db453540ac_728
                                                                value_889 = _Cell(value_888)
                                                                _stmt_stack[-1].append(value_889)
                                                                value_890 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_889)
                                                                _stmt_stack[-1].append(value_890)
                                                                value_891 = _Cell(value_890)
                                                                _stmt_stack[-1].append(value_891)
                                                                value_892 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_892)
                                                                value_893 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_891, value_892)
                                                                _stmt_stack[-1].append(value_893)
                                                                value_894 = _Cell(value_893)
                                                                _stmt_stack[-1].append(value_894)
                                                                value_895 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_894)
                                                                _stmt_stack[-1].append(value_895)
                                                                value_896 = _Cell(value_895)
                                                                _stmt_stack[-1].append(value_896)
                                                                value_897 = ""
                                                                value_898 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_897,))
                                                                _stmt_stack[-1].append(value_898)
                                                                value_899 = _Cell(value_898)
                                                                _stmt_stack[-1].append(value_899)
                                                                value_900 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_896, value_899)
                                                                _stmt_stack[-1].append(value_900)
                                                                value_901 = _Cell(value_900)
                                                                _stmt_stack[-1].append(value_901)
                                                                value_902 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_887, value_901)
                                                                _stmt_stack[-1].append(value_902)
                                                                value_903 = _Cell(value_902)
                                                                _stmt_stack[-1].append(value_903)
                                                                value_904 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_884, value_903)
                                                                _stmt_stack[-1].append(value_904)
                                                                value_905 = _Cell(value_904)
                                                                _stmt_stack[-1].append(value_905)
                                                                value_906 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_837, value_905)
                                                                _stmt_stack[-1].append(value_906)
                                                                raise _Return(value_906)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_907 = "For lille: forventede "
                                                        value_908 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_907,))
                                                        _stmt_stack[-1].append(value_908)
                                                        value_909 = _Cell(value_908)
                                                        _stmt_stack[-1].append(value_909)
                                                        value_910 = local_t2p_l64_adcd6ff785_732
                                                        value_911 = _Cell(value_910)
                                                        _stmt_stack[-1].append(value_911)
                                                        value_912 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_911)
                                                        _stmt_stack[-1].append(value_912)
                                                        value_913 = _Cell(value_912)
                                                        _stmt_stack[-1].append(value_913)
                                                        value_914 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_913)
                                                        _stmt_stack[-1].append(value_914)
                                                        value_915 = _Cell(value_914)
                                                        _stmt_stack[-1].append(value_915)
                                                        value_916 = " havde "
                                                        value_917 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_916,))
                                                        _stmt_stack[-1].append(value_917)
                                                        value_918 = _Cell(value_917)
                                                        _stmt_stack[-1].append(value_918)
                                                        value_919 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_915, value_918)
                                                        _stmt_stack[-1].append(value_919)
                                                        value_920 = _Cell(value_919)
                                                        _stmt_stack[-1].append(value_920)
                                                        value_921 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_909, value_920)
                                                        _stmt_stack[-1].append(value_921)
                                                        value_922 = _Cell(value_921)
                                                        _stmt_stack[-1].append(value_922)
                                                        value_923 = local_t2p_l62_b3013a9588_724
                                                        value_924 = _Cell(value_923)
                                                        _stmt_stack[-1].append(value_924)
                                                        value_925 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_924)
                                                        _stmt_stack[-1].append(value_925)
                                                        value_926 = _Cell(value_925)
                                                        _stmt_stack[-1].append(value_926)
                                                        value_927 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_926)
                                                        _stmt_stack[-1].append(value_927)
                                                        value_928 = _Cell(value_927)
                                                        _stmt_stack[-1].append(value_928)
                                                        value_929 = " "
                                                        value_930 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_929,))
                                                        _stmt_stack[-1].append(value_930)
                                                        value_931 = _Cell(value_930)
                                                        _stmt_stack[-1].append(value_931)
                                                        value_932 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_928, value_931)
                                                        _stmt_stack[-1].append(value_932)
                                                        value_933 = _Cell(value_932)
                                                        _stmt_stack[-1].append(value_933)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_934 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_934)
                                                                value_935 = _Cell(value_934)
                                                                _stmt_stack[-1].append(value_935)
                                                                value_936 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_936)
                                                                value_937 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_935, value_936)
                                                                _stmt_stack[-1].append(value_937)
                                                                local_t2p_l71_410ee583b3_937 = value_937
                                                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_937)
                                                            with _roots.heap.statement_context:
                                                                value_939 = local_t2p_l71_410ee583b3_937
                                                                value_940 = _Cell(value_939)
                                                                _stmt_stack[-1].append(value_940)
                                                                value_941 = "toString"
                                                                value_942 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_941,))
                                                                _stmt_stack[-1].append(value_942)
                                                                value_943 = _Cell(value_942)
                                                                _stmt_stack[-1].append(value_943)
                                                                value_944 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_940, value_943)
                                                                _stmt_stack[-1].append(value_944)
                                                                local_t2p_l72_8a8b358134_944 = value_944
                                                                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_944)
                                                            with _roots.heap.statement_context:
                                                                value_946 = local_t2p_l71_410ee583b3_937
                                                                value_947 = _Cell(value_946)
                                                                _stmt_stack[-1].append(value_947)
                                                                value_948 = local_t2p_l72_8a8b358134_944
                                                                value_949 = _Cell(value_948)
                                                                _stmt_stack[-1].append(value_949)
                                                                value_950 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_947, value_949)
                                                                _stmt_stack[-1].append(value_950)
                                                                local_t2p_l73_0c46b7f83c_950 = value_950
                                                                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_950)
                                                            value_952 = local_t2p_l73_0c46b7f83c_950
                                                            value_953 = _Cell(value_952)
                                                            _stmt_stack[-1].append(value_953)
                                                            value_954 = local_t2p_l71_410ee583b3_937
                                                            value_955 = _Cell(value_954)
                                                            _stmt_stack[-1].append(value_955)
                                                            value_956 = local_t2p_l72_8a8b358134_944
                                                            value_957 = _Cell(value_956)
                                                            _stmt_stack[-1].append(value_957)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_958 = _Vector([], 0)
                                                                    local_t2p_l74_dfd2936577_958 = _roots.bind(_Cell(value_958))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_960 = _roots.keep(local_t2p_l74_dfd2936577_958)
                                                                value_961 = value_960
                                                            value_962 = _Cell(value_961)
                                                            _stmt_stack[-1].append(value_962)
                                                            value_963 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_953, value_955, value_957, value_962)
                                                            _stmt_stack[-1].append(value_963)
                                                            value_964 = value_963
                                                        value_965 = _Cell(value_964)
                                                        _stmt_stack[-1].append(value_965)
                                                        value_966 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_965)
                                                        _stmt_stack[-1].append(value_966)
                                                        value_967 = _Cell(value_966)
                                                        _stmt_stack[-1].append(value_967)
                                                        value_968 = ""
                                                        value_969 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_968,))
                                                        _stmt_stack[-1].append(value_969)
                                                        value_970 = _Cell(value_969)
                                                        _stmt_stack[-1].append(value_970)
                                                        value_971 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_967, value_970)
                                                        _stmt_stack[-1].append(value_971)
                                                        value_972 = _Cell(value_971)
                                                        _stmt_stack[-1].append(value_972)
                                                        value_973 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_933, value_972)
                                                        _stmt_stack[-1].append(value_973)
                                                        value_974 = _Cell(value_973)
                                                        _stmt_stack[-1].append(value_974)
                                                        value_975 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_922, value_974)
                                                        _stmt_stack[-1].append(value_975)
                                                        raise _Return(value_975)
                                        value_721()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_976 = local_t2p_l24_80c640f929_12
                                    value_977 = value_976 <= 4
                                    if value_977:
                                        def value_978():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_979 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_979)
                                                        value_980 = _Cell(False)
                                                        _stmt_stack[-1].append(value_980)
                                                        value_981 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_979, value_980)
                                                        _stmt_stack[-1].append(value_981)
                                                        local_t2p_l75_8904cfc5f1_981 = value_981
                                                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_981)
                                                    with _roots.heap.statement_context:
                                                        value_983 = local_t2p_l75_8904cfc5f1_981
                                                        value_984 = _Cell(value_983)
                                                        _stmt_stack[-1].append(value_984)
                                                        value_985 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_985)
                                                        value_986 = _Cell(value_985)
                                                        _stmt_stack[-1].append(value_986)
                                                        value_987 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_984, value_986)
                                                    with _roots.heap.statement_context:
                                                        value_988 = local_t2p_l75_8904cfc5f1_981
                                                        value_989 = _Cell(value_988)
                                                        _stmt_stack[-1].append(value_989)
                                                        value_990 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_989)
                                                        _stmt_stack[-1].append(value_990)
                                                        value_991 = _Cell(value_990)
                                                        _stmt_stack[-1].append(value_991)
                                                        value_992 = _Cell("format")
                                                        _stmt_stack[-1].append(value_992)
                                                        value_993 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_991, value_992)
                                                        _stmt_stack[-1].append(value_993)
                                                        value_994 = _Cell(value_993)
                                                        _stmt_stack[-1].append(value_994)
                                                        value_995 = "starts_with"
                                                        value_996 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_995,))
                                                        _stmt_stack[-1].append(value_996)
                                                        value_997 = _Cell(value_996)
                                                        _stmt_stack[-1].append(value_997)
                                                        value_998 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_994, value_997)
                                                        value_999 = value_998
                                                        value_1000 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_999,))
                                                        _stmt_stack[-1].append(value_1000)
                                                        value_1001 = _Cell(value_1000)
                                                        _stmt_stack[-1].append(value_1001)
                                                        value_1002 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1001)
                                                        if value_1002:
                                                            with _roots.heap.statement_context:
                                                                value_1003 = "Ugyldig streng: skal starte med \""
                                                                value_1004 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1003,))
                                                                _stmt_stack[-1].append(value_1004)
                                                                value_1005 = _Cell(value_1004)
                                                                _stmt_stack[-1].append(value_1005)
                                                                value_1006 = local_t2p_l75_8904cfc5f1_981
                                                                value_1007 = _Cell(value_1006)
                                                                _stmt_stack[-1].append(value_1007)
                                                                value_1008 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1007)
                                                                _stmt_stack[-1].append(value_1008)
                                                                value_1009 = _Cell(value_1008)
                                                                _stmt_stack[-1].append(value_1009)
                                                                value_1010 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_1010)
                                                                value_1011 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1009, value_1010)
                                                                _stmt_stack[-1].append(value_1011)
                                                                value_1012 = _Cell(value_1011)
                                                                _stmt_stack[-1].append(value_1012)
                                                                value_1013 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1012)
                                                                _stmt_stack[-1].append(value_1013)
                                                                value_1014 = _Cell(value_1013)
                                                                _stmt_stack[-1].append(value_1014)
                                                                value_1015 = "\""
                                                                value_1016 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1015,))
                                                                _stmt_stack[-1].append(value_1016)
                                                                value_1017 = _Cell(value_1016)
                                                                _stmt_stack[-1].append(value_1017)
                                                                value_1018 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1014, value_1017)
                                                                _stmt_stack[-1].append(value_1018)
                                                                value_1019 = _Cell(value_1018)
                                                                _stmt_stack[-1].append(value_1019)
                                                                value_1020 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1005, value_1019)
                                                                _stmt_stack[-1].append(value_1020)
                                                                raise _Return(value_1020)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1021 = local_t2p_l75_8904cfc5f1_981
                                                        value_1022 = _Cell(value_1021)
                                                        _stmt_stack[-1].append(value_1022)
                                                        value_1023 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1022)
                                                        _stmt_stack[-1].append(value_1023)
                                                        value_1024 = _Cell(value_1023)
                                                        _stmt_stack[-1].append(value_1024)
                                                        value_1025 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1025)
                                                        value_1026 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1024, value_1025)
                                                        _stmt_stack[-1].append(value_1026)
                                                        value_1027 = _Cell(value_1026)
                                                        _stmt_stack[-1].append(value_1027)
                                                        value_1028 = "ends_with"
                                                        value_1029 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1028,))
                                                        _stmt_stack[-1].append(value_1029)
                                                        value_1030 = _Cell(value_1029)
                                                        _stmt_stack[-1].append(value_1030)
                                                        value_1031 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1027, value_1030)
                                                        value_1032 = value_1031
                                                        value_1033 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1032,))
                                                        _stmt_stack[-1].append(value_1033)
                                                        value_1034 = _Cell(value_1033)
                                                        _stmt_stack[-1].append(value_1034)
                                                        value_1035 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1034)
                                                        if value_1035:
                                                            with _roots.heap.statement_context:
                                                                value_1036 = "Ugyldig streng: skal ende med \""
                                                                value_1037 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1036,))
                                                                _stmt_stack[-1].append(value_1037)
                                                                value_1038 = _Cell(value_1037)
                                                                _stmt_stack[-1].append(value_1038)
                                                                value_1039 = local_t2p_l75_8904cfc5f1_981
                                                                value_1040 = _Cell(value_1039)
                                                                _stmt_stack[-1].append(value_1040)
                                                                value_1041 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1040)
                                                                _stmt_stack[-1].append(value_1041)
                                                                value_1042 = _Cell(value_1041)
                                                                _stmt_stack[-1].append(value_1042)
                                                                value_1043 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_1043)
                                                                value_1044 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1042, value_1043)
                                                                _stmt_stack[-1].append(value_1044)
                                                                value_1045 = _Cell(value_1044)
                                                                _stmt_stack[-1].append(value_1045)
                                                                value_1046 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1045)
                                                                _stmt_stack[-1].append(value_1046)
                                                                value_1047 = _Cell(value_1046)
                                                                _stmt_stack[-1].append(value_1047)
                                                                value_1048 = "\""
                                                                value_1049 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1048,))
                                                                _stmt_stack[-1].append(value_1049)
                                                                value_1050 = _Cell(value_1049)
                                                                _stmt_stack[-1].append(value_1050)
                                                                value_1051 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1047, value_1050)
                                                                _stmt_stack[-1].append(value_1051)
                                                                value_1052 = _Cell(value_1051)
                                                                _stmt_stack[-1].append(value_1052)
                                                                value_1053 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1038, value_1052)
                                                                _stmt_stack[-1].append(value_1053)
                                                                raise _Return(value_1053)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1054 = local_t2p_l75_8904cfc5f1_981
                                                        value_1055 = _Cell(value_1054)
                                                        _stmt_stack[-1].append(value_1055)
                                                        value_1056 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1055)
                                                        _stmt_stack[-1].append(value_1056)
                                                        value_1057 = _Cell(value_1056)
                                                        _stmt_stack[-1].append(value_1057)
                                                        value_1058 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1058)
                                                        value_1059 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1057, value_1058)
                                                        _stmt_stack[-1].append(value_1059)
                                                        value_1060 = _Cell(value_1059)
                                                        _stmt_stack[-1].append(value_1060)
                                                        value_1061 = "includes"
                                                        value_1062 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1061,))
                                                        _stmt_stack[-1].append(value_1062)
                                                        value_1063 = _Cell(value_1062)
                                                        _stmt_stack[-1].append(value_1063)
                                                        value_1064 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1060, value_1063)
                                                        value_1065 = value_1064
                                                        value_1066 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1065,))
                                                        _stmt_stack[-1].append(value_1066)
                                                        value_1067 = _Cell(value_1066)
                                                        _stmt_stack[-1].append(value_1067)
                                                        value_1068 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1067)
                                                        if value_1068:
                                                            with _roots.heap.statement_context:
                                                                value_1069 = "Ugyldig streng: skal indeholde \""
                                                                value_1070 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1069,))
                                                                _stmt_stack[-1].append(value_1070)
                                                                value_1071 = _Cell(value_1070)
                                                                _stmt_stack[-1].append(value_1071)
                                                                value_1072 = local_t2p_l75_8904cfc5f1_981
                                                                value_1073 = _Cell(value_1072)
                                                                _stmt_stack[-1].append(value_1073)
                                                                value_1074 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1073)
                                                                _stmt_stack[-1].append(value_1074)
                                                                value_1075 = _Cell(value_1074)
                                                                _stmt_stack[-1].append(value_1075)
                                                                value_1076 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_1076)
                                                                value_1077 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1075, value_1076)
                                                                _stmt_stack[-1].append(value_1077)
                                                                value_1078 = _Cell(value_1077)
                                                                _stmt_stack[-1].append(value_1078)
                                                                value_1079 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1078)
                                                                _stmt_stack[-1].append(value_1079)
                                                                value_1080 = _Cell(value_1079)
                                                                _stmt_stack[-1].append(value_1080)
                                                                value_1081 = "\""
                                                                value_1082 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1081,))
                                                                _stmt_stack[-1].append(value_1082)
                                                                value_1083 = _Cell(value_1082)
                                                                _stmt_stack[-1].append(value_1083)
                                                                value_1084 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1080, value_1083)
                                                                _stmt_stack[-1].append(value_1084)
                                                                value_1085 = _Cell(value_1084)
                                                                _stmt_stack[-1].append(value_1085)
                                                                value_1086 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1071, value_1085)
                                                                _stmt_stack[-1].append(value_1086)
                                                                raise _Return(value_1086)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1087 = local_t2p_l75_8904cfc5f1_981
                                                        value_1088 = _Cell(value_1087)
                                                        _stmt_stack[-1].append(value_1088)
                                                        value_1089 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1088)
                                                        _stmt_stack[-1].append(value_1089)
                                                        value_1090 = _Cell(value_1089)
                                                        _stmt_stack[-1].append(value_1090)
                                                        value_1091 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1091)
                                                        value_1092 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1090, value_1091)
                                                        _stmt_stack[-1].append(value_1092)
                                                        value_1093 = _Cell(value_1092)
                                                        _stmt_stack[-1].append(value_1093)
                                                        value_1094 = "regex"
                                                        value_1095 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1094,))
                                                        _stmt_stack[-1].append(value_1095)
                                                        value_1096 = _Cell(value_1095)
                                                        _stmt_stack[-1].append(value_1096)
                                                        value_1097 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1093, value_1096)
                                                        value_1098 = value_1097
                                                        value_1099 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1098,))
                                                        _stmt_stack[-1].append(value_1099)
                                                        value_1100 = _Cell(value_1099)
                                                        _stmt_stack[-1].append(value_1100)
                                                        value_1101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1100)
                                                        if value_1101:
                                                            with _roots.heap.statement_context:
                                                                value_1102 = "Ugyldig streng: skal matche mønsteret "
                                                                value_1103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1102,))
                                                                _stmt_stack[-1].append(value_1103)
                                                                value_1104 = _Cell(value_1103)
                                                                _stmt_stack[-1].append(value_1104)
                                                                value_1105 = local_t2p_l75_8904cfc5f1_981
                                                                value_1106 = _Cell(value_1105)
                                                                _stmt_stack[-1].append(value_1106)
                                                                value_1107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1106)
                                                                _stmt_stack[-1].append(value_1107)
                                                                value_1108 = _Cell(value_1107)
                                                                _stmt_stack[-1].append(value_1108)
                                                                value_1109 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_1109)
                                                                value_1110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1108, value_1109)
                                                                _stmt_stack[-1].append(value_1110)
                                                                value_1111 = _Cell(value_1110)
                                                                _stmt_stack[-1].append(value_1111)
                                                                value_1112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1111)
                                                                _stmt_stack[-1].append(value_1112)
                                                                value_1113 = _Cell(value_1112)
                                                                _stmt_stack[-1].append(value_1113)
                                                                value_1114 = ""
                                                                value_1115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1114,))
                                                                _stmt_stack[-1].append(value_1115)
                                                                value_1116 = _Cell(value_1115)
                                                                _stmt_stack[-1].append(value_1116)
                                                                value_1117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1113, value_1116)
                                                                _stmt_stack[-1].append(value_1117)
                                                                value_1118 = _Cell(value_1117)
                                                                _stmt_stack[-1].append(value_1118)
                                                                value_1119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1104, value_1118)
                                                                _stmt_stack[-1].append(value_1119)
                                                                raise _Return(value_1119)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1120 = "Ugyldig "
                                                        value_1121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1120,))
                                                        _stmt_stack[-1].append(value_1121)
                                                        value_1122 = _Cell(value_1121)
                                                        _stmt_stack[-1].append(value_1122)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1123 = local_t2p_l17_abcbcd630c_1.get()
                                                                _stmt_stack[-1].append(value_1123)
                                                                value_1124 = _Cell(value_1123)
                                                                _stmt_stack[-1].append(value_1124)
                                                                value_1125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1124)
                                                                _stmt_stack[-1].append(value_1125)
                                                                value_1126 = _Cell(value_1125)
                                                                _stmt_stack[-1].append(value_1126)
                                                                value_1127 = local_t2p_l75_8904cfc5f1_981
                                                                value_1128 = _Cell(value_1127)
                                                                _stmt_stack[-1].append(value_1128)
                                                                value_1129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1128)
                                                                _stmt_stack[-1].append(value_1129)
                                                                value_1130 = _Cell(value_1129)
                                                                _stmt_stack[-1].append(value_1130)
                                                                value_1131 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1131)
                                                                value_1132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1130, value_1131)
                                                                _stmt_stack[-1].append(value_1132)
                                                                value_1133 = _Cell(value_1132)
                                                                _stmt_stack[-1].append(value_1133)
                                                                value_1134 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1126, value_1133)
                                                                _stmt_stack[-1].append(value_1134)
                                                                local_t2p_l76_7abea40ec6_1134 = value_1134
                                                                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_1134)
                                                            value_1136 = local_t2p_l76_7abea40ec6_1134
                                                            value_1137 = value_1136.tag
                                                            value_1138 = value_1137 == 0
                                                            value_1139 = value_1138
                                                            if not value_1138:
                                                                value_1140 = local_t2p_l76_7abea40ec6_1134
                                                                value_1141 = value_1140.tag
                                                                value_1142 = value_1141 == 1
                                                                value_1139 = value_1142
                                                            if value_1139:
                                                                value_1144 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_1144)
                                                                value_1145 = _Cell(value_1144)
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1145, value_1146)
                                                                _stmt_stack[-1].append(value_1147)
                                                                value_1143 = value_1147
                                                            else:
                                                                value_1148 = local_t2p_l76_7abea40ec6_1134
                                                                value_1143 = value_1148
                                                            value_1149 = _roots.keep(value_1143)
                                                        value_1150 = _Cell(value_1149)
                                                        _stmt_stack[-1].append(value_1150)
                                                        value_1151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1150)
                                                        _stmt_stack[-1].append(value_1151)
                                                        value_1152 = _Cell(value_1151)
                                                        _stmt_stack[-1].append(value_1152)
                                                        value_1153 = ""
                                                        value_1154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1153,))
                                                        _stmt_stack[-1].append(value_1154)
                                                        value_1155 = _Cell(value_1154)
                                                        _stmt_stack[-1].append(value_1155)
                                                        value_1156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1152, value_1155)
                                                        _stmt_stack[-1].append(value_1156)
                                                        value_1157 = _Cell(value_1156)
                                                        _stmt_stack[-1].append(value_1157)
                                                        value_1158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1122, value_1157)
                                                        _stmt_stack[-1].append(value_1158)
                                                        raise _Return(value_1158)
                                        value_978()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1159 = local_t2p_l24_80c640f929_12
                                    value_1160 = value_1159 <= 5
                                    if value_1160:
                                        def value_1161():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1162 = "Ugyldigt tal: skal være deleligt med "
                                                value_1163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1162,))
                                                _stmt_stack[-1].append(value_1163)
                                                value_1164 = _Cell(value_1163)
                                                _stmt_stack[-1].append(value_1164)
                                                value_1165 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1165)
                                                value_1166 = _Cell(value_1165)
                                                _stmt_stack[-1].append(value_1166)
                                                value_1167 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1167)
                                                value_1168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1166, value_1167)
                                                _stmt_stack[-1].append(value_1168)
                                                value_1169 = _Cell(value_1168)
                                                _stmt_stack[-1].append(value_1169)
                                                value_1170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1169)
                                                _stmt_stack[-1].append(value_1170)
                                                value_1171 = _Cell(value_1170)
                                                _stmt_stack[-1].append(value_1171)
                                                value_1172 = ""
                                                value_1173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1172,))
                                                _stmt_stack[-1].append(value_1173)
                                                value_1174 = _Cell(value_1173)
                                                _stmt_stack[-1].append(value_1174)
                                                value_1175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1171, value_1174)
                                                _stmt_stack[-1].append(value_1175)
                                                value_1176 = _Cell(value_1175)
                                                _stmt_stack[-1].append(value_1176)
                                                value_1177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1164, value_1176)
                                                _stmt_stack[-1].append(value_1177)
                                                raise _Return(value_1177)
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
                                        value_1161()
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
                                    value_1178 = local_t2p_l24_80c640f929_12
                                    value_1179 = value_1178 <= 6
                                    if value_1179:
                                        def value_1180():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                value_1181 = ""
                                                value_1182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1181,))
                                                _stmt_stack[-1].append(value_1182)
                                                value_1183 = _Cell(value_1182)
                                                _stmt_stack[-1].append(value_1183)
                                                value_1184 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1184)
                                                value_1185 = _Cell(value_1184)
                                                _stmt_stack[-1].append(value_1185)
                                                value_1186 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1186)
                                                value_1187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1185, value_1186)
                                                _stmt_stack[-1].append(value_1187)
                                                value_1188 = _Cell(value_1187)
                                                _stmt_stack[-1].append(value_1188)
                                                value_1189 = _Cell("length")
                                                _stmt_stack[-1].append(value_1189)
                                                value_1190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1188, value_1189)
                                                _stmt_stack[-1].append(value_1190)
                                                value_1191 = _Cell(value_1190)
                                                _stmt_stack[-1].append(value_1191)
                                                value_1192 = 1.0
                                                value_1193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1192,))
                                                _stmt_stack[-1].append(value_1193)
                                                value_1194 = _Cell(value_1193)
                                                _stmt_stack[-1].append(value_1194)
                                                value_1195 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1195)
                                                value_1196 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1191, value_1194, value_1195)
                                                value_1197 = value_1196
                                                value_1198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1197,))
                                                _stmt_stack[-1].append(value_1198)
                                                value_1199 = _Cell(value_1198)
                                                _stmt_stack[-1].append(value_1199)
                                                value_1200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1199)
                                                if value_1200:
                                                    value_1202 = "Ukendte nøgler"
                                                    value_1203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1202,))
                                                    _stmt_stack[-1].append(value_1203)
                                                    value_1201 = value_1203
                                                else:
                                                    value_1204 = "Ukendt nøgle"
                                                    value_1205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1204,))
                                                    _stmt_stack[-1].append(value_1205)
                                                    value_1201 = value_1205
                                                value_1206 = _Cell(value_1201)
                                                _stmt_stack[-1].append(value_1206)
                                                value_1207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1206)
                                                _stmt_stack[-1].append(value_1207)
                                                value_1208 = _Cell(value_1207)
                                                _stmt_stack[-1].append(value_1208)
                                                value_1209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1183, value_1208)
                                                _stmt_stack[-1].append(value_1209)
                                                value_1210 = _Cell(value_1209)
                                                _stmt_stack[-1].append(value_1210)
                                                value_1211 = ": "
                                                value_1212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1211,))
                                                _stmt_stack[-1].append(value_1212)
                                                value_1213 = _Cell(value_1212)
                                                _stmt_stack[-1].append(value_1213)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1214 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_1214)
                                                        value_1215 = _Cell(value_1214)
                                                        _stmt_stack[-1].append(value_1215)
                                                        value_1216 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1215)
                                                        _stmt_stack[-1].append(value_1216)
                                                        local_t2p_l77_93acd82ba8_1216 = value_1216
                                                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_1216)
                                                    with _roots.heap.statement_context:
                                                        value_1218 = local_t2p_l77_93acd82ba8_1216
                                                        value_1219 = _Cell(value_1218)
                                                        _stmt_stack[-1].append(value_1219)
                                                        value_1220 = "joinValues"
                                                        value_1221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1220,))
                                                        _stmt_stack[-1].append(value_1221)
                                                        value_1222 = _Cell(value_1221)
                                                        _stmt_stack[-1].append(value_1222)
                                                        value_1223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1219, value_1222)
                                                        _stmt_stack[-1].append(value_1223)
                                                        local_t2p_l78_74f2c69a00_1223 = value_1223
                                                        _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_1223)
                                                    with _roots.heap.statement_context:
                                                        value_1225 = local_t2p_l77_93acd82ba8_1216
                                                        value_1226 = _Cell(value_1225)
                                                        _stmt_stack[-1].append(value_1226)
                                                        value_1227 = local_t2p_l78_74f2c69a00_1223
                                                        value_1228 = _Cell(value_1227)
                                                        _stmt_stack[-1].append(value_1228)
                                                        value_1229 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1226, value_1228)
                                                        _stmt_stack[-1].append(value_1229)
                                                        local_t2p_l79_e582939d8a_1229 = value_1229
                                                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_1229)
                                                    value_1231 = local_t2p_l79_e582939d8a_1229
                                                    value_1232 = _Cell(value_1231)
                                                    _stmt_stack[-1].append(value_1232)
                                                    value_1233 = local_t2p_l77_93acd82ba8_1216
                                                    value_1234 = _Cell(value_1233)
                                                    _stmt_stack[-1].append(value_1234)
                                                    value_1235 = local_t2p_l78_74f2c69a00_1223
                                                    value_1236 = _Cell(value_1235)
                                                    _stmt_stack[-1].append(value_1236)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1237 = local_t2p_l22_ac72df1520_6.get()
                                                            _stmt_stack[-1].append(value_1237)
                                                            value_1238 = _Cell(value_1237)
                                                            _stmt_stack[-1].append(value_1238)
                                                            value_1239 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_1239)
                                                            value_1240 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1238, value_1239)
                                                            _stmt_stack[-1].append(value_1240)
                                                            value_1241 = _Cell(value_1240)
                                                            _stmt_stack[-1].append(value_1241)
                                                            value_1242 = ", "
                                                            value_1243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1242,))
                                                            _stmt_stack[-1].append(value_1243)
                                                            value_1244 = _Cell(value_1243)
                                                            _stmt_stack[-1].append(value_1244)
                                                            value_1245 = _roots.keep(_Vector([value_1241, value_1244], 2))
                                                            local_t2p_l80_57d75c6e32_1245 = _roots.bind(_Cell(value_1245))
                                                        value_1247 = _roots.keep(local_t2p_l80_57d75c6e32_1245)
                                                        value_1248 = value_1247
                                                    value_1249 = _Cell(value_1248)
                                                    _stmt_stack[-1].append(value_1249)
                                                    value_1250 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1232, value_1234, value_1236, value_1249)
                                                    _stmt_stack[-1].append(value_1250)
                                                    value_1251 = value_1250
                                                value_1252 = _Cell(value_1251)
                                                _stmt_stack[-1].append(value_1252)
                                                value_1253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1252)
                                                _stmt_stack[-1].append(value_1253)
                                                value_1254 = _Cell(value_1253)
                                                _stmt_stack[-1].append(value_1254)
                                                value_1255 = ""
                                                value_1256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1255,))
                                                _stmt_stack[-1].append(value_1256)
                                                value_1257 = _Cell(value_1256)
                                                _stmt_stack[-1].append(value_1257)
                                                value_1258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1254, value_1257)
                                                _stmt_stack[-1].append(value_1258)
                                                value_1259 = _Cell(value_1258)
                                                _stmt_stack[-1].append(value_1259)
                                                value_1260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1213, value_1259)
                                                _stmt_stack[-1].append(value_1260)
                                                value_1261 = _Cell(value_1260)
                                                _stmt_stack[-1].append(value_1261)
                                                value_1262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1210, value_1261)
                                                _stmt_stack[-1].append(value_1262)
                                                raise _Return(value_1262)
                                        value_1180()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1263 = local_t2p_l24_80c640f929_12
                                    value_1264 = value_1263 <= 7
                                    if value_1264:
                                        def value_1265():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1266 = "Ugyldig nøgle i "
                                                value_1267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1266,))
                                                _stmt_stack[-1].append(value_1267)
                                                value_1268 = _Cell(value_1267)
                                                _stmt_stack[-1].append(value_1268)
                                                value_1269 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1269)
                                                value_1270 = _Cell(value_1269)
                                                _stmt_stack[-1].append(value_1270)
                                                value_1271 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1271)
                                                value_1272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1270, value_1271)
                                                _stmt_stack[-1].append(value_1272)
                                                value_1273 = _Cell(value_1272)
                                                _stmt_stack[-1].append(value_1273)
                                                value_1274 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1273)
                                                _stmt_stack[-1].append(value_1274)
                                                value_1275 = _Cell(value_1274)
                                                _stmt_stack[-1].append(value_1275)
                                                value_1276 = ""
                                                value_1277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1276,))
                                                _stmt_stack[-1].append(value_1277)
                                                value_1278 = _Cell(value_1277)
                                                _stmt_stack[-1].append(value_1278)
                                                value_1279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1275, value_1278)
                                                _stmt_stack[-1].append(value_1279)
                                                value_1280 = _Cell(value_1279)
                                                _stmt_stack[-1].append(value_1280)
                                                value_1281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1268, value_1280)
                                                _stmt_stack[-1].append(value_1281)
                                                raise _Return(value_1281)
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
                                        value_1265()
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
                                    value_1282 = local_t2p_l24_80c640f929_12
                                    value_1283 = value_1282 <= 8
                                    if value_1283:
                                        def value_1284():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1285 = "Ugyldigt input: matcher ingen af de tilladte typer"
                                                value_1286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1285,))
                                                _stmt_stack[-1].append(value_1286)
                                                raise _Return(value_1286)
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
                                        value_1284()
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
                                    value_1287 = local_t2p_l24_80c640f929_12
                                    value_1288 = value_1287 <= 9
                                    if value_1288:
                                        def value_1289():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1290 = "Ugyldig værdi i "
                                                value_1291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1290,))
                                                _stmt_stack[-1].append(value_1291)
                                                value_1292 = _Cell(value_1291)
                                                _stmt_stack[-1].append(value_1292)
                                                value_1293 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1293)
                                                value_1294 = _Cell(value_1293)
                                                _stmt_stack[-1].append(value_1294)
                                                value_1295 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1295)
                                                value_1296 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1294, value_1295)
                                                _stmt_stack[-1].append(value_1296)
                                                value_1297 = _Cell(value_1296)
                                                _stmt_stack[-1].append(value_1297)
                                                value_1298 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1297)
                                                _stmt_stack[-1].append(value_1298)
                                                value_1299 = _Cell(value_1298)
                                                _stmt_stack[-1].append(value_1299)
                                                value_1300 = ""
                                                value_1301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1300,))
                                                _stmt_stack[-1].append(value_1301)
                                                value_1302 = _Cell(value_1301)
                                                _stmt_stack[-1].append(value_1302)
                                                value_1303 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1299, value_1302)
                                                _stmt_stack[-1].append(value_1303)
                                                value_1304 = _Cell(value_1303)
                                                _stmt_stack[-1].append(value_1304)
                                                value_1305 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1292, value_1304)
                                                _stmt_stack[-1].append(value_1305)
                                                raise _Return(value_1305)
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
                                        value_1289()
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
                                    value_1306 = local_t2p_l24_80c640f929_12
                                    value_1307 = value_1306 <= 10
                                    if value_1307:
                                        def value_1308():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1309 = "Ugyldigt input"
                                                value_1310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1309,))
                                                _stmt_stack[-1].append(value_1310)
                                                raise _Return(value_1310)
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
                                        value_1308()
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
                                if value_15.type_key == "_exception_581441ef4a7a2c":
                                    with _roots.heap.scope_context:
                                        local_t2p_l81_ac80d6242e_1310 = _roots.bind(_Cell(value_15.value))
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
                value_1312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1312)
                raise _Return(value_1312)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb = True
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l82_620cd159b2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l83_8862fa430a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l84_b80febd6a6_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l88_53a4f681e3_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l85_d19e62c43f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l86_e42fdd540d_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l88_53a4f681e3_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_a70b967ecc(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76cb0837 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b76cb0837(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b76cb0837"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76cb0837, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76cb0837:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76cb0837 = True
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2,)) as _roots:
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
                local_t2p_l92_887e886a3b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_6)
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
                value_8 = local_t2p_l92_887e886a3b_6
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
                local_t2p_l93_bae8f70828_15 = value_15
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_15)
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
                local_t2p_l94_457d2acd90_19 = value_19
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_19)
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
                local_t2p_l95_83189293b8_23 = value_23
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_23)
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
                value_25 = local_t2p_l92_887e886a3b_6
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
                value_32 = local_t2p_l93_bae8f70828_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_440258da37(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_440258da37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_440258da37), (state, capture0,))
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
                value_42 = local_t2p_l93_bae8f70828_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l96_15cb31a92e_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_44)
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
                        value_46 = local_t2p_l96_15cb31a92e_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("string")
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l97_710aa6b62f_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_49)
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
                                value_51 = local_t2p_l97_710aa6b62f_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("unit")
                                _stmt_stack[-1].append(value_53)
                                value_54 = "tegn"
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
                                value_58 = local_t2p_l97_710aa6b62f_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell("verb")
                                _stmt_stack[-1].append(value_60)
                                value_61 = "havde"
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
                            value_65 = local_t2p_l97_710aa6b62f_49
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
                        value_69 = local_t2p_l96_15cb31a92e_44
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("file")
                        _stmt_stack[-1].append(value_71)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_72)
                                local_t2p_l98_fb80d8a83a_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_72)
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
                                value_74 = local_t2p_l98_fb80d8a83a_72
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("unit")
                                _stmt_stack[-1].append(value_76)
                                value_77 = "bytes"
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
                                value_81 = local_t2p_l98_fb80d8a83a_72
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("verb")
                                _stmt_stack[-1].append(value_83)
                                value_84 = "havde"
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
                            value_88 = local_t2p_l98_fb80d8a83a_72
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
                        value_92 = local_t2p_l96_15cb31a92e_44
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("array")
                        _stmt_stack[-1].append(value_94)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l99_92f082e013_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l99_92f082e013_95)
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
                                value_97 = local_t2p_l99_92f082e013_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("unit")
                                _stmt_stack[-1].append(value_99)
                                value_100 = "elementer"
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
                                value_104 = local_t2p_l99_92f082e013_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell("verb")
                                _stmt_stack[-1].append(value_106)
                                value_107 = "indeholdt"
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
                            value_111 = local_t2p_l99_92f082e013_95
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
                        value_115 = local_t2p_l96_15cb31a92e_44
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("set")
                        _stmt_stack[-1].append(value_117)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l100_b145b592de_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l100_b145b592de_118)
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
                                value_120 = local_t2p_l100_b145b592de_118
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("unit")
                                _stmt_stack[-1].append(value_122)
                                value_123 = "elementer"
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
                                value_127 = local_t2p_l100_b145b592de_118
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell("verb")
                                _stmt_stack[-1].append(value_129)
                                value_130 = "indeholdt"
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
                            value_134 = local_t2p_l100_b145b592de_118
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
                        value_138 = local_t2p_l96_15cb31a92e_44
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("map")
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_141 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l101_11840e347f_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l101_11840e347f_141)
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
                                value_143 = local_t2p_l101_11840e347f_141
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell("unit")
                                _stmt_stack[-1].append(value_145)
                                value_146 = "elementer"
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
                                value_150 = local_t2p_l101_11840e347f_141
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell("verb")
                                _stmt_stack[-1].append(value_152)
                                value_153 = "indeholdt"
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
                            value_157 = local_t2p_l101_11840e347f_141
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
                    value_161 = local_t2p_l96_15cb31a92e_44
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
                value_165 = local_t2p_l94_457d2acd90_19
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l102_cfdbf1cea5_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_167)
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
                        value_169 = local_t2p_l102_cfdbf1cea5_167
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("regex")
                        _stmt_stack[-1].append(value_171)
                        value_172 = "input"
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
                        value_176 = local_t2p_l102_cfdbf1cea5_167
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("email")
                        _stmt_stack[-1].append(value_178)
                        value_179 = "e-mailadresse"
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
                        value_183 = local_t2p_l102_cfdbf1cea5_167
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("url")
                        _stmt_stack[-1].append(value_185)
                        value_186 = "URL"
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
                        value_190 = local_t2p_l102_cfdbf1cea5_167
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell("emoji")
                        _stmt_stack[-1].append(value_192)
                        value_193 = "emoji"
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
                        value_197 = local_t2p_l102_cfdbf1cea5_167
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
                        value_204 = local_t2p_l102_cfdbf1cea5_167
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
                        value_211 = local_t2p_l102_cfdbf1cea5_167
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
                        value_218 = local_t2p_l102_cfdbf1cea5_167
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
                        value_225 = local_t2p_l102_cfdbf1cea5_167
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
                        value_232 = local_t2p_l102_cfdbf1cea5_167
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
                        value_239 = local_t2p_l102_cfdbf1cea5_167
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
                        value_246 = local_t2p_l102_cfdbf1cea5_167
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
                        value_253 = local_t2p_l102_cfdbf1cea5_167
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
                        value_260 = local_t2p_l102_cfdbf1cea5_167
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
                        value_267 = local_t2p_l102_cfdbf1cea5_167
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("datetime")
                        _stmt_stack[-1].append(value_269)
                        value_270 = "ISO dato- og klokkeslæt"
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
                        value_274 = local_t2p_l102_cfdbf1cea5_167
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell("date")
                        _stmt_stack[-1].append(value_276)
                        value_277 = "ISO-dato"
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
                        value_281 = local_t2p_l102_cfdbf1cea5_167
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell("time")
                        _stmt_stack[-1].append(value_283)
                        value_284 = "ISO-klokkeslæt"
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
                        value_288 = local_t2p_l102_cfdbf1cea5_167
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("duration")
                        _stmt_stack[-1].append(value_290)
                        value_291 = "ISO-varighed"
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
                        value_295 = local_t2p_l102_cfdbf1cea5_167
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_297)
                        value_298 = "IPv4-adresse"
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
                        value_302 = local_t2p_l102_cfdbf1cea5_167
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_304)
                        value_305 = "IPv6-adresse"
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
                        value_309 = local_t2p_l102_cfdbf1cea5_167
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("mac")
                        _stmt_stack[-1].append(value_311)
                        value_312 = "MAC-adresse"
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
                        value_316 = local_t2p_l102_cfdbf1cea5_167
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_318)
                        value_319 = "IPv4-spektrum"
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
                        value_323 = local_t2p_l102_cfdbf1cea5_167
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_325)
                        value_326 = "IPv6-spektrum"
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
                        value_330 = local_t2p_l102_cfdbf1cea5_167
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell("base64")
                        _stmt_stack[-1].append(value_332)
                        value_333 = "base64-kodet streng"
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
                        value_337 = local_t2p_l102_cfdbf1cea5_167
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell("base64url")
                        _stmt_stack[-1].append(value_339)
                        value_340 = "base64url-kodet streng"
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
                        value_344 = local_t2p_l102_cfdbf1cea5_167
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("json_string")
                        _stmt_stack[-1].append(value_346)
                        value_347 = "JSON-streng"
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
                        value_351 = local_t2p_l102_cfdbf1cea5_167
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell("e164")
                        _stmt_stack[-1].append(value_353)
                        value_354 = "E.164-nummer"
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
                        value_358 = local_t2p_l102_cfdbf1cea5_167
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_360)
                        value_361 = "kreditkortnummer"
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
                        value_365 = local_t2p_l102_cfdbf1cea5_167
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_367)
                        value_368 = "valutakode"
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
                        value_372 = local_t2p_l102_cfdbf1cea5_167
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
                        value_379 = local_t2p_l102_cfdbf1cea5_167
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
                        value_386 = local_t2p_l102_cfdbf1cea5_167
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_388)
                        value_389 = "input"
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
                    value_393 = local_t2p_l102_cfdbf1cea5_167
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
                value_397 = local_t2p_l95_83189293b8_23
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_399)
                        local_t2p_l103_c6600a5705_399 = value_399
                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_399)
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
                        value_401 = local_t2p_l103_c6600a5705_399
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
                        value_408 = local_t2p_l103_c6600a5705_399
                        value_409 = _Cell(value_408)
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell("string")
                        _stmt_stack[-1].append(value_410)
                        value_411 = "streng"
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
                        value_415 = local_t2p_l103_c6600a5705_399
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell("number")
                        _stmt_stack[-1].append(value_417)
                        value_418 = "tal"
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
                        value_422 = local_t2p_l103_c6600a5705_399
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
                        value_429 = local_t2p_l103_c6600a5705_399
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = _Cell("array")
                        _stmt_stack[-1].append(value_431)
                        value_432 = "liste"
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
                        value_436 = local_t2p_l103_c6600a5705_399
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell("object")
                        _stmt_stack[-1].append(value_438)
                        value_439 = "objekt"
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
                        value_443 = local_t2p_l103_c6600a5705_399
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = _Cell("set")
                        _stmt_stack[-1].append(value_445)
                        value_446 = "sæt"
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
                        value_450 = local_t2p_l103_c6600a5705_399
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell("file")
                        _stmt_stack[-1].append(value_452)
                        value_453 = "fil"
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
                    value_457 = local_t2p_l103_c6600a5705_399
                    value_458 = value_457
                value_459 = _Cell(value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_398, value_459)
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
                value_461 = _Cell("")
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell(1.0)
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Ugyldigt input: forventede instanceof ${issue.expected}, fik ${received}`;\n                }\n                return `Ugyldigt input: forventede ${expected}, fik ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Ugyldig værdi: forventede ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Ugyldigt valg: forventede en af følgende ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing)\n                    return `For stor: forventede ${origin ?? \"value\"} ${sizing.verb} ${adj} ${issue.maximum.toString()} ${sizing.unit ?? \"elementer\"}`;\n                return `For stor: forventede ${origin ?? \"value\"} havde ${adj} ${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing) {\n                    return `For lille: forventede ${origin} ${sizing.verb} ${adj} ${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `For lille: forventede ${origin} havde ${adj} ${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Ugyldig streng: skal starte med \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Ugyldig streng: skal ende med \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Ugyldig streng: skal indeholde \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Ugyldig streng: skal matche mønsteret ${_issue.pattern}`;\n                return `Ugyldig ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Ugyldigt tal: skal være deleligt med ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `${issue.keys.length > 1 ? \"Ukendte nøgler\" : \"Ukendt nøgle\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Ugyldig nøgle i ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Ugyldigt input: matcher ingen af de tilladte typer\";\n            case \"invalid_element\":\n                return `Ugyldig værdi i ${issue.origin}`;\n            default:\n                return `Ugyldigt input`;\n        }\n    }")
                _stmt_stack[-1].append(value_463)
                value_464 = _Cell(False)
                _stmt_stack[-1].append(value_464)
                value_465 = _Cell(True)
                _stmt_stack[-1].append(value_465)
                value_466 = local_t2p_l92_887e886a3b_6
                value_467 = _Cell(value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = local_t2p_l94_457d2acd90_19
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = local_t2p_l95_83189293b8_23
                value_471 = _Cell(value_470)
                _stmt_stack[-1].append(value_471)
                def value_472(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_473 = capture0.get()
                        value_474 = _Cell(value_473)
                        value_475 = capture1.get()
                        value_476 = _Cell(value_475)
                        value_477 = capture2.get()
                        value_478 = _Cell(value_477)
                        return value_472(value_474, value_476, value_478)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d7a1cd9ffb), (state, capture0, capture1, capture2,))
                value_479 = _roots.keep(value_472(value_467, value_469, value_471))
                value_480 = _Cell(value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_461, value_462, value_463, value_464, value_465, value_480)
                _stmt_stack[-1].append(value_481)
                _roots.operands[0].append(value_481)
                return value_481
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
                value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_482)
                return value_482
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_a206ab97ab(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, local_t2p_l107_4e12ac27c8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a206ab97ab"
    with state._heap.frame(state, (local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, local_t2p_l107_4e12ac27c8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l107_4e12ac27c8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l104_7e36effbcb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l105_94afa48e74_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_6b76cb0837(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a85b5f2539 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a85b5f2539(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a85b5f2539"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a85b5f2539, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a85b5f2539:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a85b5f2539 = True
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3,)) as _roots:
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
                        local_t2p_l112_d2555c70f0_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_5)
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
                        value_7 = local_t2p_l112_d2555c70f0_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_6e024cb39f.get()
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
                                local_t2p_l113_2af19f2002_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l113_2af19f2002_17)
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
                    value_27 = local_t2p_l112_d2555c70f0_5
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

def fn____npm_cache_packages_e149b34141797f1bdf_b7e924c1a8(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7e924c1a8"
    with state._heap.frame(state, (local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l117_eddef7ff3e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l114_c1b047f1d0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l115_7d3eede67d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l116_1b5eaeac14_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_a85b5f2539(state, value_6, value_8, value_10, value_12)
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

def fn____npm_cache_packages_e149b34141797f1bdf_c3f1d70c6d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c3f1d70c6d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_04d8fed2c5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04d8fed2c5"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0efcdfd3c3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad81cb0b03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad81cb0b03(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad81cb0b03"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad81cb0b03, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad81cb0b03:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad81cb0b03 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f4ef03f0b2), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9b0507f3a0), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_86a69ede8b), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_9a491a8884(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9a491a8884, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9a491a8884), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3102f904d4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3102f904d4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3102f904d4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3102f904d4, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3102f904d4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3102f904d4 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d362d67a = False
def fn____npm_cache_packages_e149b34141797f1bdf_a1d362d67a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a1d362d67a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d362d67a, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d362d67a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d362d67a = True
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
                        return fn____npm_cache_packages_e149b34141797f1bdf_b7e924c1a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b7e924c1a8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b7e924c1a8), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e8d8c28ab5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e8d8c28ab5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e8d8c28ab5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e8d8c28ab5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e8d8c28ab5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e8d8c28ab5 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_b48e807527(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b48e807527"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_ad81cb0b03(state)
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
