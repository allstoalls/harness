# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_62b695e0e6(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f65735f6a73_s7432705f7377697463685f627265616b5f32313236"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_62b695e0e6._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_62b695e0e6(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c = False
def fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bdddd35ab8.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: { unit: \"caracteres\", verb: \"tener\" },\n        file: { unit: \"bytes\", verb: \"tener\" },\n        array: { unit: \"elementos\", verb: \"tener\" },\n        set: { unit: \"elementos\", verb: \"tener\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"entrada\",\n        email: \"dirección de correo electrónico\",\n        url: \"URL\",\n        emoji: \"emoji\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"fecha y hora ISO\",\n        date: \"fecha ISO\",\n        time: \"hora ISO\",\n        duration: \"duración ISO\",\n        ipv4: \"dirección IPv4\",\n        ipv6: \"dirección IPv6\",\n        mac: \"dirección MAC\",\n        cidrv4: \"rango IPv4\",\n        cidrv6: \"rango IPv6\",\n        base64: \"cadena codificada en base64\",\n        base64url: \"URL codificada en base64\",\n        json_string: \"cadena JSON\",\n        e164: \"número E.164\",\n        credit_card: \"número de tarjeta de crédito\",\n        currency_code: \"código de moneda\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"entrada\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        string: \"texto\",\n        number: \"número\",\n        boolean: \"booleano\",\n        array: \"arreglo\",\n        object: \"objeto\",\n        set: \"conjunto\",\n        file: \"archivo\",\n        date: \"fecha\",\n        bigint: \"número grande\",\n        symbol: \"símbolo\",\n        undefined: \"indefinido\",\n        null: \"nulo\",\n        function: \"función\",\n        map: \"mapa\",\n        record: \"registro\",\n        tuple: \"tupla\",\n        enum: \"enumeración\",\n        union: \"unión\",\n        literal: \"literal\",\n        promise: \"promesa\",\n        void: \"vacío\",\n        never: \"nunca\",\n        unknown: \"desconocido\",\n        any: \"cualquiera\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Entrada inválida: se esperaba instanceof ${issue.expected}, recibido ${received}`;\n                }\n                return `Entrada inválida: se esperaba ${expected}, recibido ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Entrada inválida: se esperaba ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Opción inválida: se esperaba una de ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing)\n                    return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} tuviera ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} fuera ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing) {\n                    return `Demasiado pequeño: se esperaba que ${origin} tuviera ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Demasiado pequeño: se esperaba que ${origin} fuera ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Cadena inválida: debe comenzar con \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Cadena inválida: debe terminar en \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Cadena inválida: debe incluir \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Cadena inválida: debe coincidir con el patrón ${_issue.pattern}`;\n                return `Inválido ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Número inválido: debe ser múltiplo de ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Llave${issue.keys.length > 1 ? \"s\" : \"\"} desconocida${issue.keys.length > 1 ? \"s\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Llave inválida en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            case \"invalid_union\":\n                return \"Entrada inválida\";\n            case \"invalid_element\":\n                return `Valor inválido en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            default:\n                return `Entrada inválida`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44 = False
def fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe0b96c5e = False
def fn____npm_cache_packages_e149b34141797f1bdf_0fe0b96c5e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0fe0b96c5e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe0b96c5e, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe0b96c5e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe0b96c5e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b = False
def fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_a783641f81(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a783641f81, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a783641f81), (state, ))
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

def fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5"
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a5b7e77 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a9a5b7e77(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a9a5b7e77"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a5b7e77, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a5b7e77:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a5b7e77 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa = False
def fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09111166e5(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09111166e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5 = True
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
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218 = True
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
                                                                value_245 = "Entrada inválida: se esperaba instanceof "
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
                                                                value_257 = ", recibido "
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
                                                        value_274 = "Entrada inválida: se esperaba "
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
                                                        value_285 = ", recibido "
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
                                                        value_321 = "Entrada inválida: se esperaba "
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
                                                value_373 = "Opción inválida: se esperaba una de "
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
                                                                value_510 = "Demasiado grande: se esperaba que "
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
                                                                        value_525 = "valor"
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
                                                                value_534 = " tuviera "
                                                                value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_534,))
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = _Cell(value_535)
                                                                _stmt_stack[-1].append(value_536)
                                                                value_537 = local_t2p_l46_1d7e83e9bb_428
                                                                value_538 = _Cell(value_537)
                                                                _stmt_stack[-1].append(value_538)
                                                                value_539 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_538)
                                                                _stmt_stack[-1].append(value_539)
                                                                value_540 = _Cell(value_539)
                                                                _stmt_stack[-1].append(value_540)
                                                                value_541 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_540)
                                                                _stmt_stack[-1].append(value_541)
                                                                value_542 = _Cell(value_541)
                                                                _stmt_stack[-1].append(value_542)
                                                                value_543 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_536, value_542)
                                                                _stmt_stack[-1].append(value_543)
                                                                value_544 = _Cell(value_543)
                                                                _stmt_stack[-1].append(value_544)
                                                                value_545 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_533, value_544)
                                                                _stmt_stack[-1].append(value_545)
                                                                value_546 = _Cell(value_545)
                                                                _stmt_stack[-1].append(value_546)
                                                                value_547 = ""
                                                                value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_547,))
                                                                _stmt_stack[-1].append(value_548)
                                                                value_549 = _Cell(value_548)
                                                                _stmt_stack[-1].append(value_549)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_550 = local_t2p_l22_ac72df1520_6.get()
                                                                        _stmt_stack[-1].append(value_550)
                                                                        value_551 = _Cell(value_550)
                                                                        _stmt_stack[-1].append(value_551)
                                                                        value_552 = _Cell("maximum")
                                                                        _stmt_stack[-1].append(value_552)
                                                                        value_553 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_551, value_552)
                                                                        _stmt_stack[-1].append(value_553)
                                                                        local_t2p_l52_4223434bf1_553 = value_553
                                                                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_553)
                                                                    with _roots.heap.statement_context:
                                                                        value_555 = local_t2p_l52_4223434bf1_553
                                                                        value_556 = _Cell(value_555)
                                                                        _stmt_stack[-1].append(value_556)
                                                                        value_557 = "toString"
                                                                        value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_557,))
                                                                        _stmt_stack[-1].append(value_558)
                                                                        value_559 = _Cell(value_558)
                                                                        _stmt_stack[-1].append(value_559)
                                                                        value_560 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_556, value_559)
                                                                        _stmt_stack[-1].append(value_560)
                                                                        local_t2p_l53_5fc9cb59f5_560 = value_560
                                                                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_560)
                                                                    with _roots.heap.statement_context:
                                                                        value_562 = local_t2p_l52_4223434bf1_553
                                                                        value_563 = _Cell(value_562)
                                                                        _stmt_stack[-1].append(value_563)
                                                                        value_564 = local_t2p_l53_5fc9cb59f5_560
                                                                        value_565 = _Cell(value_564)
                                                                        _stmt_stack[-1].append(value_565)
                                                                        value_566 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_563, value_565)
                                                                        _stmt_stack[-1].append(value_566)
                                                                        local_t2p_l54_0591951947_566 = value_566
                                                                        _roots.scopes[-1].append(local_t2p_l54_0591951947_566)
                                                                    value_568 = local_t2p_l54_0591951947_566
                                                                    value_569 = _Cell(value_568)
                                                                    _stmt_stack[-1].append(value_569)
                                                                    value_570 = local_t2p_l52_4223434bf1_553
                                                                    value_571 = _Cell(value_570)
                                                                    _stmt_stack[-1].append(value_571)
                                                                    value_572 = local_t2p_l53_5fc9cb59f5_560
                                                                    value_573 = _Cell(value_572)
                                                                    _stmt_stack[-1].append(value_573)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_574 = _Vector([], 0)
                                                                            local_t2p_l55_88de113ff7_574 = _roots.bind(_Cell(value_574))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_576 = _roots.keep(local_t2p_l55_88de113ff7_574)
                                                                        value_577 = value_576
                                                                    value_578 = _Cell(value_577)
                                                                    _stmt_stack[-1].append(value_578)
                                                                    value_579 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_569, value_571, value_573, value_578)
                                                                    _stmt_stack[-1].append(value_579)
                                                                    value_580 = value_579
                                                                value_581 = _Cell(value_580)
                                                                _stmt_stack[-1].append(value_581)
                                                                value_582 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_581)
                                                                _stmt_stack[-1].append(value_582)
                                                                value_583 = _Cell(value_582)
                                                                _stmt_stack[-1].append(value_583)
                                                                value_584 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_549, value_583)
                                                                _stmt_stack[-1].append(value_584)
                                                                value_585 = _Cell(value_584)
                                                                _stmt_stack[-1].append(value_585)
                                                                value_586 = " "
                                                                value_587 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_586,))
                                                                _stmt_stack[-1].append(value_587)
                                                                value_588 = _Cell(value_587)
                                                                _stmt_stack[-1].append(value_588)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_589 = local_t2p_l47_e24738c294_432
                                                                        value_590 = _Cell(value_589)
                                                                        _stmt_stack[-1].append(value_590)
                                                                        value_591 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_590)
                                                                        _stmt_stack[-1].append(value_591)
                                                                        value_592 = _Cell(value_591)
                                                                        _stmt_stack[-1].append(value_592)
                                                                        value_593 = _Cell("unit")
                                                                        _stmt_stack[-1].append(value_593)
                                                                        value_594 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_592, value_593)
                                                                        _stmt_stack[-1].append(value_594)
                                                                        local_t2p_l56_3eec12e389_594 = value_594
                                                                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_594)
                                                                    value_596 = local_t2p_l56_3eec12e389_594
                                                                    value_597 = value_596.tag
                                                                    value_598 = value_597 == 0
                                                                    value_599 = value_598
                                                                    if not value_598:
                                                                        value_600 = local_t2p_l56_3eec12e389_594
                                                                        value_601 = value_600.tag
                                                                        value_602 = value_601 == 1
                                                                        value_599 = value_602
                                                                    if value_599:
                                                                        value_604 = "elementos"
                                                                        value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
                                                                        _stmt_stack[-1].append(value_605)
                                                                        value_603 = value_605
                                                                    else:
                                                                        value_606 = local_t2p_l56_3eec12e389_594
                                                                        value_603 = value_606
                                                                    value_607 = _roots.keep(value_603)
                                                                value_608 = _Cell(value_607)
                                                                _stmt_stack[-1].append(value_608)
                                                                value_609 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_608)
                                                                _stmt_stack[-1].append(value_609)
                                                                value_610 = _Cell(value_609)
                                                                _stmt_stack[-1].append(value_610)
                                                                value_611 = ""
                                                                value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_611,))
                                                                _stmt_stack[-1].append(value_612)
                                                                value_613 = _Cell(value_612)
                                                                _stmt_stack[-1].append(value_613)
                                                                value_614 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_610, value_613)
                                                                _stmt_stack[-1].append(value_614)
                                                                value_615 = _Cell(value_614)
                                                                _stmt_stack[-1].append(value_615)
                                                                value_616 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_588, value_615)
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = _Cell(value_616)
                                                                _stmt_stack[-1].append(value_617)
                                                                value_618 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_585, value_617)
                                                                _stmt_stack[-1].append(value_618)
                                                                value_619 = _Cell(value_618)
                                                                _stmt_stack[-1].append(value_619)
                                                                value_620 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_546, value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                raise _Return(value_620)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_621 = "Demasiado grande: se esperaba que "
                                                        value_622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_621,))
                                                        _stmt_stack[-1].append(value_622)
                                                        value_623 = _Cell(value_622)
                                                        _stmt_stack[-1].append(value_623)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_624 = local_t2p_l48_6e13c3f6c3_436
                                                                value_625 = _Cell(value_624)
                                                                _stmt_stack[-1].append(value_625)
                                                                value_626 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_625)
                                                                _stmt_stack[-1].append(value_626)
                                                                local_t2p_l57_b6d032597d_626 = value_626
                                                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_626)
                                                            value_628 = local_t2p_l57_b6d032597d_626
                                                            value_629 = value_628.tag
                                                            value_630 = value_629 == 0
                                                            value_631 = value_630
                                                            if not value_630:
                                                                value_632 = local_t2p_l57_b6d032597d_626
                                                                value_633 = value_632.tag
                                                                value_634 = value_633 == 1
                                                                value_631 = value_634
                                                            if value_631:
                                                                value_636 = "valor"
                                                                value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_636,))
                                                                _stmt_stack[-1].append(value_637)
                                                                value_635 = value_637
                                                            else:
                                                                value_638 = local_t2p_l57_b6d032597d_626
                                                                value_635 = value_638
                                                            value_639 = _roots.keep(value_635)
                                                        value_640 = _Cell(value_639)
                                                        _stmt_stack[-1].append(value_640)
                                                        value_641 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_640)
                                                        _stmt_stack[-1].append(value_641)
                                                        value_642 = _Cell(value_641)
                                                        _stmt_stack[-1].append(value_642)
                                                        value_643 = " fuera "
                                                        value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_643,))
                                                        _stmt_stack[-1].append(value_644)
                                                        value_645 = _Cell(value_644)
                                                        _stmt_stack[-1].append(value_645)
                                                        value_646 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_642, value_645)
                                                        _stmt_stack[-1].append(value_646)
                                                        value_647 = _Cell(value_646)
                                                        _stmt_stack[-1].append(value_647)
                                                        value_648 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_623, value_647)
                                                        _stmt_stack[-1].append(value_648)
                                                        value_649 = _Cell(value_648)
                                                        _stmt_stack[-1].append(value_649)
                                                        value_650 = local_t2p_l46_1d7e83e9bb_428
                                                        value_651 = _Cell(value_650)
                                                        _stmt_stack[-1].append(value_651)
                                                        value_652 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_651)
                                                        _stmt_stack[-1].append(value_652)
                                                        value_653 = _Cell(value_652)
                                                        _stmt_stack[-1].append(value_653)
                                                        value_654 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_653)
                                                        _stmt_stack[-1].append(value_654)
                                                        value_655 = _Cell(value_654)
                                                        _stmt_stack[-1].append(value_655)
                                                        value_656 = ""
                                                        value_657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_656,))
                                                        _stmt_stack[-1].append(value_657)
                                                        value_658 = _Cell(value_657)
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_655, value_658)
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = _Cell(value_659)
                                                        _stmt_stack[-1].append(value_660)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_661 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_661)
                                                                value_662 = _Cell(value_661)
                                                                _stmt_stack[-1].append(value_662)
                                                                value_663 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_663)
                                                                value_664 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_662, value_663)
                                                                _stmt_stack[-1].append(value_664)
                                                                local_t2p_l58_6c79e4146d_664 = value_664
                                                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_664)
                                                            with _roots.heap.statement_context:
                                                                value_666 = local_t2p_l58_6c79e4146d_664
                                                                value_667 = _Cell(value_666)
                                                                _stmt_stack[-1].append(value_667)
                                                                value_668 = "toString"
                                                                value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_668,))
                                                                _stmt_stack[-1].append(value_669)
                                                                value_670 = _Cell(value_669)
                                                                _stmt_stack[-1].append(value_670)
                                                                value_671 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_667, value_670)
                                                                _stmt_stack[-1].append(value_671)
                                                                local_t2p_l59_1390630493_671 = value_671
                                                                _roots.scopes[-1].append(local_t2p_l59_1390630493_671)
                                                            with _roots.heap.statement_context:
                                                                value_673 = local_t2p_l58_6c79e4146d_664
                                                                value_674 = _Cell(value_673)
                                                                _stmt_stack[-1].append(value_674)
                                                                value_675 = local_t2p_l59_1390630493_671
                                                                value_676 = _Cell(value_675)
                                                                _stmt_stack[-1].append(value_676)
                                                                value_677 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_674, value_676)
                                                                _stmt_stack[-1].append(value_677)
                                                                local_t2p_l60_9f8a8b22eb_677 = value_677
                                                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_677)
                                                            value_679 = local_t2p_l60_9f8a8b22eb_677
                                                            value_680 = _Cell(value_679)
                                                            _stmt_stack[-1].append(value_680)
                                                            value_681 = local_t2p_l58_6c79e4146d_664
                                                            value_682 = _Cell(value_681)
                                                            _stmt_stack[-1].append(value_682)
                                                            value_683 = local_t2p_l59_1390630493_671
                                                            value_684 = _Cell(value_683)
                                                            _stmt_stack[-1].append(value_684)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_685 = _Vector([], 0)
                                                                    local_t2p_l61_2f58a2b6a6_685 = _roots.bind(_Cell(value_685))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_687 = _roots.keep(local_t2p_l61_2f58a2b6a6_685)
                                                                value_688 = value_687
                                                            value_689 = _Cell(value_688)
                                                            _stmt_stack[-1].append(value_689)
                                                            value_690 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_680, value_682, value_684, value_689)
                                                            _stmt_stack[-1].append(value_690)
                                                            value_691 = value_690
                                                        value_692 = _Cell(value_691)
                                                        _stmt_stack[-1].append(value_692)
                                                        value_693 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_692)
                                                        _stmt_stack[-1].append(value_693)
                                                        value_694 = _Cell(value_693)
                                                        _stmt_stack[-1].append(value_694)
                                                        value_695 = ""
                                                        value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_695,))
                                                        _stmt_stack[-1].append(value_696)
                                                        value_697 = _Cell(value_696)
                                                        _stmt_stack[-1].append(value_697)
                                                        value_698 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_694, value_697)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = _Cell(value_698)
                                                        _stmt_stack[-1].append(value_699)
                                                        value_700 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_660, value_699)
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = _Cell(value_700)
                                                        _stmt_stack[-1].append(value_701)
                                                        value_702 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_649, value_701)
                                                        _stmt_stack[-1].append(value_702)
                                                        raise _Return(value_702)
                                        value_425()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_703 = local_t2p_l24_80c640f929_12
                                    value_704 = value_703 <= 3
                                    if value_704:
                                        def value_705():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_706 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_706)
                                                        value_707 = _Cell(False)
                                                        _stmt_stack[-1].append(value_707)
                                                        value_708 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_706, value_707)
                                                        _stmt_stack[-1].append(value_708)
                                                        local_t2p_l62_b3013a9588_708 = value_708
                                                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_708)
                                                    with _roots.heap.statement_context:
                                                        value_710 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_710)
                                                        value_711 = _Cell(False)
                                                        _stmt_stack[-1].append(value_711)
                                                        value_712 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_710, value_711)
                                                        _stmt_stack[-1].append(value_712)
                                                        local_t2p_l63_db453540ac_712 = value_712
                                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_712)
                                                    with _roots.heap.statement_context:
                                                        value_714 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_714)
                                                        value_715 = _Cell(False)
                                                        _stmt_stack[-1].append(value_715)
                                                        value_716 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_714, value_715)
                                                        _stmt_stack[-1].append(value_716)
                                                        local_t2p_l64_adcd6ff785_716 = value_716
                                                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_716)
                                                    with _roots.heap.statement_context:
                                                        value_718 = local_t2p_l62_b3013a9588_708
                                                        value_719 = _Cell(value_718)
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = _Cell(value_720)
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_721, value_722)
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = _Cell(value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        value_725 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_724)
                                                        if value_725:
                                                            value_727 = ">="
                                                            value_728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_727,))
                                                            _stmt_stack[-1].append(value_728)
                                                            value_726 = value_728
                                                        else:
                                                            value_729 = ">"
                                                            value_730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_729,))
                                                            _stmt_stack[-1].append(value_730)
                                                            value_726 = value_730
                                                        value_731 = _Cell(value_726)
                                                        _stmt_stack[-1].append(value_731)
                                                        value_732 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_719, value_731)
                                                    with _roots.heap.statement_context:
                                                        value_733 = local_t2p_l63_db453540ac_712
                                                        value_734 = _Cell(value_733)
                                                        _stmt_stack[-1].append(value_734)
                                                        value_735 = local_t2p_l16_0ee134e0ea_0.get()
                                                        _stmt_stack[-1].append(value_735)
                                                        value_736 = _Cell(value_735)
                                                        _stmt_stack[-1].append(value_736)
                                                        value_737 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_736)
                                                        _stmt_stack[-1].append(value_737)
                                                        value_738 = _Cell(value_737)
                                                        _stmt_stack[-1].append(value_738)
                                                        value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_739)
                                                        value_740 = _Cell(value_739)
                                                        _stmt_stack[-1].append(value_740)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_741 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_741)
                                                                value_742 = _Cell(value_741)
                                                                _stmt_stack[-1].append(value_742)
                                                                value_743 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_743)
                                                                value_744 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_742, value_743)
                                                                _stmt_stack[-1].append(value_744)
                                                                value_745 = _Cell(value_744)
                                                                _stmt_stack[-1].append(value_745)
                                                                value_746 = _roots.keep(_Vector([value_745], 1))
                                                                local_t2p_l65_f9c133897b_746 = _roots.bind(_Cell(value_746))
                                                            value_748 = _roots.keep(local_t2p_l65_f9c133897b_746)
                                                            value_749 = value_748
                                                        value_750 = _Cell(value_749)
                                                        _stmt_stack[-1].append(value_750)
                                                        value_751 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = _Cell(True)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_738, value_740, value_750, value_751, value_752)
                                                        _stmt_stack[-1].append(value_753)
                                                        value_754 = _Cell(value_753)
                                                        _stmt_stack[-1].append(value_754)
                                                        value_755 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_734, value_754)
                                                    with _roots.heap.statement_context:
                                                        value_756 = local_t2p_l64_adcd6ff785_716
                                                        value_757 = _Cell(value_756)
                                                        _stmt_stack[-1].append(value_757)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_758 = local_t2p_l18_8601e4b9fd_2.get()
                                                                _stmt_stack[-1].append(value_758)
                                                                value_759 = _Cell(value_758)
                                                                _stmt_stack[-1].append(value_759)
                                                                value_760 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_759)
                                                                _stmt_stack[-1].append(value_760)
                                                                value_761 = _Cell(value_760)
                                                                _stmt_stack[-1].append(value_761)
                                                                value_762 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_762)
                                                                value_763 = _Cell(value_762)
                                                                _stmt_stack[-1].append(value_763)
                                                                value_764 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_764)
                                                                value_765 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_763, value_764)
                                                                _stmt_stack[-1].append(value_765)
                                                                value_766 = _Cell(value_765)
                                                                _stmt_stack[-1].append(value_766)
                                                                value_767 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_761, value_766)
                                                                _stmt_stack[-1].append(value_767)
                                                                local_t2p_l66_5e235f308e_767 = value_767
                                                                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_767)
                                                            value_769 = local_t2p_l66_5e235f308e_767
                                                            value_770 = value_769.tag
                                                            value_771 = value_770 == 0
                                                            value_772 = value_771
                                                            if not value_771:
                                                                value_773 = local_t2p_l66_5e235f308e_767
                                                                value_774 = value_773.tag
                                                                value_775 = value_774 == 1
                                                                value_772 = value_775
                                                            if value_772:
                                                                value_777 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_777)
                                                                value_778 = _Cell(value_777)
                                                                _stmt_stack[-1].append(value_778)
                                                                value_779 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_779)
                                                                value_780 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_778, value_779)
                                                                _stmt_stack[-1].append(value_780)
                                                                value_776 = value_780
                                                            else:
                                                                value_781 = local_t2p_l66_5e235f308e_767
                                                                value_776 = value_781
                                                            value_782 = _roots.keep(value_776)
                                                        value_783 = _Cell(value_782)
                                                        _stmt_stack[-1].append(value_783)
                                                        value_784 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_757, value_783)
                                                    with _roots.heap.statement_context:
                                                        value_785 = local_t2p_l63_db453540ac_712
                                                        value_786 = _Cell(value_785)
                                                        _stmt_stack[-1].append(value_786)
                                                        value_787 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_786)
                                                        _stmt_stack[-1].append(value_787)
                                                        value_788 = _Cell(value_787)
                                                        _stmt_stack[-1].append(value_788)
                                                        value_789 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_788)
                                                        if value_789:
                                                            with _roots.heap.statement_context:
                                                                value_790 = "Demasiado pequeño: se esperaba que "
                                                                value_791 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_790,))
                                                                _stmt_stack[-1].append(value_791)
                                                                value_792 = _Cell(value_791)
                                                                _stmt_stack[-1].append(value_792)
                                                                value_793 = local_t2p_l64_adcd6ff785_716
                                                                value_794 = _Cell(value_793)
                                                                _stmt_stack[-1].append(value_794)
                                                                value_795 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_794)
                                                                _stmt_stack[-1].append(value_795)
                                                                value_796 = _Cell(value_795)
                                                                _stmt_stack[-1].append(value_796)
                                                                value_797 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_796)
                                                                _stmt_stack[-1].append(value_797)
                                                                value_798 = _Cell(value_797)
                                                                _stmt_stack[-1].append(value_798)
                                                                value_799 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_792, value_798)
                                                                _stmt_stack[-1].append(value_799)
                                                                value_800 = _Cell(value_799)
                                                                _stmt_stack[-1].append(value_800)
                                                                value_801 = " tuviera "
                                                                value_802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_801,))
                                                                _stmt_stack[-1].append(value_802)
                                                                value_803 = _Cell(value_802)
                                                                _stmt_stack[-1].append(value_803)
                                                                value_804 = local_t2p_l62_b3013a9588_708
                                                                value_805 = _Cell(value_804)
                                                                _stmt_stack[-1].append(value_805)
                                                                value_806 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_805)
                                                                _stmt_stack[-1].append(value_806)
                                                                value_807 = _Cell(value_806)
                                                                _stmt_stack[-1].append(value_807)
                                                                value_808 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_807)
                                                                _stmt_stack[-1].append(value_808)
                                                                value_809 = _Cell(value_808)
                                                                _stmt_stack[-1].append(value_809)
                                                                value_810 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_803, value_809)
                                                                _stmt_stack[-1].append(value_810)
                                                                value_811 = _Cell(value_810)
                                                                _stmt_stack[-1].append(value_811)
                                                                value_812 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_800, value_811)
                                                                _stmt_stack[-1].append(value_812)
                                                                value_813 = _Cell(value_812)
                                                                _stmt_stack[-1].append(value_813)
                                                                value_814 = ""
                                                                value_815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_814,))
                                                                _stmt_stack[-1].append(value_815)
                                                                value_816 = _Cell(value_815)
                                                                _stmt_stack[-1].append(value_816)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_817 = local_t2p_l22_ac72df1520_6.get()
                                                                        _stmt_stack[-1].append(value_817)
                                                                        value_818 = _Cell(value_817)
                                                                        _stmt_stack[-1].append(value_818)
                                                                        value_819 = _Cell("minimum")
                                                                        _stmt_stack[-1].append(value_819)
                                                                        value_820 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_818, value_819)
                                                                        _stmt_stack[-1].append(value_820)
                                                                        local_t2p_l67_c324e1f797_820 = value_820
                                                                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_820)
                                                                    with _roots.heap.statement_context:
                                                                        value_822 = local_t2p_l67_c324e1f797_820
                                                                        value_823 = _Cell(value_822)
                                                                        _stmt_stack[-1].append(value_823)
                                                                        value_824 = "toString"
                                                                        value_825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_824,))
                                                                        _stmt_stack[-1].append(value_825)
                                                                        value_826 = _Cell(value_825)
                                                                        _stmt_stack[-1].append(value_826)
                                                                        value_827 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_823, value_826)
                                                                        _stmt_stack[-1].append(value_827)
                                                                        local_t2p_l68_7c1e8a52bd_827 = value_827
                                                                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_827)
                                                                    with _roots.heap.statement_context:
                                                                        value_829 = local_t2p_l67_c324e1f797_820
                                                                        value_830 = _Cell(value_829)
                                                                        _stmt_stack[-1].append(value_830)
                                                                        value_831 = local_t2p_l68_7c1e8a52bd_827
                                                                        value_832 = _Cell(value_831)
                                                                        _stmt_stack[-1].append(value_832)
                                                                        value_833 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_830, value_832)
                                                                        _stmt_stack[-1].append(value_833)
                                                                        local_t2p_l69_b7c6e616fa_833 = value_833
                                                                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_833)
                                                                    value_835 = local_t2p_l69_b7c6e616fa_833
                                                                    value_836 = _Cell(value_835)
                                                                    _stmt_stack[-1].append(value_836)
                                                                    value_837 = local_t2p_l67_c324e1f797_820
                                                                    value_838 = _Cell(value_837)
                                                                    _stmt_stack[-1].append(value_838)
                                                                    value_839 = local_t2p_l68_7c1e8a52bd_827
                                                                    value_840 = _Cell(value_839)
                                                                    _stmt_stack[-1].append(value_840)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_841 = _Vector([], 0)
                                                                            local_t2p_l70_df915044d4_841 = _roots.bind(_Cell(value_841))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_843 = _roots.keep(local_t2p_l70_df915044d4_841)
                                                                        value_844 = value_843
                                                                    value_845 = _Cell(value_844)
                                                                    _stmt_stack[-1].append(value_845)
                                                                    value_846 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_836, value_838, value_840, value_845)
                                                                    _stmt_stack[-1].append(value_846)
                                                                    value_847 = value_846
                                                                value_848 = _Cell(value_847)
                                                                _stmt_stack[-1].append(value_848)
                                                                value_849 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_848)
                                                                _stmt_stack[-1].append(value_849)
                                                                value_850 = _Cell(value_849)
                                                                _stmt_stack[-1].append(value_850)
                                                                value_851 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_816, value_850)
                                                                _stmt_stack[-1].append(value_851)
                                                                value_852 = _Cell(value_851)
                                                                _stmt_stack[-1].append(value_852)
                                                                value_853 = " "
                                                                value_854 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_853,))
                                                                _stmt_stack[-1].append(value_854)
                                                                value_855 = _Cell(value_854)
                                                                _stmt_stack[-1].append(value_855)
                                                                value_856 = local_t2p_l63_db453540ac_712
                                                                value_857 = _Cell(value_856)
                                                                _stmt_stack[-1].append(value_857)
                                                                value_858 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_857)
                                                                _stmt_stack[-1].append(value_858)
                                                                value_859 = _Cell(value_858)
                                                                _stmt_stack[-1].append(value_859)
                                                                value_860 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_860)
                                                                value_861 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_859, value_860)
                                                                _stmt_stack[-1].append(value_861)
                                                                value_862 = _Cell(value_861)
                                                                _stmt_stack[-1].append(value_862)
                                                                value_863 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_862)
                                                                _stmt_stack[-1].append(value_863)
                                                                value_864 = _Cell(value_863)
                                                                _stmt_stack[-1].append(value_864)
                                                                value_865 = ""
                                                                value_866 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_865,))
                                                                _stmt_stack[-1].append(value_866)
                                                                value_867 = _Cell(value_866)
                                                                _stmt_stack[-1].append(value_867)
                                                                value_868 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_864, value_867)
                                                                _stmt_stack[-1].append(value_868)
                                                                value_869 = _Cell(value_868)
                                                                _stmt_stack[-1].append(value_869)
                                                                value_870 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_855, value_869)
                                                                _stmt_stack[-1].append(value_870)
                                                                value_871 = _Cell(value_870)
                                                                _stmt_stack[-1].append(value_871)
                                                                value_872 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_852, value_871)
                                                                _stmt_stack[-1].append(value_872)
                                                                value_873 = _Cell(value_872)
                                                                _stmt_stack[-1].append(value_873)
                                                                value_874 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_813, value_873)
                                                                _stmt_stack[-1].append(value_874)
                                                                raise _Return(value_874)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_875 = "Demasiado pequeño: se esperaba que "
                                                        value_876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_875,))
                                                        _stmt_stack[-1].append(value_876)
                                                        value_877 = _Cell(value_876)
                                                        _stmt_stack[-1].append(value_877)
                                                        value_878 = local_t2p_l64_adcd6ff785_716
                                                        value_879 = _Cell(value_878)
                                                        _stmt_stack[-1].append(value_879)
                                                        value_880 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_879)
                                                        _stmt_stack[-1].append(value_880)
                                                        value_881 = _Cell(value_880)
                                                        _stmt_stack[-1].append(value_881)
                                                        value_882 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_881)
                                                        _stmt_stack[-1].append(value_882)
                                                        value_883 = _Cell(value_882)
                                                        _stmt_stack[-1].append(value_883)
                                                        value_884 = " fuera "
                                                        value_885 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_884,))
                                                        _stmt_stack[-1].append(value_885)
                                                        value_886 = _Cell(value_885)
                                                        _stmt_stack[-1].append(value_886)
                                                        value_887 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_883, value_886)
                                                        _stmt_stack[-1].append(value_887)
                                                        value_888 = _Cell(value_887)
                                                        _stmt_stack[-1].append(value_888)
                                                        value_889 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_877, value_888)
                                                        _stmt_stack[-1].append(value_889)
                                                        value_890 = _Cell(value_889)
                                                        _stmt_stack[-1].append(value_890)
                                                        value_891 = local_t2p_l62_b3013a9588_708
                                                        value_892 = _Cell(value_891)
                                                        _stmt_stack[-1].append(value_892)
                                                        value_893 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_892)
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
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_902 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_902)
                                                                value_903 = _Cell(value_902)
                                                                _stmt_stack[-1].append(value_903)
                                                                value_904 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_904)
                                                                value_905 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_903, value_904)
                                                                _stmt_stack[-1].append(value_905)
                                                                local_t2p_l71_410ee583b3_905 = value_905
                                                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_905)
                                                            with _roots.heap.statement_context:
                                                                value_907 = local_t2p_l71_410ee583b3_905
                                                                value_908 = _Cell(value_907)
                                                                _stmt_stack[-1].append(value_908)
                                                                value_909 = "toString"
                                                                value_910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_909,))
                                                                _stmt_stack[-1].append(value_910)
                                                                value_911 = _Cell(value_910)
                                                                _stmt_stack[-1].append(value_911)
                                                                value_912 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_908, value_911)
                                                                _stmt_stack[-1].append(value_912)
                                                                local_t2p_l72_8a8b358134_912 = value_912
                                                                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_912)
                                                            with _roots.heap.statement_context:
                                                                value_914 = local_t2p_l71_410ee583b3_905
                                                                value_915 = _Cell(value_914)
                                                                _stmt_stack[-1].append(value_915)
                                                                value_916 = local_t2p_l72_8a8b358134_912
                                                                value_917 = _Cell(value_916)
                                                                _stmt_stack[-1].append(value_917)
                                                                value_918 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_915, value_917)
                                                                _stmt_stack[-1].append(value_918)
                                                                local_t2p_l73_0c46b7f83c_918 = value_918
                                                                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_918)
                                                            value_920 = local_t2p_l73_0c46b7f83c_918
                                                            value_921 = _Cell(value_920)
                                                            _stmt_stack[-1].append(value_921)
                                                            value_922 = local_t2p_l71_410ee583b3_905
                                                            value_923 = _Cell(value_922)
                                                            _stmt_stack[-1].append(value_923)
                                                            value_924 = local_t2p_l72_8a8b358134_912
                                                            value_925 = _Cell(value_924)
                                                            _stmt_stack[-1].append(value_925)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_926 = _Vector([], 0)
                                                                    local_t2p_l74_dfd2936577_926 = _roots.bind(_Cell(value_926))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_928 = _roots.keep(local_t2p_l74_dfd2936577_926)
                                                                value_929 = value_928
                                                            value_930 = _Cell(value_929)
                                                            _stmt_stack[-1].append(value_930)
                                                            value_931 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_921, value_923, value_925, value_930)
                                                            _stmt_stack[-1].append(value_931)
                                                            value_932 = value_931
                                                        value_933 = _Cell(value_932)
                                                        _stmt_stack[-1].append(value_933)
                                                        value_934 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_933)
                                                        _stmt_stack[-1].append(value_934)
                                                        value_935 = _Cell(value_934)
                                                        _stmt_stack[-1].append(value_935)
                                                        value_936 = ""
                                                        value_937 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_936,))
                                                        _stmt_stack[-1].append(value_937)
                                                        value_938 = _Cell(value_937)
                                                        _stmt_stack[-1].append(value_938)
                                                        value_939 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_935, value_938)
                                                        _stmt_stack[-1].append(value_939)
                                                        value_940 = _Cell(value_939)
                                                        _stmt_stack[-1].append(value_940)
                                                        value_941 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_901, value_940)
                                                        _stmt_stack[-1].append(value_941)
                                                        value_942 = _Cell(value_941)
                                                        _stmt_stack[-1].append(value_942)
                                                        value_943 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_890, value_942)
                                                        _stmt_stack[-1].append(value_943)
                                                        raise _Return(value_943)
                                        value_705()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_944 = local_t2p_l24_80c640f929_12
                                    value_945 = value_944 <= 4
                                    if value_945:
                                        def value_946():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_947 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_947)
                                                        value_948 = _Cell(False)
                                                        _stmt_stack[-1].append(value_948)
                                                        value_949 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_947, value_948)
                                                        _stmt_stack[-1].append(value_949)
                                                        local_t2p_l75_8904cfc5f1_949 = value_949
                                                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_949)
                                                    with _roots.heap.statement_context:
                                                        value_951 = local_t2p_l75_8904cfc5f1_949
                                                        value_952 = _Cell(value_951)
                                                        _stmt_stack[-1].append(value_952)
                                                        value_953 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = _Cell(value_953)
                                                        _stmt_stack[-1].append(value_954)
                                                        value_955 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_952, value_954)
                                                    with _roots.heap.statement_context:
                                                        value_956 = local_t2p_l75_8904cfc5f1_949
                                                        value_957 = _Cell(value_956)
                                                        _stmt_stack[-1].append(value_957)
                                                        value_958 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_957)
                                                        _stmt_stack[-1].append(value_958)
                                                        value_959 = _Cell(value_958)
                                                        _stmt_stack[-1].append(value_959)
                                                        value_960 = _Cell("format")
                                                        _stmt_stack[-1].append(value_960)
                                                        value_961 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_959, value_960)
                                                        _stmt_stack[-1].append(value_961)
                                                        value_962 = _Cell(value_961)
                                                        _stmt_stack[-1].append(value_962)
                                                        value_963 = "starts_with"
                                                        value_964 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_963,))
                                                        _stmt_stack[-1].append(value_964)
                                                        value_965 = _Cell(value_964)
                                                        _stmt_stack[-1].append(value_965)
                                                        value_966 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_962, value_965)
                                                        value_967 = value_966
                                                        value_968 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_967,))
                                                        _stmt_stack[-1].append(value_968)
                                                        value_969 = _Cell(value_968)
                                                        _stmt_stack[-1].append(value_969)
                                                        value_970 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_969)
                                                        if value_970:
                                                            with _roots.heap.statement_context:
                                                                value_971 = "Cadena inválida: debe comenzar con \""
                                                                value_972 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_971,))
                                                                _stmt_stack[-1].append(value_972)
                                                                value_973 = _Cell(value_972)
                                                                _stmt_stack[-1].append(value_973)
                                                                value_974 = local_t2p_l75_8904cfc5f1_949
                                                                value_975 = _Cell(value_974)
                                                                _stmt_stack[-1].append(value_975)
                                                                value_976 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_975)
                                                                _stmt_stack[-1].append(value_976)
                                                                value_977 = _Cell(value_976)
                                                                _stmt_stack[-1].append(value_977)
                                                                value_978 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_978)
                                                                value_979 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_977, value_978)
                                                                _stmt_stack[-1].append(value_979)
                                                                value_980 = _Cell(value_979)
                                                                _stmt_stack[-1].append(value_980)
                                                                value_981 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_980)
                                                                _stmt_stack[-1].append(value_981)
                                                                value_982 = _Cell(value_981)
                                                                _stmt_stack[-1].append(value_982)
                                                                value_983 = "\""
                                                                value_984 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_983,))
                                                                _stmt_stack[-1].append(value_984)
                                                                value_985 = _Cell(value_984)
                                                                _stmt_stack[-1].append(value_985)
                                                                value_986 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_982, value_985)
                                                                _stmt_stack[-1].append(value_986)
                                                                value_987 = _Cell(value_986)
                                                                _stmt_stack[-1].append(value_987)
                                                                value_988 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_973, value_987)
                                                                _stmt_stack[-1].append(value_988)
                                                                raise _Return(value_988)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_989 = local_t2p_l75_8904cfc5f1_949
                                                        value_990 = _Cell(value_989)
                                                        _stmt_stack[-1].append(value_990)
                                                        value_991 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_990)
                                                        _stmt_stack[-1].append(value_991)
                                                        value_992 = _Cell(value_991)
                                                        _stmt_stack[-1].append(value_992)
                                                        value_993 = _Cell("format")
                                                        _stmt_stack[-1].append(value_993)
                                                        value_994 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_992, value_993)
                                                        _stmt_stack[-1].append(value_994)
                                                        value_995 = _Cell(value_994)
                                                        _stmt_stack[-1].append(value_995)
                                                        value_996 = "ends_with"
                                                        value_997 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_996,))
                                                        _stmt_stack[-1].append(value_997)
                                                        value_998 = _Cell(value_997)
                                                        _stmt_stack[-1].append(value_998)
                                                        value_999 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_995, value_998)
                                                        value_1000 = value_999
                                                        value_1001 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1000,))
                                                        _stmt_stack[-1].append(value_1001)
                                                        value_1002 = _Cell(value_1001)
                                                        _stmt_stack[-1].append(value_1002)
                                                        value_1003 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1002)
                                                        if value_1003:
                                                            with _roots.heap.statement_context:
                                                                value_1004 = "Cadena inválida: debe terminar en \""
                                                                value_1005 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1004,))
                                                                _stmt_stack[-1].append(value_1005)
                                                                value_1006 = _Cell(value_1005)
                                                                _stmt_stack[-1].append(value_1006)
                                                                value_1007 = local_t2p_l75_8904cfc5f1_949
                                                                value_1008 = _Cell(value_1007)
                                                                _stmt_stack[-1].append(value_1008)
                                                                value_1009 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1008)
                                                                _stmt_stack[-1].append(value_1009)
                                                                value_1010 = _Cell(value_1009)
                                                                _stmt_stack[-1].append(value_1010)
                                                                value_1011 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_1011)
                                                                value_1012 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1010, value_1011)
                                                                _stmt_stack[-1].append(value_1012)
                                                                value_1013 = _Cell(value_1012)
                                                                _stmt_stack[-1].append(value_1013)
                                                                value_1014 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1013)
                                                                _stmt_stack[-1].append(value_1014)
                                                                value_1015 = _Cell(value_1014)
                                                                _stmt_stack[-1].append(value_1015)
                                                                value_1016 = "\""
                                                                value_1017 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1016,))
                                                                _stmt_stack[-1].append(value_1017)
                                                                value_1018 = _Cell(value_1017)
                                                                _stmt_stack[-1].append(value_1018)
                                                                value_1019 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1015, value_1018)
                                                                _stmt_stack[-1].append(value_1019)
                                                                value_1020 = _Cell(value_1019)
                                                                _stmt_stack[-1].append(value_1020)
                                                                value_1021 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1006, value_1020)
                                                                _stmt_stack[-1].append(value_1021)
                                                                raise _Return(value_1021)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1022 = local_t2p_l75_8904cfc5f1_949
                                                        value_1023 = _Cell(value_1022)
                                                        _stmt_stack[-1].append(value_1023)
                                                        value_1024 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1023)
                                                        _stmt_stack[-1].append(value_1024)
                                                        value_1025 = _Cell(value_1024)
                                                        _stmt_stack[-1].append(value_1025)
                                                        value_1026 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1026)
                                                        value_1027 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1025, value_1026)
                                                        _stmt_stack[-1].append(value_1027)
                                                        value_1028 = _Cell(value_1027)
                                                        _stmt_stack[-1].append(value_1028)
                                                        value_1029 = "includes"
                                                        value_1030 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1029,))
                                                        _stmt_stack[-1].append(value_1030)
                                                        value_1031 = _Cell(value_1030)
                                                        _stmt_stack[-1].append(value_1031)
                                                        value_1032 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1028, value_1031)
                                                        value_1033 = value_1032
                                                        value_1034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1033,))
                                                        _stmt_stack[-1].append(value_1034)
                                                        value_1035 = _Cell(value_1034)
                                                        _stmt_stack[-1].append(value_1035)
                                                        value_1036 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1035)
                                                        if value_1036:
                                                            with _roots.heap.statement_context:
                                                                value_1037 = "Cadena inválida: debe incluir \""
                                                                value_1038 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1037,))
                                                                _stmt_stack[-1].append(value_1038)
                                                                value_1039 = _Cell(value_1038)
                                                                _stmt_stack[-1].append(value_1039)
                                                                value_1040 = local_t2p_l75_8904cfc5f1_949
                                                                value_1041 = _Cell(value_1040)
                                                                _stmt_stack[-1].append(value_1041)
                                                                value_1042 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1041)
                                                                _stmt_stack[-1].append(value_1042)
                                                                value_1043 = _Cell(value_1042)
                                                                _stmt_stack[-1].append(value_1043)
                                                                value_1044 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_1044)
                                                                value_1045 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1043, value_1044)
                                                                _stmt_stack[-1].append(value_1045)
                                                                value_1046 = _Cell(value_1045)
                                                                _stmt_stack[-1].append(value_1046)
                                                                value_1047 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1046)
                                                                _stmt_stack[-1].append(value_1047)
                                                                value_1048 = _Cell(value_1047)
                                                                _stmt_stack[-1].append(value_1048)
                                                                value_1049 = "\""
                                                                value_1050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1049,))
                                                                _stmt_stack[-1].append(value_1050)
                                                                value_1051 = _Cell(value_1050)
                                                                _stmt_stack[-1].append(value_1051)
                                                                value_1052 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1048, value_1051)
                                                                _stmt_stack[-1].append(value_1052)
                                                                value_1053 = _Cell(value_1052)
                                                                _stmt_stack[-1].append(value_1053)
                                                                value_1054 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1039, value_1053)
                                                                _stmt_stack[-1].append(value_1054)
                                                                raise _Return(value_1054)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1055 = local_t2p_l75_8904cfc5f1_949
                                                        value_1056 = _Cell(value_1055)
                                                        _stmt_stack[-1].append(value_1056)
                                                        value_1057 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1056)
                                                        _stmt_stack[-1].append(value_1057)
                                                        value_1058 = _Cell(value_1057)
                                                        _stmt_stack[-1].append(value_1058)
                                                        value_1059 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1059)
                                                        value_1060 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1058, value_1059)
                                                        _stmt_stack[-1].append(value_1060)
                                                        value_1061 = _Cell(value_1060)
                                                        _stmt_stack[-1].append(value_1061)
                                                        value_1062 = "regex"
                                                        value_1063 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1062,))
                                                        _stmt_stack[-1].append(value_1063)
                                                        value_1064 = _Cell(value_1063)
                                                        _stmt_stack[-1].append(value_1064)
                                                        value_1065 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1061, value_1064)
                                                        value_1066 = value_1065
                                                        value_1067 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1066,))
                                                        _stmt_stack[-1].append(value_1067)
                                                        value_1068 = _Cell(value_1067)
                                                        _stmt_stack[-1].append(value_1068)
                                                        value_1069 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1068)
                                                        if value_1069:
                                                            with _roots.heap.statement_context:
                                                                value_1070 = "Cadena inválida: debe coincidir con el patrón "
                                                                value_1071 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1070,))
                                                                _stmt_stack[-1].append(value_1071)
                                                                value_1072 = _Cell(value_1071)
                                                                _stmt_stack[-1].append(value_1072)
                                                                value_1073 = local_t2p_l75_8904cfc5f1_949
                                                                value_1074 = _Cell(value_1073)
                                                                _stmt_stack[-1].append(value_1074)
                                                                value_1075 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1074)
                                                                _stmt_stack[-1].append(value_1075)
                                                                value_1076 = _Cell(value_1075)
                                                                _stmt_stack[-1].append(value_1076)
                                                                value_1077 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_1077)
                                                                value_1078 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1076, value_1077)
                                                                _stmt_stack[-1].append(value_1078)
                                                                value_1079 = _Cell(value_1078)
                                                                _stmt_stack[-1].append(value_1079)
                                                                value_1080 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1079)
                                                                _stmt_stack[-1].append(value_1080)
                                                                value_1081 = _Cell(value_1080)
                                                                _stmt_stack[-1].append(value_1081)
                                                                value_1082 = ""
                                                                value_1083 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1082,))
                                                                _stmt_stack[-1].append(value_1083)
                                                                value_1084 = _Cell(value_1083)
                                                                _stmt_stack[-1].append(value_1084)
                                                                value_1085 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1081, value_1084)
                                                                _stmt_stack[-1].append(value_1085)
                                                                value_1086 = _Cell(value_1085)
                                                                _stmt_stack[-1].append(value_1086)
                                                                value_1087 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1072, value_1086)
                                                                _stmt_stack[-1].append(value_1087)
                                                                raise _Return(value_1087)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1088 = "Inválido "
                                                        value_1089 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1088,))
                                                        _stmt_stack[-1].append(value_1089)
                                                        value_1090 = _Cell(value_1089)
                                                        _stmt_stack[-1].append(value_1090)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1091 = local_t2p_l17_abcbcd630c_1.get()
                                                                _stmt_stack[-1].append(value_1091)
                                                                value_1092 = _Cell(value_1091)
                                                                _stmt_stack[-1].append(value_1092)
                                                                value_1093 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1092)
                                                                _stmt_stack[-1].append(value_1093)
                                                                value_1094 = _Cell(value_1093)
                                                                _stmt_stack[-1].append(value_1094)
                                                                value_1095 = local_t2p_l75_8904cfc5f1_949
                                                                value_1096 = _Cell(value_1095)
                                                                _stmt_stack[-1].append(value_1096)
                                                                value_1097 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1096)
                                                                _stmt_stack[-1].append(value_1097)
                                                                value_1098 = _Cell(value_1097)
                                                                _stmt_stack[-1].append(value_1098)
                                                                value_1099 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1099)
                                                                value_1100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1098, value_1099)
                                                                _stmt_stack[-1].append(value_1100)
                                                                value_1101 = _Cell(value_1100)
                                                                _stmt_stack[-1].append(value_1101)
                                                                value_1102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1094, value_1101)
                                                                _stmt_stack[-1].append(value_1102)
                                                                local_t2p_l76_7abea40ec6_1102 = value_1102
                                                                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_1102)
                                                            value_1104 = local_t2p_l76_7abea40ec6_1102
                                                            value_1105 = value_1104.tag
                                                            value_1106 = value_1105 == 0
                                                            value_1107 = value_1106
                                                            if not value_1106:
                                                                value_1108 = local_t2p_l76_7abea40ec6_1102
                                                                value_1109 = value_1108.tag
                                                                value_1110 = value_1109 == 1
                                                                value_1107 = value_1110
                                                            if value_1107:
                                                                value_1112 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_1112)
                                                                value_1113 = _Cell(value_1112)
                                                                _stmt_stack[-1].append(value_1113)
                                                                value_1114 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1114)
                                                                value_1115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1113, value_1114)
                                                                _stmt_stack[-1].append(value_1115)
                                                                value_1111 = value_1115
                                                            else:
                                                                value_1116 = local_t2p_l76_7abea40ec6_1102
                                                                value_1111 = value_1116
                                                            value_1117 = _roots.keep(value_1111)
                                                        value_1118 = _Cell(value_1117)
                                                        _stmt_stack[-1].append(value_1118)
                                                        value_1119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1118)
                                                        _stmt_stack[-1].append(value_1119)
                                                        value_1120 = _Cell(value_1119)
                                                        _stmt_stack[-1].append(value_1120)
                                                        value_1121 = ""
                                                        value_1122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1121,))
                                                        _stmt_stack[-1].append(value_1122)
                                                        value_1123 = _Cell(value_1122)
                                                        _stmt_stack[-1].append(value_1123)
                                                        value_1124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1120, value_1123)
                                                        _stmt_stack[-1].append(value_1124)
                                                        value_1125 = _Cell(value_1124)
                                                        _stmt_stack[-1].append(value_1125)
                                                        value_1126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1090, value_1125)
                                                        _stmt_stack[-1].append(value_1126)
                                                        raise _Return(value_1126)
                                        value_946()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1127 = local_t2p_l24_80c640f929_12
                                    value_1128 = value_1127 <= 5
                                    if value_1128:
                                        def value_1129():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1130 = "Número inválido: debe ser múltiplo de "
                                                value_1131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1130,))
                                                _stmt_stack[-1].append(value_1131)
                                                value_1132 = _Cell(value_1131)
                                                _stmt_stack[-1].append(value_1132)
                                                value_1133 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1133)
                                                value_1134 = _Cell(value_1133)
                                                _stmt_stack[-1].append(value_1134)
                                                value_1135 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1135)
                                                value_1136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1134, value_1135)
                                                _stmt_stack[-1].append(value_1136)
                                                value_1137 = _Cell(value_1136)
                                                _stmt_stack[-1].append(value_1137)
                                                value_1138 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1137)
                                                _stmt_stack[-1].append(value_1138)
                                                value_1139 = _Cell(value_1138)
                                                _stmt_stack[-1].append(value_1139)
                                                value_1140 = ""
                                                value_1141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1140,))
                                                _stmt_stack[-1].append(value_1141)
                                                value_1142 = _Cell(value_1141)
                                                _stmt_stack[-1].append(value_1142)
                                                value_1143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1139, value_1142)
                                                _stmt_stack[-1].append(value_1143)
                                                value_1144 = _Cell(value_1143)
                                                _stmt_stack[-1].append(value_1144)
                                                value_1145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1132, value_1144)
                                                _stmt_stack[-1].append(value_1145)
                                                raise _Return(value_1145)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1129()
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
                                    value_1146 = local_t2p_l24_80c640f929_12
                                    value_1147 = value_1146 <= 6
                                    if value_1147:
                                        def value_1148():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                value_1149 = "Llave"
                                                value_1150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1149,))
                                                _stmt_stack[-1].append(value_1150)
                                                value_1151 = _Cell(value_1150)
                                                _stmt_stack[-1].append(value_1151)
                                                value_1152 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1152)
                                                value_1153 = _Cell(value_1152)
                                                _stmt_stack[-1].append(value_1153)
                                                value_1154 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1154)
                                                value_1155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1153, value_1154)
                                                _stmt_stack[-1].append(value_1155)
                                                value_1156 = _Cell(value_1155)
                                                _stmt_stack[-1].append(value_1156)
                                                value_1157 = _Cell("length")
                                                _stmt_stack[-1].append(value_1157)
                                                value_1158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1156, value_1157)
                                                _stmt_stack[-1].append(value_1158)
                                                value_1159 = _Cell(value_1158)
                                                _stmt_stack[-1].append(value_1159)
                                                value_1160 = 1.0
                                                value_1161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1160,))
                                                _stmt_stack[-1].append(value_1161)
                                                value_1162 = _Cell(value_1161)
                                                _stmt_stack[-1].append(value_1162)
                                                value_1163 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1163)
                                                value_1164 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1159, value_1162, value_1163)
                                                value_1165 = value_1164
                                                value_1166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1165,))
                                                _stmt_stack[-1].append(value_1166)
                                                value_1167 = _Cell(value_1166)
                                                _stmt_stack[-1].append(value_1167)
                                                value_1168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1167)
                                                if value_1168:
                                                    value_1170 = "s"
                                                    value_1171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1170,))
                                                    _stmt_stack[-1].append(value_1171)
                                                    value_1169 = value_1171
                                                else:
                                                    value_1172 = ""
                                                    value_1173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1172,))
                                                    _stmt_stack[-1].append(value_1173)
                                                    value_1169 = value_1173
                                                value_1174 = _Cell(value_1169)
                                                _stmt_stack[-1].append(value_1174)
                                                value_1175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1174)
                                                _stmt_stack[-1].append(value_1175)
                                                value_1176 = _Cell(value_1175)
                                                _stmt_stack[-1].append(value_1176)
                                                value_1177 = " desconocida"
                                                value_1178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1177,))
                                                _stmt_stack[-1].append(value_1178)
                                                value_1179 = _Cell(value_1178)
                                                _stmt_stack[-1].append(value_1179)
                                                value_1180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1176, value_1179)
                                                _stmt_stack[-1].append(value_1180)
                                                value_1181 = _Cell(value_1180)
                                                _stmt_stack[-1].append(value_1181)
                                                value_1182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1151, value_1181)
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
                                                    value_1202 = "s"
                                                    value_1203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1202,))
                                                    _stmt_stack[-1].append(value_1203)
                                                    value_1201 = value_1203
                                                else:
                                                    value_1204 = ""
                                                    value_1205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1204,))
                                                    _stmt_stack[-1].append(value_1205)
                                                    value_1201 = value_1205
                                                value_1206 = _Cell(value_1201)
                                                _stmt_stack[-1].append(value_1206)
                                                value_1207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1206)
                                                _stmt_stack[-1].append(value_1207)
                                                value_1208 = _Cell(value_1207)
                                                _stmt_stack[-1].append(value_1208)
                                                value_1209 = ": "
                                                value_1210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1209,))
                                                _stmt_stack[-1].append(value_1210)
                                                value_1211 = _Cell(value_1210)
                                                _stmt_stack[-1].append(value_1211)
                                                value_1212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1208, value_1211)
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
                                                value_1262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1183, value_1261)
                                                _stmt_stack[-1].append(value_1262)
                                                raise _Return(value_1262)
                                        value_1148()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1263 = local_t2p_l24_80c640f929_12
                                    value_1264 = value_1263 <= 7
                                    if value_1264:
                                        def value_1265():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                value_1266 = "Llave inválida en "
                                                value_1267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1266,))
                                                _stmt_stack[-1].append(value_1267)
                                                value_1268 = _Cell(value_1267)
                                                _stmt_stack[-1].append(value_1268)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1269 = local_t2p_l18_8601e4b9fd_2.get()
                                                        _stmt_stack[-1].append(value_1269)
                                                        value_1270 = _Cell(value_1269)
                                                        _stmt_stack[-1].append(value_1270)
                                                        value_1271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1270)
                                                        _stmt_stack[-1].append(value_1271)
                                                        value_1272 = _Cell(value_1271)
                                                        _stmt_stack[-1].append(value_1272)
                                                        value_1273 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_1273)
                                                        value_1274 = _Cell(value_1273)
                                                        _stmt_stack[-1].append(value_1274)
                                                        value_1275 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1275)
                                                        value_1276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1274, value_1275)
                                                        _stmt_stack[-1].append(value_1276)
                                                        value_1277 = _Cell(value_1276)
                                                        _stmt_stack[-1].append(value_1277)
                                                        value_1278 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1272, value_1277)
                                                        _stmt_stack[-1].append(value_1278)
                                                        local_t2p_l81_ac80d6242e_1278 = value_1278
                                                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_1278)
                                                    value_1280 = local_t2p_l81_ac80d6242e_1278
                                                    value_1281 = value_1280.tag
                                                    value_1282 = value_1281 == 0
                                                    value_1283 = value_1282
                                                    if not value_1282:
                                                        value_1284 = local_t2p_l81_ac80d6242e_1278
                                                        value_1285 = value_1284.tag
                                                        value_1286 = value_1285 == 1
                                                        value_1283 = value_1286
                                                    if value_1283:
                                                        value_1288 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_1288)
                                                        value_1289 = _Cell(value_1288)
                                                        _stmt_stack[-1].append(value_1289)
                                                        value_1290 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1290)
                                                        value_1291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1289, value_1290)
                                                        _stmt_stack[-1].append(value_1291)
                                                        value_1287 = value_1291
                                                    else:
                                                        value_1292 = local_t2p_l81_ac80d6242e_1278
                                                        value_1287 = value_1292
                                                    value_1293 = _roots.keep(value_1287)
                                                value_1294 = _Cell(value_1293)
                                                _stmt_stack[-1].append(value_1294)
                                                value_1295 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1294)
                                                _stmt_stack[-1].append(value_1295)
                                                value_1296 = _Cell(value_1295)
                                                _stmt_stack[-1].append(value_1296)
                                                value_1297 = ""
                                                value_1298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1297,))
                                                _stmt_stack[-1].append(value_1298)
                                                value_1299 = _Cell(value_1298)
                                                _stmt_stack[-1].append(value_1299)
                                                value_1300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1296, value_1299)
                                                _stmt_stack[-1].append(value_1300)
                                                value_1301 = _Cell(value_1300)
                                                _stmt_stack[-1].append(value_1301)
                                                value_1302 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1268, value_1301)
                                                _stmt_stack[-1].append(value_1302)
                                                raise _Return(value_1302)
                                        value_1265()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1303 = local_t2p_l24_80c640f929_12
                                    value_1304 = value_1303 <= 8
                                    if value_1304:
                                        def value_1305():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1306 = "Entrada inválida"
                                                value_1307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1306,))
                                                _stmt_stack[-1].append(value_1307)
                                                raise _Return(value_1307)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1305()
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
                                    value_1308 = local_t2p_l24_80c640f929_12
                                    value_1309 = value_1308 <= 9
                                    if value_1309:
                                        def value_1310():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                value_1311 = "Valor inválido en "
                                                value_1312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1311,))
                                                _stmt_stack[-1].append(value_1312)
                                                value_1313 = _Cell(value_1312)
                                                _stmt_stack[-1].append(value_1313)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1314 = local_t2p_l18_8601e4b9fd_2.get()
                                                        _stmt_stack[-1].append(value_1314)
                                                        value_1315 = _Cell(value_1314)
                                                        _stmt_stack[-1].append(value_1315)
                                                        value_1316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1315)
                                                        _stmt_stack[-1].append(value_1316)
                                                        value_1317 = _Cell(value_1316)
                                                        _stmt_stack[-1].append(value_1317)
                                                        value_1318 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_1318)
                                                        value_1319 = _Cell(value_1318)
                                                        _stmt_stack[-1].append(value_1319)
                                                        value_1320 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1320)
                                                        value_1321 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1319, value_1320)
                                                        _stmt_stack[-1].append(value_1321)
                                                        value_1322 = _Cell(value_1321)
                                                        _stmt_stack[-1].append(value_1322)
                                                        value_1323 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1317, value_1322)
                                                        _stmt_stack[-1].append(value_1323)
                                                        local_t2p_l82_620cd159b2_1323 = value_1323
                                                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_1323)
                                                    value_1325 = local_t2p_l82_620cd159b2_1323
                                                    value_1326 = value_1325.tag
                                                    value_1327 = value_1326 == 0
                                                    value_1328 = value_1327
                                                    if not value_1327:
                                                        value_1329 = local_t2p_l82_620cd159b2_1323
                                                        value_1330 = value_1329.tag
                                                        value_1331 = value_1330 == 1
                                                        value_1328 = value_1331
                                                    if value_1328:
                                                        value_1333 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_1333)
                                                        value_1334 = _Cell(value_1333)
                                                        _stmt_stack[-1].append(value_1334)
                                                        value_1335 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1335)
                                                        value_1336 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1334, value_1335)
                                                        _stmt_stack[-1].append(value_1336)
                                                        value_1332 = value_1336
                                                    else:
                                                        value_1337 = local_t2p_l82_620cd159b2_1323
                                                        value_1332 = value_1337
                                                    value_1338 = _roots.keep(value_1332)
                                                value_1339 = _Cell(value_1338)
                                                _stmt_stack[-1].append(value_1339)
                                                value_1340 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1339)
                                                _stmt_stack[-1].append(value_1340)
                                                value_1341 = _Cell(value_1340)
                                                _stmt_stack[-1].append(value_1341)
                                                value_1342 = ""
                                                value_1343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1342,))
                                                _stmt_stack[-1].append(value_1343)
                                                value_1344 = _Cell(value_1343)
                                                _stmt_stack[-1].append(value_1344)
                                                value_1345 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1341, value_1344)
                                                _stmt_stack[-1].append(value_1345)
                                                value_1346 = _Cell(value_1345)
                                                _stmt_stack[-1].append(value_1346)
                                                value_1347 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1313, value_1346)
                                                _stmt_stack[-1].append(value_1347)
                                                raise _Return(value_1347)
                                        value_1310()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1348 = local_t2p_l24_80c640f929_12
                                    value_1349 = value_1348 <= 10
                                    if value_1349:
                                        def value_1350():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1351 = "Entrada inválida"
                                                value_1352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1351,))
                                                _stmt_stack[-1].append(value_1352)
                                                raise _Return(value_1352)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1350()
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
                                if value_15.type_key == "_exception_43cd24125bf0e7":
                                    with _roots.heap.scope_context:
                                        local_t2p_l83_8862fa430a_1352 = _roots.bind(_Cell(value_15.value))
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
                value_1354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1354)
                raise _Return(value_1354)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, local_t2p_l88_53a4f681e3_4, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, local_t2p_l88_53a4f681e3_4, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l84_b80febd6a6_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l86_e42fdd540d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l90_7eadb0def4_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l88_53a4f681e3_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l90_7eadb0def4_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929 = True
    with state._heap.frame(state, (local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2,)) as _roots:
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
                local_t2p_l94_457d2acd90_6 = value_6
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l94_457d2acd90_6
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
                local_t2p_l95_83189293b8_15 = value_15
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_15)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l96_15cb31a92e_19 = value_19
                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_19)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l97_710aa6b62f_23 = value_23
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l94_457d2acd90_6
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
                value_32 = local_t2p_l95_83189293b8_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_09111166e5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_09111166e5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_09111166e5), (state, capture0,))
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
                value_42 = local_t2p_l95_83189293b8_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l98_fb80d8a83a_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = local_t2p_l98_fb80d8a83a_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("string")
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l99_92f082e013_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l99_92f082e013_49)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_51 = local_t2p_l99_92f082e013_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("unit")
                                _stmt_stack[-1].append(value_53)
                                value_54 = "caracteres"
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
                                value_58 = local_t2p_l99_92f082e013_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell("verb")
                                _stmt_stack[-1].append(value_60)
                                value_61 = "tener"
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
                            value_65 = local_t2p_l99_92f082e013_49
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
                        value_69 = local_t2p_l98_fb80d8a83a_44
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("file")
                        _stmt_stack[-1].append(value_71)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_72)
                                local_t2p_l100_b145b592de_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l100_b145b592de_72)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_74 = local_t2p_l100_b145b592de_72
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
                                value_81 = local_t2p_l100_b145b592de_72
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("verb")
                                _stmt_stack[-1].append(value_83)
                                value_84 = "tener"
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
                            value_88 = local_t2p_l100_b145b592de_72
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
                        value_92 = local_t2p_l98_fb80d8a83a_44
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("array")
                        _stmt_stack[-1].append(value_94)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l101_11840e347f_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l101_11840e347f_95)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_97 = local_t2p_l101_11840e347f_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("unit")
                                _stmt_stack[-1].append(value_99)
                                value_100 = "elementos"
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
                                value_104 = local_t2p_l101_11840e347f_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell("verb")
                                _stmt_stack[-1].append(value_106)
                                value_107 = "tener"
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
                            value_111 = local_t2p_l101_11840e347f_95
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
                        value_115 = local_t2p_l98_fb80d8a83a_44
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("set")
                        _stmt_stack[-1].append(value_117)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l102_cfdbf1cea5_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_118)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_120 = local_t2p_l102_cfdbf1cea5_118
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("unit")
                                _stmt_stack[-1].append(value_122)
                                value_123 = "elementos"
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
                                value_127 = local_t2p_l102_cfdbf1cea5_118
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell("verb")
                                _stmt_stack[-1].append(value_129)
                                value_130 = "tener"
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
                            value_134 = local_t2p_l102_cfdbf1cea5_118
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
                    value_138 = local_t2p_l98_fb80d8a83a_44
                    value_139 = value_138
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_140)
            except (_Return, _Thrown) as _stmt_error:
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
                value_142 = local_t2p_l96_15cb31a92e_19
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_144 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l103_c6600a5705_144 = value_144
                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_144)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_146 = local_t2p_l103_c6600a5705_144
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("regex")
                        _stmt_stack[-1].append(value_148)
                        value_149 = "entrada"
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
                        value_153 = local_t2p_l103_c6600a5705_144
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell("email")
                        _stmt_stack[-1].append(value_155)
                        value_156 = "dirección de correo electrónico"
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
                    _stmt_stack.append([])
                    try:
                        value_160 = local_t2p_l103_c6600a5705_144
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell("url")
                        _stmt_stack[-1].append(value_162)
                        value_163 = "URL"
                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_161, value_162, value_165)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_167 = local_t2p_l103_c6600a5705_144
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("emoji")
                        _stmt_stack[-1].append(value_169)
                        value_170 = "emoji"
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_168, value_169, value_172)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_174 = local_t2p_l103_c6600a5705_144
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("uuid")
                        _stmt_stack[-1].append(value_176)
                        value_177 = "UUID"
                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_175, value_176, value_179)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_181 = local_t2p_l103_c6600a5705_144
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_183)
                        value_184 = "UUIDv4"
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_182, value_183, value_186)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_188 = local_t2p_l103_c6600a5705_144
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_190)
                        value_191 = "UUIDv6"
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_189, value_190, value_193)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_195 = local_t2p_l103_c6600a5705_144
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_197)
                        value_198 = "nanoid"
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
                        value_202 = local_t2p_l103_c6600a5705_144
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell("guid")
                        _stmt_stack[-1].append(value_204)
                        value_205 = "GUID"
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
                        value_209 = local_t2p_l103_c6600a5705_144
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell("cuid")
                        _stmt_stack[-1].append(value_211)
                        value_212 = "cuid"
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
                        value_216 = local_t2p_l103_c6600a5705_144
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_218)
                        value_219 = "cuid2"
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
                        value_223 = local_t2p_l103_c6600a5705_144
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell("ulid")
                        _stmt_stack[-1].append(value_225)
                        value_226 = "ULID"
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
                        value_230 = local_t2p_l103_c6600a5705_144
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell("xid")
                        _stmt_stack[-1].append(value_232)
                        value_233 = "XID"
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
                        value_237 = local_t2p_l103_c6600a5705_144
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_239)
                        value_240 = "KSUID"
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
                        value_244 = local_t2p_l103_c6600a5705_144
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell("datetime")
                        _stmt_stack[-1].append(value_246)
                        value_247 = "fecha y hora ISO"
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
                        value_251 = local_t2p_l103_c6600a5705_144
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell("date")
                        _stmt_stack[-1].append(value_253)
                        value_254 = "fecha ISO"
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
                        value_258 = local_t2p_l103_c6600a5705_144
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell("time")
                        _stmt_stack[-1].append(value_260)
                        value_261 = "hora ISO"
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
                        value_265 = local_t2p_l103_c6600a5705_144
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell("duration")
                        _stmt_stack[-1].append(value_267)
                        value_268 = "duración ISO"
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
                        value_272 = local_t2p_l103_c6600a5705_144
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_274)
                        value_275 = "dirección IPv4"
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
                        value_279 = local_t2p_l103_c6600a5705_144
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_281)
                        value_282 = "dirección IPv6"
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
                        value_286 = local_t2p_l103_c6600a5705_144
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell("mac")
                        _stmt_stack[-1].append(value_288)
                        value_289 = "dirección MAC"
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
                        value_293 = local_t2p_l103_c6600a5705_144
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_295)
                        value_296 = "rango IPv4"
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
                        value_300 = local_t2p_l103_c6600a5705_144
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_302)
                        value_303 = "rango IPv6"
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
                        value_307 = local_t2p_l103_c6600a5705_144
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell("base64")
                        _stmt_stack[-1].append(value_309)
                        value_310 = "cadena codificada en base64"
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
                        value_314 = local_t2p_l103_c6600a5705_144
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell("base64url")
                        _stmt_stack[-1].append(value_316)
                        value_317 = "URL codificada en base64"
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
                        value_321 = local_t2p_l103_c6600a5705_144
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell("json_string")
                        _stmt_stack[-1].append(value_323)
                        value_324 = "cadena JSON"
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
                        value_328 = local_t2p_l103_c6600a5705_144
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell("e164")
                        _stmt_stack[-1].append(value_330)
                        value_331 = "número E.164"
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
                        value_335 = local_t2p_l103_c6600a5705_144
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_337)
                        value_338 = "número de tarjeta de crédito"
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
                        value_342 = local_t2p_l103_c6600a5705_144
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_344)
                        value_345 = "código de moneda"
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
                        value_349 = local_t2p_l103_c6600a5705_144
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = _Cell("iban")
                        _stmt_stack[-1].append(value_351)
                        value_352 = "IBAN"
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
                        value_356 = local_t2p_l103_c6600a5705_144
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell("jwt")
                        _stmt_stack[-1].append(value_358)
                        value_359 = "JWT"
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
                        value_363 = local_t2p_l103_c6600a5705_144
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_365)
                        value_366 = "entrada"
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
                    value_370 = local_t2p_l103_c6600a5705_144
                    value_371 = value_370
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_372)
            except (_Return, _Thrown) as _stmt_error:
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
                value_374 = local_t2p_l97_710aa6b62f_23
                value_375 = _Cell(value_374)
                _stmt_stack[-1].append(value_375)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_376 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_376)
                        local_t2p_l104_7e36effbcb_376 = value_376
                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_376)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_378 = local_t2p_l104_7e36effbcb_376
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell("nan")
                        _stmt_stack[-1].append(value_380)
                        value_381 = "NaN"
                        value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_379, value_380, value_383)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_385 = local_t2p_l104_7e36effbcb_376
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell("string")
                        _stmt_stack[-1].append(value_387)
                        value_388 = "texto"
                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_386, value_387, value_390)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_392 = local_t2p_l104_7e36effbcb_376
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = _Cell("number")
                        _stmt_stack[-1].append(value_394)
                        value_395 = "número"
                        value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_393, value_394, value_397)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_399 = local_t2p_l104_7e36effbcb_376
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell("boolean")
                        _stmt_stack[-1].append(value_401)
                        value_402 = "booleano"
                        value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_400, value_401, value_404)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_406 = local_t2p_l104_7e36effbcb_376
                        value_407 = _Cell(value_406)
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell("array")
                        _stmt_stack[-1].append(value_408)
                        value_409 = "arreglo"
                        value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_407, value_408, value_411)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_413 = local_t2p_l104_7e36effbcb_376
                        value_414 = _Cell(value_413)
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell("object")
                        _stmt_stack[-1].append(value_415)
                        value_416 = "objeto"
                        value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_416,))
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_414, value_415, value_418)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_420 = local_t2p_l104_7e36effbcb_376
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell("set")
                        _stmt_stack[-1].append(value_422)
                        value_423 = "conjunto"
                        value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_423,))
                        _stmt_stack[-1].append(value_424)
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_421, value_422, value_425)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_427 = local_t2p_l104_7e36effbcb_376
                        value_428 = _Cell(value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell("file")
                        _stmt_stack[-1].append(value_429)
                        value_430 = "archivo"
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
                    _stmt_stack.append([])
                    try:
                        value_434 = local_t2p_l104_7e36effbcb_376
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell("date")
                        _stmt_stack[-1].append(value_436)
                        value_437 = "fecha"
                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_435, value_436, value_439)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_441 = local_t2p_l104_7e36effbcb_376
                        value_442 = _Cell(value_441)
                        _stmt_stack[-1].append(value_442)
                        value_443 = _Cell("bigint")
                        _stmt_stack[-1].append(value_443)
                        value_444 = "número grande"
                        value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_444,))
                        _stmt_stack[-1].append(value_445)
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_442, value_443, value_446)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_448 = local_t2p_l104_7e36effbcb_376
                        value_449 = _Cell(value_448)
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell("symbol")
                        _stmt_stack[-1].append(value_450)
                        value_451 = "símbolo"
                        value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_451,))
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_449, value_450, value_453)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_455 = local_t2p_l104_7e36effbcb_376
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell("undefined")
                        _stmt_stack[-1].append(value_457)
                        value_458 = "indefinido"
                        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_458,))
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_456, value_457, value_460)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_462 = local_t2p_l104_7e36effbcb_376
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell("null")
                        _stmt_stack[-1].append(value_464)
                        value_465 = "nulo"
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_463, value_464, value_467)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_469 = local_t2p_l104_7e36effbcb_376
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = _Cell("function")
                        _stmt_stack[-1].append(value_471)
                        value_472 = "función"
                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_472,))
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_470, value_471, value_474)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_476 = local_t2p_l104_7e36effbcb_376
                        value_477 = _Cell(value_476)
                        _stmt_stack[-1].append(value_477)
                        value_478 = _Cell("map")
                        _stmt_stack[-1].append(value_478)
                        value_479 = "mapa"
                        value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_479,))
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_477, value_478, value_481)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_483 = local_t2p_l104_7e36effbcb_376
                        value_484 = _Cell(value_483)
                        _stmt_stack[-1].append(value_484)
                        value_485 = _Cell("record")
                        _stmt_stack[-1].append(value_485)
                        value_486 = "registro"
                        value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_486,))
                        _stmt_stack[-1].append(value_487)
                        value_488 = _Cell(value_487)
                        _stmt_stack[-1].append(value_488)
                        value_489 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_484, value_485, value_488)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_490 = local_t2p_l104_7e36effbcb_376
                        value_491 = _Cell(value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell("tuple")
                        _stmt_stack[-1].append(value_492)
                        value_493 = "tupla"
                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                        _stmt_stack[-1].append(value_494)
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_491, value_492, value_495)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_497 = local_t2p_l104_7e36effbcb_376
                        value_498 = _Cell(value_497)
                        _stmt_stack[-1].append(value_498)
                        value_499 = _Cell("enum")
                        _stmt_stack[-1].append(value_499)
                        value_500 = "enumeración"
                        value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_500,))
                        _stmt_stack[-1].append(value_501)
                        value_502 = _Cell(value_501)
                        _stmt_stack[-1].append(value_502)
                        value_503 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_498, value_499, value_502)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_504 = local_t2p_l104_7e36effbcb_376
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        value_506 = _Cell("union")
                        _stmt_stack[-1].append(value_506)
                        value_507 = "unión"
                        value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_507,))
                        _stmt_stack[-1].append(value_508)
                        value_509 = _Cell(value_508)
                        _stmt_stack[-1].append(value_509)
                        value_510 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_505, value_506, value_509)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_511 = local_t2p_l104_7e36effbcb_376
                        value_512 = _Cell(value_511)
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell("literal")
                        _stmt_stack[-1].append(value_513)
                        value_514 = "literal"
                        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                        _stmt_stack[-1].append(value_515)
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_512, value_513, value_516)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_518 = local_t2p_l104_7e36effbcb_376
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        value_520 = _Cell("promise")
                        _stmt_stack[-1].append(value_520)
                        value_521 = "promesa"
                        value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_521,))
                        _stmt_stack[-1].append(value_522)
                        value_523 = _Cell(value_522)
                        _stmt_stack[-1].append(value_523)
                        value_524 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_519, value_520, value_523)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_525 = local_t2p_l104_7e36effbcb_376
                        value_526 = _Cell(value_525)
                        _stmt_stack[-1].append(value_526)
                        value_527 = _Cell("void")
                        _stmt_stack[-1].append(value_527)
                        value_528 = "vacío"
                        value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_528,))
                        _stmt_stack[-1].append(value_529)
                        value_530 = _Cell(value_529)
                        _stmt_stack[-1].append(value_530)
                        value_531 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_526, value_527, value_530)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_532 = local_t2p_l104_7e36effbcb_376
                        value_533 = _Cell(value_532)
                        _stmt_stack[-1].append(value_533)
                        value_534 = _Cell("never")
                        _stmt_stack[-1].append(value_534)
                        value_535 = "nunca"
                        value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_535,))
                        _stmt_stack[-1].append(value_536)
                        value_537 = _Cell(value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_533, value_534, value_537)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_539 = local_t2p_l104_7e36effbcb_376
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        value_541 = _Cell("unknown")
                        _stmt_stack[-1].append(value_541)
                        value_542 = "desconocido"
                        value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_542,))
                        _stmt_stack[-1].append(value_543)
                        value_544 = _Cell(value_543)
                        _stmt_stack[-1].append(value_544)
                        value_545 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_540, value_541, value_544)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_546 = local_t2p_l104_7e36effbcb_376
                        value_547 = _Cell(value_546)
                        _stmt_stack[-1].append(value_547)
                        value_548 = _Cell("any")
                        _stmt_stack[-1].append(value_548)
                        value_549 = "cualquiera"
                        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_549,))
                        _stmt_stack[-1].append(value_550)
                        value_551 = _Cell(value_550)
                        _stmt_stack[-1].append(value_551)
                        value_552 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_547, value_548, value_551)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_553 = local_t2p_l104_7e36effbcb_376
                    value_554 = value_553
                value_555 = _Cell(value_554)
                _stmt_stack[-1].append(value_555)
                value_556 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_375, value_555)
            except (_Return, _Thrown) as _stmt_error:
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
                value_557 = _Cell("")
                _stmt_stack[-1].append(value_557)
                value_558 = _Cell(1.0)
                _stmt_stack[-1].append(value_558)
                value_559 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Entrada inválida: se esperaba instanceof ${issue.expected}, recibido ${received}`;\n                }\n                return `Entrada inválida: se esperaba ${expected}, recibido ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Entrada inválida: se esperaba ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Opción inválida: se esperaba una de ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing)\n                    return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} tuviera ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} fuera ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing) {\n                    return `Demasiado pequeño: se esperaba que ${origin} tuviera ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Demasiado pequeño: se esperaba que ${origin} fuera ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Cadena inválida: debe comenzar con \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Cadena inválida: debe terminar en \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Cadena inválida: debe incluir \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Cadena inválida: debe coincidir con el patrón ${_issue.pattern}`;\n                return `Inválido ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Número inválido: debe ser múltiplo de ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Llave${issue.keys.length > 1 ? \"s\" : \"\"} desconocida${issue.keys.length > 1 ? \"s\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Llave inválida en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            case \"invalid_union\":\n                return \"Entrada inválida\";\n            case \"invalid_element\":\n                return `Valor inválido en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            default:\n                return `Entrada inválida`;\n        }\n    }")
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell(False)
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(True)
                _stmt_stack[-1].append(value_561)
                value_562 = local_t2p_l94_457d2acd90_6
                value_563 = _Cell(value_562)
                _stmt_stack[-1].append(value_563)
                value_564 = local_t2p_l96_15cb31a92e_19
                value_565 = _Cell(value_564)
                _stmt_stack[-1].append(value_565)
                value_566 = local_t2p_l97_710aa6b62f_23
                value_567 = _Cell(value_566)
                _stmt_stack[-1].append(value_567)
                def value_568(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_569 = capture0.get()
                        value_570 = _Cell(value_569)
                        value_571 = capture1.get()
                        value_572 = _Cell(value_571)
                        value_573 = capture2.get()
                        value_574 = _Cell(value_573)
                        return value_568(value_570, value_572, value_574)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f), (state, capture0, capture1, capture2,))
                value_575 = _roots.keep(value_568(value_563, value_565, value_567))
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_557, value_558, value_559, value_560, value_561, value_576)
                _stmt_stack[-1].append(value_577)
                _roots.operands[0].append(value_577)
                return value_577
            except (_Return, _Thrown) as _stmt_error:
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
                value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_578)
                return value_578
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83"
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l108_d9cd7b3475_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l106_ce297db04e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44 = True
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3,)) as _roots:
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
                        local_t2p_l113_2af19f2002_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = local_t2p_l113_2af19f2002_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_bdddd35ab8.get()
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
                                local_t2p_l114_c1b047f1d0_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l114_c1b047f1d0_17)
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
                    value_27 = local_t2p_l113_2af19f2002_5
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

def fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2, local_t2p_l118_0f6ac37989_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac"
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2, local_t2p_l118_0f6ac37989_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l118_0f6ac37989_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l116_1b5eaeac14_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l117_eddef7ff3e_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44(state, value_6, value_8, value_10, value_12)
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

def fn____npm_cache_packages_e149b34141797f1bdf_b0b99832c8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b0b99832c8"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_a783641f81(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a783641f81"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_36602b18a4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be = False
def fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db4def8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7db4def8c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7db4def8c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db4def8c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db4def8c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db4def8c = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449 = True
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
                        return fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30dea3f6dc = False
def fn____npm_cache_packages_e149b34141797f1bdf_30dea3f6dc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30dea3f6dc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30dea3f6dc, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30dea3f6dc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30dea3f6dc = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_be84498b2d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be84498b2d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be(state)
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
