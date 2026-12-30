# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_62b695e0e6(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f65735f6a73_s7432705f7377697463685f627265616b5f32313236"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_62b695e0e6._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_62b695e0e6(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c = False
def fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bdddd35ab8
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83), (state, ))
        value_3 = value_2()
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 0.0, "() => {\n    const Sizable = {\n        string: { unit: \"caracteres\", verb: \"tener\" },\n        file: { unit: \"bytes\", verb: \"tener\" },\n        array: { unit: \"elementos\", verb: \"tener\" },\n        set: { unit: \"elementos\", verb: \"tener\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"entrada\",\n        email: \"dirección de correo electrónico\",\n        url: \"URL\",\n        emoji: \"emoji\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"fecha y hora ISO\",\n        date: \"fecha ISO\",\n        time: \"hora ISO\",\n        duration: \"duración ISO\",\n        ipv4: \"dirección IPv4\",\n        ipv6: \"dirección IPv6\",\n        mac: \"dirección MAC\",\n        cidrv4: \"rango IPv4\",\n        cidrv6: \"rango IPv6\",\n        base64: \"cadena codificada en base64\",\n        base64url: \"URL codificada en base64\",\n        json_string: \"cadena JSON\",\n        e164: \"número E.164\",\n        credit_card: \"número de tarjeta de crédito\",\n        currency_code: \"código de moneda\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"entrada\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        string: \"texto\",\n        number: \"número\",\n        boolean: \"booleano\",\n        array: \"arreglo\",\n        object: \"objeto\",\n        set: \"conjunto\",\n        file: \"archivo\",\n        date: \"fecha\",\n        bigint: \"número grande\",\n        symbol: \"símbolo\",\n        undefined: \"indefinido\",\n        null: \"nulo\",\n        function: \"función\",\n        map: \"mapa\",\n        record: \"registro\",\n        tuple: \"tupla\",\n        enum: \"enumeración\",\n        union: \"unión\",\n        literal: \"literal\",\n        promise: \"promesa\",\n        void: \"vacío\",\n        never: \"nunca\",\n        unknown: \"desconocido\",\n        any: \"cualquiera\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Entrada inválida: se esperaba instanceof ${issue.expected}, recibido ${received}`;\n                }\n                return `Entrada inválida: se esperaba ${expected}, recibido ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Entrada inválida: se esperaba ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Opción inválida: se esperaba una de ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing)\n                    return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} tuviera ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} fuera ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing) {\n                    return `Demasiado pequeño: se esperaba que ${origin} tuviera ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Demasiado pequeño: se esperaba que ${origin} fuera ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Cadena inválida: debe comenzar con \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Cadena inválida: debe terminar en \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Cadena inválida: debe incluir \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Cadena inválida: debe coincidir con el patrón ${_issue.pattern}`;\n                return `Inválido ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Número inválido: debe ser múltiplo de ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Llave${issue.keys.length > 1 ? \"s\" : \"\"} desconocida${issue.keys.length > 1 ? \"s\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Llave inválida en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            case \"invalid_union\":\n                return \"Entrada inválida\";\n            case \"invalid_element\":\n                return `Valor inválido en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            default:\n                return `Entrada inválida`;\n        }\n    };\n}", False, True, value_3, True)
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_4, True)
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
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l1_135d58562b_3 = _Cell(value_3)
        value_5 = local_t2p_l1_135d58562b_3
        return value_5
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
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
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
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_a783641f81(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a783641f81, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a783641f81), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "default", value_1, "t2p_default_export_value", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l2_2f5406a576_6 = _Cell(value_6)
        value_8 = local_t2p_l2_2f5406a576_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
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
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa = False
def fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l9_48b1474cb7_5 = local_t2p_l9_48b1474cb7_5._value if not local_t2p_l9_48b1474cb7_5._state else local_t2p_l9_48b1474cb7_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa = True
    try:
        value_7 = local_t2p_l4_683efe3e44_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = local_t2p_l9_48b1474cb7_5
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_9, True)
        local_t2p_l10_bfb1783f2d_10 = value_10
        value_12 = local_t2p_l10_bfb1783f2d_10
        value_13 = value_12.tag
        value_14 = value_13 == 0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l10_bfb1783f2d_10
            value_17 = value_16.tag
            value_18 = value_17 == 1
            value_15 = value_18
        if value_15:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_19 = value_20
        else:
            value_21 = local_t2p_l10_bfb1783f2d_10
            value_19 = value_21
        value_22 = value_19
        return value_22
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09111166e5(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09111166e5"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
        local_t2p_l13_7c5e0b83ce_2 = local_t2p_l13_7c5e0b83ce_2._value if not local_t2p_l13_7c5e0b83ce_2._state else local_t2p_l13_7c5e0b83ce_2.get()
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
        local_t2p_l15_c11a0aeb31_4 = local_t2p_l15_c11a0aeb31_4._value if not local_t2p_l15_c11a0aeb31_4._state else local_t2p_l15_c11a0aeb31_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09111166e5 = True
    try:
        value_6 = local_t2p_l11_3de17e38ad_0
        value_7 = local_t2p_l15_c11a0aeb31_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l12_ce5cecb714_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l13_7c5e0b83ce_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l14_1e0578a88a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l15_c11a0aeb31_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn____npm_cache_packages_e149b34141797f1bdf_91becdbdfa(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
        local_t2p_l22_ac72df1520_6 = local_t2p_l22_ac72df1520_6._value if not local_t2p_l22_ac72df1520_6._state else local_t2p_l22_ac72df1520_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218 = True
    try:
        value_8 = local_t2p_l22_ac72df1520_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "code", True)
        local_t2p_l23_70c7383ef8_9 = value_9
        local_t2p_l24_80c640f929_10 = 11
        value_12 = None
        try:
            try:
                value_14 = local_t2p_l24_80c640f929_10
                value_15 = value_14 == 11
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l23_70c7383ef8_9
                    value_18 = "invalid_type"
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                    value_20 = _storage._equal_e18b50ad06c684(value_17, value_19)
                    value_16 = value_20
                if value_16:
                    def value_21():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 0
                    value_21()
                else:
                    pass
                value_22 = local_t2p_l24_80c640f929_10
                value_23 = value_22 == 11
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l23_70c7383ef8_9
                    value_26 = "invalid_value"
                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                    value_28 = _storage._equal_e18b50ad06c684(value_25, value_27)
                    value_24 = value_28
                if value_24:
                    def value_29():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 1
                    value_29()
                else:
                    pass
                value_30 = local_t2p_l24_80c640f929_10
                value_31 = value_30 == 11
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l23_70c7383ef8_9
                    value_34 = "too_big"
                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                    value_36 = _storage._equal_e18b50ad06c684(value_33, value_35)
                    value_32 = value_36
                if value_32:
                    def value_37():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 2
                    value_37()
                else:
                    pass
                value_38 = local_t2p_l24_80c640f929_10
                value_39 = value_38 == 11
                value_40 = value_39
                if value_39:
                    value_41 = local_t2p_l23_70c7383ef8_9
                    value_42 = "too_small"
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                    value_44 = _storage._equal_e18b50ad06c684(value_41, value_43)
                    value_40 = value_44
                if value_40:
                    def value_45():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 3
                    value_45()
                else:
                    pass
                value_46 = local_t2p_l24_80c640f929_10
                value_47 = value_46 == 11
                value_48 = value_47
                if value_47:
                    value_49 = local_t2p_l23_70c7383ef8_9
                    value_50 = "invalid_format"
                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                    value_52 = _storage._equal_e18b50ad06c684(value_49, value_51)
                    value_48 = value_52
                if value_48:
                    def value_53():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 4
                    value_53()
                else:
                    pass
                value_54 = local_t2p_l24_80c640f929_10
                value_55 = value_54 == 11
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l23_70c7383ef8_9
                    value_58 = "not_multiple_of"
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                    value_60 = _storage._equal_e18b50ad06c684(value_57, value_59)
                    value_56 = value_60
                if value_56:
                    def value_61():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 5
                    value_61()
                else:
                    pass
                value_62 = local_t2p_l24_80c640f929_10
                value_63 = value_62 == 11
                value_64 = value_63
                if value_63:
                    value_65 = local_t2p_l23_70c7383ef8_9
                    value_66 = "unrecognized_keys"
                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                    value_68 = _storage._equal_e18b50ad06c684(value_65, value_67)
                    value_64 = value_68
                if value_64:
                    def value_69():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 6
                    value_69()
                else:
                    pass
                value_70 = local_t2p_l24_80c640f929_10
                value_71 = value_70 == 11
                value_72 = value_71
                if value_71:
                    value_73 = local_t2p_l23_70c7383ef8_9
                    value_74 = "invalid_key"
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                    value_76 = _storage._equal_e18b50ad06c684(value_73, value_75)
                    value_72 = value_76
                if value_72:
                    def value_77():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 7
                    value_77()
                else:
                    pass
                value_78 = local_t2p_l24_80c640f929_10
                value_79 = value_78 == 11
                value_80 = value_79
                if value_79:
                    value_81 = local_t2p_l23_70c7383ef8_9
                    value_82 = "invalid_union"
                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                    value_84 = _storage._equal_e18b50ad06c684(value_81, value_83)
                    value_80 = value_84
                if value_80:
                    def value_85():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 8
                    value_85()
                else:
                    pass
                value_86 = local_t2p_l24_80c640f929_10
                value_87 = value_86 == 11
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l23_70c7383ef8_9
                    value_90 = "invalid_element"
                    value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                    value_92 = _storage._equal_e18b50ad06c684(value_89, value_91)
                    value_88 = value_92
                if value_88:
                    def value_93():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 9
                    value_93()
                else:
                    pass
                value_94 = local_t2p_l24_80c640f929_10
                value_95 = value_94 == 11
                if value_95:
                    def value_96():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        local_t2p_l24_80c640f929_10 = 10
                    value_96()
                else:
                    pass
                value_97 = local_t2p_l24_80c640f929_10
                value_98 = value_97 <= 0
                if value_98:
                    def value_99():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "expected", False, True)
                        local_t2p_l25_e68f9c066f_100 = value_100
                        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "receivedType", False, True)
                        local_t2p_l26_3953cfda15_102 = value_102
                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "received", False, True)
                        local_t2p_l27_bbe1d21ecf_104 = value_104
                        value_106 = local_t2p_l25_e68f9c066f_100
                        value_107 = local_t2p_l18_8601e4b9fd_2
                        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
                        value_109 = local_t2p_l22_ac72df1520_6
                        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "expected", True)
                        value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_108, value_110, True)
                        local_t2p_l28_fa5f01525c_111 = value_111
                        value_113 = local_t2p_l28_fa5f01525c_111
                        value_114 = value_113.tag
                        value_115 = value_114 == 0
                        value_116 = value_115
                        if not value_115:
                            value_117 = local_t2p_l28_fa5f01525c_111
                            value_118 = value_117.tag
                            value_119 = value_118 == 1
                            value_116 = value_119
                        if value_116:
                            value_121 = local_t2p_l22_ac72df1520_6
                            value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "expected", True)
                            value_120 = value_122
                        else:
                            value_123 = local_t2p_l28_fa5f01525c_111
                            value_120 = value_123
                        value_124 = value_120
                        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_124, True)
                        value_126 = local_t2p_l26_3953cfda15_102
                        value_127 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                        value_127 = value_127._value if not value_127._state else value_127.get()
                        value_128 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_127, True)
                        local_t2p_l29_4c5d1997b2_128 = value_128
                        value_130 = local_t2p_l29_4c5d1997b2_128
                        value_131 = "parsedType"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_130, value_132, True)
                        local_t2p_l30_f4b3324412_133 = value_133
                        value_135 = local_t2p_l29_4c5d1997b2_128
                        value_136 = local_t2p_l30_f4b3324412_133
                        value_137 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_135, value_136, True)
                        local_t2p_l31_c45a39a612_137 = value_137
                        value_139 = local_t2p_l31_c45a39a612_137
                        value_140 = local_t2p_l29_4c5d1997b2_128
                        value_141 = local_t2p_l30_f4b3324412_133
                        value_142 = local_t2p_l22_ac72df1520_6
                        value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_142, "input", True)
                        value_144 = _Cell(value_143)
                        value_145 = _Vector([value_144], 1)
                        local_t2p_l32_adacdc6612_145 = _Cell(value_145)
                        value_147 = local_t2p_l32_adacdc6612_145
                        value_148 = value_147
                        value_149 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_139, value_140, value_141, value_148, True)
                        value_150 = value_149
                        value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_126, value_150, True)
                        value_152 = local_t2p_l27_bbe1d21ecf_104
                        value_153 = local_t2p_l18_8601e4b9fd_2
                        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
                        value_155 = local_t2p_l26_3953cfda15_102
                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
                        value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_154, value_156, True)
                        local_t2p_l33_2273933e52_157 = value_157
                        value_159 = local_t2p_l33_2273933e52_157
                        value_160 = value_159.tag
                        value_161 = value_160 == 0
                        value_162 = value_161
                        if not value_161:
                            value_163 = local_t2p_l33_2273933e52_157
                            value_164 = value_163.tag
                            value_165 = value_164 == 1
                            value_162 = value_165
                        if value_162:
                            value_167 = local_t2p_l26_3953cfda15_102
                            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
                            value_166 = value_168
                        else:
                            value_169 = local_t2p_l33_2273933e52_157
                            value_166 = value_169
                        value_170 = value_166
                        value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_152, value_170, True)
                        value_172 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[A-Z]/", True)
                        local_t2p_l34_ff37ecc8ca_172 = value_172
                        value_174 = local_t2p_l34_ff37ecc8ca_172
                        value_175 = "test"
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                        value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_174, value_176, True)
                        local_t2p_l35_b2aa569bbd_177 = value_177
                        value_179 = local_t2p_l34_ff37ecc8ca_172
                        value_180 = local_t2p_l35_b2aa569bbd_177
                        value_181 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_179, value_180, True)
                        local_t2p_l36_817f2a98e4_181 = value_181
                        value_183 = local_t2p_l36_817f2a98e4_181
                        value_184 = local_t2p_l34_ff37ecc8ca_172
                        value_185 = local_t2p_l35_b2aa569bbd_177
                        value_186 = local_t2p_l22_ac72df1520_6
                        value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_186, "expected", True)
                        value_188 = _Cell(value_187)
                        value_189 = _Vector([value_188], 1)
                        local_t2p_l37_91a9f6584d_189 = _Cell(value_189)
                        value_191 = local_t2p_l37_91a9f6584d_189
                        value_192 = value_191
                        value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_183, value_184, value_185, value_192, True)
                        value_194 = value_193
                        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
                        if value_195:
                            value_196 = "Entrada inválida: se esperaba instanceof "
                            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                            value_198 = local_t2p_l22_ac72df1520_6
                            value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_198, "expected", True)
                            value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_199, True)
                            value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_197, value_200, True)
                            value_202 = ", recibido "
                            value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                            value_204 = local_t2p_l27_bbe1d21ecf_104
                            value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204, True)
                            value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_205, True)
                            value_207 = ""
                            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                            value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_206, value_208, True)
                            value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_203, value_209, True)
                            value_211 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_201, value_210, True)
                            raise _Return(value_211)
                        else:
                            pass
                        value_212 = "Entrada inválida: se esperaba "
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        value_214 = local_t2p_l25_e68f9c066f_100
                        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214, True)
                        value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_215, True)
                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_213, value_216, True)
                        value_218 = ", recibido "
                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                        value_220 = local_t2p_l27_bbe1d21ecf_104
                        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220, True)
                        value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_221, True)
                        value_223 = ""
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                        value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_222, value_224, True)
                        value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_219, value_225, True)
                        value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_217, value_226, True)
                        raise _Return(value_227)
                    value_99()
                else:
                    pass
                value_228 = local_t2p_l24_80c640f929_10
                value_229 = value_228 <= 1
                if value_229:
                    def value_230():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_231 = local_t2p_l22_ac72df1520_6
                        value_232 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_231, "values", True)
                        value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_232, "length", True)
                        value_234 = 1.0
                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_234,))
                        value_236 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_233, value_235, True)
                        value_237 = value_236
                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_237,))
                        value_239 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_238, True)
                        if value_239:
                            value_240 = "Entrada inválida: se esperaba "
                            value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                            value_242 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                            value_242 = value_242._value if not value_242._state else value_242.get()
                            value_243 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_242, True)
                            local_t2p_l38_1ba6fabe56_243 = value_243
                            value_245 = local_t2p_l38_1ba6fabe56_243
                            value_246 = "stringifyPrimitive"
                            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                            value_248 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_245, value_247, True)
                            local_t2p_l39_f5e4bdac94_248 = value_248
                            value_250 = local_t2p_l38_1ba6fabe56_243
                            value_251 = local_t2p_l39_f5e4bdac94_248
                            value_252 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_250, value_251, True)
                            local_t2p_l40_8779ef86a9_252 = value_252
                            value_254 = local_t2p_l40_8779ef86a9_252
                            value_255 = local_t2p_l38_1ba6fabe56_243
                            value_256 = local_t2p_l39_f5e4bdac94_248
                            value_257 = local_t2p_l22_ac72df1520_6
                            value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_257, "values", True)
                            value_259 = 0.0
                            value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_259,))
                            value_261 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_258, value_260, True)
                            value_262 = _Cell(value_261)
                            value_263 = _Vector([value_262], 1)
                            local_t2p_l41_2e65edf862_263 = _Cell(value_263)
                            value_265 = local_t2p_l41_2e65edf862_263
                            value_266 = value_265
                            value_267 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_254, value_255, value_256, value_266, True)
                            value_268 = value_267
                            value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_268, True)
                            value_270 = ""
                            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                            value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_269, value_271, True)
                            value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_241, value_272, True)
                            raise _Return(value_273)
                        else:
                            pass
                        value_274 = "Opción inválida: se esperaba una de "
                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                        value_276 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                        value_276 = value_276._value if not value_276._state else value_276.get()
                        value_277 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_276, True)
                        local_t2p_l42_cf6373f4d7_277 = value_277
                        value_279 = local_t2p_l42_cf6373f4d7_277
                        value_280 = "joinValues"
                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                        value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_279, value_281, True)
                        local_t2p_l43_afdf41e8b9_282 = value_282
                        value_284 = local_t2p_l42_cf6373f4d7_277
                        value_285 = local_t2p_l43_afdf41e8b9_282
                        value_286 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_284, value_285, True)
                        local_t2p_l44_98e87f3811_286 = value_286
                        value_288 = local_t2p_l44_98e87f3811_286
                        value_289 = local_t2p_l42_cf6373f4d7_277
                        value_290 = local_t2p_l43_afdf41e8b9_282
                        value_291 = local_t2p_l22_ac72df1520_6
                        value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_291, "values", True)
                        value_293 = _Cell(value_292)
                        value_294 = "|"
                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                        value_296 = _Cell(value_295)
                        value_297 = _Vector([value_293, value_296], 2)
                        local_t2p_l45_43479e4ff3_297 = _Cell(value_297)
                        value_299 = local_t2p_l45_43479e4ff3_297
                        value_300 = value_299
                        value_301 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_288, value_289, value_290, value_300, True)
                        value_302 = value_301
                        value_303 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_302, True)
                        value_304 = ""
                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                        value_306 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_303, value_305, True)
                        value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_275, value_306, True)
                        raise _Return(value_307)
                    value_230()
                else:
                    pass
                value_308 = local_t2p_l24_80c640f929_10
                value_309 = value_308 <= 2
                if value_309:
                    def value_310():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_311 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "adj", False, True)
                        local_t2p_l46_1d7e83e9bb_311 = value_311
                        value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sizing", False, True)
                        local_t2p_l47_e24738c294_313 = value_313
                        value_315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "origin", False, True)
                        local_t2p_l48_6e13c3f6c3_315 = value_315
                        value_317 = local_t2p_l46_1d7e83e9bb_311
                        value_318 = local_t2p_l22_ac72df1520_6
                        value_319 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_318, "inclusive", True)
                        value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_319, True)
                        if value_320:
                            value_322 = "<="
                            value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                            value_321 = value_323
                        else:
                            value_324 = "<"
                            value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                            value_321 = value_325
                        value_326 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_317, value_321, True)
                        value_327 = local_t2p_l47_e24738c294_313
                        value_328 = local_t2p_l16_0ee134e0ea_0
                        value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328, True)
                        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_331 = local_t2p_l22_ac72df1520_6
                        value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_331, "origin", True)
                        value_333 = _Cell(value_332)
                        value_334 = _Vector([value_333], 1)
                        local_t2p_l49_dfa465f779_334 = _Cell(value_334)
                        value_336 = local_t2p_l49_dfa465f779_334
                        value_337 = value_336
                        value_338 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_329, value_330, value_337, "getSizing", True, True)
                        value_339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_327, value_338, True)
                        value_340 = local_t2p_l48_6e13c3f6c3_315
                        value_341 = local_t2p_l18_8601e4b9fd_2
                        value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341, True)
                        value_343 = local_t2p_l22_ac72df1520_6
                        value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_343, "origin", True)
                        value_345 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_342, value_344, True)
                        local_t2p_l50_a93244f920_345 = value_345
                        value_347 = local_t2p_l50_a93244f920_345
                        value_348 = value_347.tag
                        value_349 = value_348 == 0
                        value_350 = value_349
                        if not value_349:
                            value_351 = local_t2p_l50_a93244f920_345
                            value_352 = value_351.tag
                            value_353 = value_352 == 1
                            value_350 = value_353
                        if value_350:
                            value_355 = local_t2p_l22_ac72df1520_6
                            value_356 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_355, "origin", True)
                            value_354 = value_356
                        else:
                            value_357 = local_t2p_l50_a93244f920_345
                            value_354 = value_357
                        value_358 = value_354
                        value_359 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_340, value_358, True)
                        value_360 = local_t2p_l47_e24738c294_313
                        value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_360, True)
                        value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_361, True)
                        if value_362:
                            value_363 = "Demasiado grande: se esperaba que "
                            value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_363,))
                            value_365 = local_t2p_l48_6e13c3f6c3_315
                            value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365, True)
                            local_t2p_l51_495981ac44_366 = value_366
                            value_368 = local_t2p_l51_495981ac44_366
                            value_369 = value_368.tag
                            value_370 = value_369 == 0
                            value_371 = value_370
                            if not value_370:
                                value_372 = local_t2p_l51_495981ac44_366
                                value_373 = value_372.tag
                                value_374 = value_373 == 1
                                value_371 = value_374
                            if value_371:
                                value_376 = "valor"
                                value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_376,))
                                value_375 = value_377
                            else:
                                value_378 = local_t2p_l51_495981ac44_366
                                value_375 = value_378
                            value_379 = value_375
                            value_380 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_379, True)
                            value_381 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_364, value_380, True)
                            value_382 = " tuviera "
                            value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                            value_384 = local_t2p_l46_1d7e83e9bb_311
                            value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384, True)
                            value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_385, True)
                            value_387 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_383, value_386, True)
                            value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_381, value_387, True)
                            value_389 = ""
                            value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_389,))
                            value_391 = local_t2p_l22_ac72df1520_6
                            value_392 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_391, "maximum", True)
                            local_t2p_l52_4223434bf1_392 = value_392
                            value_394 = local_t2p_l52_4223434bf1_392
                            value_395 = "toString"
                            value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                            value_397 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_394, value_396, True)
                            local_t2p_l53_5fc9cb59f5_397 = value_397
                            value_399 = local_t2p_l52_4223434bf1_392
                            value_400 = local_t2p_l53_5fc9cb59f5_397
                            value_401 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_399, value_400, True)
                            local_t2p_l54_0591951947_401 = value_401
                            value_403 = local_t2p_l54_0591951947_401
                            value_404 = local_t2p_l52_4223434bf1_392
                            value_405 = local_t2p_l53_5fc9cb59f5_397
                            value_406 = _Vector([], 0)
                            local_t2p_l55_88de113ff7_406 = _Cell(value_406)
                            value_408 = local_t2p_l55_88de113ff7_406
                            value_409 = value_408
                            value_410 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_403, value_404, value_405, value_409, True)
                            value_411 = value_410
                            value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_411, True)
                            value_413 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_390, value_412, True)
                            value_414 = " "
                            value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_414,))
                            value_416 = local_t2p_l47_e24738c294_313
                            value_417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_416, True)
                            value_418 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_417, "unit", True)
                            local_t2p_l56_3eec12e389_418 = value_418
                            value_420 = local_t2p_l56_3eec12e389_418
                            value_421 = value_420.tag
                            value_422 = value_421 == 0
                            value_423 = value_422
                            if not value_422:
                                value_424 = local_t2p_l56_3eec12e389_418
                                value_425 = value_424.tag
                                value_426 = value_425 == 1
                                value_423 = value_426
                            if value_423:
                                value_428 = "elementos"
                                value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
                                value_427 = value_429
                            else:
                                value_430 = local_t2p_l56_3eec12e389_418
                                value_427 = value_430
                            value_431 = value_427
                            value_432 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_431, True)
                            value_433 = ""
                            value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_433,))
                            value_435 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_432, value_434, True)
                            value_436 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_415, value_435, True)
                            value_437 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_413, value_436, True)
                            value_438 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_388, value_437, True)
                            raise _Return(value_438)
                        else:
                            pass
                        value_439 = "Demasiado grande: se esperaba que "
                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                        value_441 = local_t2p_l48_6e13c3f6c3_315
                        value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441, True)
                        local_t2p_l57_b6d032597d_442 = value_442
                        value_444 = local_t2p_l57_b6d032597d_442
                        value_445 = value_444.tag
                        value_446 = value_445 == 0
                        value_447 = value_446
                        if not value_446:
                            value_448 = local_t2p_l57_b6d032597d_442
                            value_449 = value_448.tag
                            value_450 = value_449 == 1
                            value_447 = value_450
                        if value_447:
                            value_452 = "valor"
                            value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_452,))
                            value_451 = value_453
                        else:
                            value_454 = local_t2p_l57_b6d032597d_442
                            value_451 = value_454
                        value_455 = value_451
                        value_456 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_455, True)
                        value_457 = " fuera "
                        value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
                        value_459 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_456, value_458, True)
                        value_460 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_440, value_459, True)
                        value_461 = local_t2p_l46_1d7e83e9bb_311
                        value_462 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_461, True)
                        value_463 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_462, True)
                        value_464 = ""
                        value_465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_464,))
                        value_466 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_463, value_465, True)
                        value_467 = local_t2p_l22_ac72df1520_6
                        value_468 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_467, "maximum", True)
                        local_t2p_l58_6c79e4146d_468 = value_468
                        value_470 = local_t2p_l58_6c79e4146d_468
                        value_471 = "toString"
                        value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_471,))
                        value_473 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_470, value_472, True)
                        local_t2p_l59_1390630493_473 = value_473
                        value_475 = local_t2p_l58_6c79e4146d_468
                        value_476 = local_t2p_l59_1390630493_473
                        value_477 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_475, value_476, True)
                        local_t2p_l60_9f8a8b22eb_477 = value_477
                        value_479 = local_t2p_l60_9f8a8b22eb_477
                        value_480 = local_t2p_l58_6c79e4146d_468
                        value_481 = local_t2p_l59_1390630493_473
                        value_482 = _Vector([], 0)
                        local_t2p_l61_2f58a2b6a6_482 = _Cell(value_482)
                        value_484 = local_t2p_l61_2f58a2b6a6_482
                        value_485 = value_484
                        value_486 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_479, value_480, value_481, value_485, True)
                        value_487 = value_486
                        value_488 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_487, True)
                        value_489 = ""
                        value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                        value_491 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_488, value_490, True)
                        value_492 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_466, value_491, True)
                        value_493 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_460, value_492, True)
                        raise _Return(value_493)
                    value_310()
                else:
                    pass
                value_494 = local_t2p_l24_80c640f929_10
                value_495 = value_494 <= 3
                if value_495:
                    def value_496():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_497 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "adj", False, True)
                        local_t2p_l62_b3013a9588_497 = value_497
                        value_499 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sizing", False, True)
                        local_t2p_l63_db453540ac_499 = value_499
                        value_501 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "origin", False, True)
                        local_t2p_l64_adcd6ff785_501 = value_501
                        value_503 = local_t2p_l62_b3013a9588_497
                        value_504 = local_t2p_l22_ac72df1520_6
                        value_505 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_504, "inclusive", True)
                        value_506 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_505, True)
                        if value_506:
                            value_508 = ">="
                            value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_508,))
                            value_507 = value_509
                        else:
                            value_510 = ">"
                            value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
                            value_507 = value_511
                        value_512 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_503, value_507, True)
                        value_513 = local_t2p_l63_db453540ac_499
                        value_514 = local_t2p_l16_0ee134e0ea_0
                        value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_514, True)
                        value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_517 = local_t2p_l22_ac72df1520_6
                        value_518 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_517, "origin", True)
                        value_519 = _Cell(value_518)
                        value_520 = _Vector([value_519], 1)
                        local_t2p_l65_f9c133897b_520 = _Cell(value_520)
                        value_522 = local_t2p_l65_f9c133897b_520
                        value_523 = value_522
                        value_524 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_515, value_516, value_523, "getSizing", True, True)
                        value_525 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_513, value_524, True)
                        value_526 = local_t2p_l64_adcd6ff785_501
                        value_527 = local_t2p_l18_8601e4b9fd_2
                        value_528 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_527, True)
                        value_529 = local_t2p_l22_ac72df1520_6
                        value_530 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_529, "origin", True)
                        value_531 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_528, value_530, True)
                        local_t2p_l66_5e235f308e_531 = value_531
                        value_533 = local_t2p_l66_5e235f308e_531
                        value_534 = value_533.tag
                        value_535 = value_534 == 0
                        value_536 = value_535
                        if not value_535:
                            value_537 = local_t2p_l66_5e235f308e_531
                            value_538 = value_537.tag
                            value_539 = value_538 == 1
                            value_536 = value_539
                        if value_536:
                            value_541 = local_t2p_l22_ac72df1520_6
                            value_542 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_541, "origin", True)
                            value_540 = value_542
                        else:
                            value_543 = local_t2p_l66_5e235f308e_531
                            value_540 = value_543
                        value_544 = value_540
                        value_545 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_526, value_544, True)
                        value_546 = local_t2p_l63_db453540ac_499
                        value_547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_546, True)
                        value_548 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_547, True)
                        if value_548:
                            value_549 = "Demasiado pequeño: se esperaba que "
                            value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_549,))
                            value_551 = local_t2p_l64_adcd6ff785_501
                            value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551, True)
                            value_553 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_552, True)
                            value_554 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_550, value_553, True)
                            value_555 = " tuviera "
                            value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_555,))
                            value_557 = local_t2p_l62_b3013a9588_497
                            value_558 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_557, True)
                            value_559 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_558, True)
                            value_560 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_556, value_559, True)
                            value_561 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_554, value_560, True)
                            value_562 = ""
                            value_563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_562,))
                            value_564 = local_t2p_l22_ac72df1520_6
                            value_565 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_564, "minimum", True)
                            local_t2p_l67_c324e1f797_565 = value_565
                            value_567 = local_t2p_l67_c324e1f797_565
                            value_568 = "toString"
                            value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_568,))
                            value_570 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_567, value_569, True)
                            local_t2p_l68_7c1e8a52bd_570 = value_570
                            value_572 = local_t2p_l67_c324e1f797_565
                            value_573 = local_t2p_l68_7c1e8a52bd_570
                            value_574 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_572, value_573, True)
                            local_t2p_l69_b7c6e616fa_574 = value_574
                            value_576 = local_t2p_l69_b7c6e616fa_574
                            value_577 = local_t2p_l67_c324e1f797_565
                            value_578 = local_t2p_l68_7c1e8a52bd_570
                            value_579 = _Vector([], 0)
                            local_t2p_l70_df915044d4_579 = _Cell(value_579)
                            value_581 = local_t2p_l70_df915044d4_579
                            value_582 = value_581
                            value_583 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_576, value_577, value_578, value_582, True)
                            value_584 = value_583
                            value_585 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_584, True)
                            value_586 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_563, value_585, True)
                            value_587 = " "
                            value_588 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_587,))
                            value_589 = local_t2p_l63_db453540ac_499
                            value_590 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_589, True)
                            value_591 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_590, "unit", True)
                            value_592 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_591, True)
                            value_593 = ""
                            value_594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_593,))
                            value_595 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_592, value_594, True)
                            value_596 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_588, value_595, True)
                            value_597 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_586, value_596, True)
                            value_598 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_561, value_597, True)
                            raise _Return(value_598)
                        else:
                            pass
                        value_599 = "Demasiado pequeño: se esperaba que "
                        value_600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_599,))
                        value_601 = local_t2p_l64_adcd6ff785_501
                        value_602 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_601, True)
                        value_603 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_602, True)
                        value_604 = " fuera "
                        value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
                        value_606 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_603, value_605, True)
                        value_607 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_600, value_606, True)
                        value_608 = local_t2p_l62_b3013a9588_497
                        value_609 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_608, True)
                        value_610 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_609, True)
                        value_611 = ""
                        value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_611,))
                        value_613 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_610, value_612, True)
                        value_614 = local_t2p_l22_ac72df1520_6
                        value_615 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_614, "minimum", True)
                        local_t2p_l71_410ee583b3_615 = value_615
                        value_617 = local_t2p_l71_410ee583b3_615
                        value_618 = "toString"
                        value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_618,))
                        value_620 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_617, value_619, True)
                        local_t2p_l72_8a8b358134_620 = value_620
                        value_622 = local_t2p_l71_410ee583b3_615
                        value_623 = local_t2p_l72_8a8b358134_620
                        value_624 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_622, value_623, True)
                        local_t2p_l73_0c46b7f83c_624 = value_624
                        value_626 = local_t2p_l73_0c46b7f83c_624
                        value_627 = local_t2p_l71_410ee583b3_615
                        value_628 = local_t2p_l72_8a8b358134_620
                        value_629 = _Vector([], 0)
                        local_t2p_l74_dfd2936577_629 = _Cell(value_629)
                        value_631 = local_t2p_l74_dfd2936577_629
                        value_632 = value_631
                        value_633 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_626, value_627, value_628, value_632, True)
                        value_634 = value_633
                        value_635 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_634, True)
                        value_636 = ""
                        value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_636,))
                        value_638 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_635, value_637, True)
                        value_639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_613, value_638, True)
                        value_640 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_607, value_639, True)
                        raise _Return(value_640)
                    value_496()
                else:
                    pass
                value_641 = local_t2p_l24_80c640f929_10
                value_642 = value_641 <= 4
                if value_642:
                    def value_643():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_644 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_issue", False, True)
                        local_t2p_l75_8904cfc5f1_644 = value_644
                        value_646 = local_t2p_l75_8904cfc5f1_644
                        value_647 = local_t2p_l22_ac72df1520_6
                        value_648 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_646, value_647, True)
                        value_649 = local_t2p_l75_8904cfc5f1_644
                        value_650 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_649, True)
                        value_651 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_650, "format", True)
                        value_652 = "starts_with"
                        value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
                        value_654 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_651, value_653, True)
                        value_655 = value_654
                        value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_655,))
                        value_657 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_656, True)
                        if value_657:
                            value_658 = "Cadena inválida: debe comenzar con \""
                            value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_658,))
                            value_660 = local_t2p_l75_8904cfc5f1_644
                            value_661 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_660, True)
                            value_662 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_661, "prefix", True)
                            value_663 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_662, True)
                            value_664 = "\""
                            value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_664,))
                            value_666 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_663, value_665, True)
                            value_667 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_659, value_666, True)
                            raise _Return(value_667)
                        else:
                            pass
                        value_668 = local_t2p_l75_8904cfc5f1_644
                        value_669 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_668, True)
                        value_670 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_669, "format", True)
                        value_671 = "ends_with"
                        value_672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_671,))
                        value_673 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_670, value_672, True)
                        value_674 = value_673
                        value_675 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_674,))
                        value_676 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_675, True)
                        if value_676:
                            value_677 = "Cadena inválida: debe terminar en \""
                            value_678 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_677,))
                            value_679 = local_t2p_l75_8904cfc5f1_644
                            value_680 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_679, True)
                            value_681 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_680, "suffix", True)
                            value_682 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_681, True)
                            value_683 = "\""
                            value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_683,))
                            value_685 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_682, value_684, True)
                            value_686 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_678, value_685, True)
                            raise _Return(value_686)
                        else:
                            pass
                        value_687 = local_t2p_l75_8904cfc5f1_644
                        value_688 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_687, True)
                        value_689 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_688, "format", True)
                        value_690 = "includes"
                        value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_690,))
                        value_692 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_689, value_691, True)
                        value_693 = value_692
                        value_694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_693,))
                        value_695 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_694, True)
                        if value_695:
                            value_696 = "Cadena inválida: debe incluir \""
                            value_697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_696,))
                            value_698 = local_t2p_l75_8904cfc5f1_644
                            value_699 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_698, True)
                            value_700 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_699, "includes", True)
                            value_701 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_700, True)
                            value_702 = "\""
                            value_703 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_702,))
                            value_704 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_701, value_703, True)
                            value_705 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_697, value_704, True)
                            raise _Return(value_705)
                        else:
                            pass
                        value_706 = local_t2p_l75_8904cfc5f1_644
                        value_707 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_706, True)
                        value_708 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_707, "format", True)
                        value_709 = "regex"
                        value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_709,))
                        value_711 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_708, value_710, True)
                        value_712 = value_711
                        value_713 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_712,))
                        value_714 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_713, True)
                        if value_714:
                            value_715 = "Cadena inválida: debe coincidir con el patrón "
                            value_716 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_715,))
                            value_717 = local_t2p_l75_8904cfc5f1_644
                            value_718 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_717, True)
                            value_719 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_718, "pattern", True)
                            value_720 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_719, True)
                            value_721 = ""
                            value_722 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_721,))
                            value_723 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_720, value_722, True)
                            value_724 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_716, value_723, True)
                            raise _Return(value_724)
                        else:
                            pass
                        value_725 = "Inválido "
                        value_726 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_725,))
                        value_727 = local_t2p_l17_abcbcd630c_1
                        value_728 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_727, True)
                        value_729 = local_t2p_l75_8904cfc5f1_644
                        value_730 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_729, True)
                        value_731 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_730, "format", True)
                        value_732 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_728, value_731, True)
                        local_t2p_l76_7abea40ec6_732 = value_732
                        value_734 = local_t2p_l76_7abea40ec6_732
                        value_735 = value_734.tag
                        value_736 = value_735 == 0
                        value_737 = value_736
                        if not value_736:
                            value_738 = local_t2p_l76_7abea40ec6_732
                            value_739 = value_738.tag
                            value_740 = value_739 == 1
                            value_737 = value_740
                        if value_737:
                            value_742 = local_t2p_l22_ac72df1520_6
                            value_743 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_742, "format", True)
                            value_741 = value_743
                        else:
                            value_744 = local_t2p_l76_7abea40ec6_732
                            value_741 = value_744
                        value_745 = value_741
                        value_746 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_745, True)
                        value_747 = ""
                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_747,))
                        value_749 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_746, value_748, True)
                        value_750 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_726, value_749, True)
                        raise _Return(value_750)
                    value_643()
                else:
                    pass
                value_751 = local_t2p_l24_80c640f929_10
                value_752 = value_751 <= 5
                if value_752:
                    def value_753():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_754 = "Número inválido: debe ser múltiplo de "
                        value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_754,))
                        value_756 = local_t2p_l22_ac72df1520_6
                        value_757 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_756, "divisor", True)
                        value_758 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_757, True)
                        value_759 = ""
                        value_760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_759,))
                        value_761 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_758, value_760, True)
                        value_762 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_755, value_761, True)
                        raise _Return(value_762)
                    value_753()
                else:
                    pass
                value_763 = local_t2p_l24_80c640f929_10
                value_764 = value_763 <= 6
                if value_764:
                    def value_765():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_766 = "Llave"
                        value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_766,))
                        value_768 = local_t2p_l22_ac72df1520_6
                        value_769 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_768, "keys", True)
                        value_770 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_769, "length", True)
                        value_771 = 1.0
                        value_772 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_771,))
                        value_773 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_770, value_772, "Gt", True)
                        value_774 = value_773
                        value_775 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_774,))
                        value_776 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_775, True)
                        if value_776:
                            value_778 = "s"
                            value_779 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_778,))
                            value_777 = value_779
                        else:
                            value_780 = ""
                            value_781 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_780,))
                            value_777 = value_781
                        value_782 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_777, True)
                        value_783 = " desconocida"
                        value_784 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_783,))
                        value_785 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_782, value_784, True)
                        value_786 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_767, value_785, True)
                        value_787 = local_t2p_l22_ac72df1520_6
                        value_788 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_787, "keys", True)
                        value_789 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_788, "length", True)
                        value_790 = 1.0
                        value_791 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_790,))
                        value_792 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_789, value_791, "Gt", True)
                        value_793 = value_792
                        value_794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_793,))
                        value_795 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_794, True)
                        if value_795:
                            value_797 = "s"
                            value_798 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_797,))
                            value_796 = value_798
                        else:
                            value_799 = ""
                            value_800 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_799,))
                            value_796 = value_800
                        value_801 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_796, True)
                        value_802 = ": "
                        value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_802,))
                        value_804 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_801, value_803, True)
                        value_805 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                        value_805 = value_805._value if not value_805._state else value_805.get()
                        value_806 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_805, True)
                        local_t2p_l77_93acd82ba8_806 = value_806
                        value_808 = local_t2p_l77_93acd82ba8_806
                        value_809 = "joinValues"
                        value_810 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_809,))
                        value_811 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_808, value_810, True)
                        local_t2p_l78_74f2c69a00_811 = value_811
                        value_813 = local_t2p_l77_93acd82ba8_806
                        value_814 = local_t2p_l78_74f2c69a00_811
                        value_815 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_813, value_814, True)
                        local_t2p_l79_e582939d8a_815 = value_815
                        value_817 = local_t2p_l79_e582939d8a_815
                        value_818 = local_t2p_l77_93acd82ba8_806
                        value_819 = local_t2p_l78_74f2c69a00_811
                        value_820 = local_t2p_l22_ac72df1520_6
                        value_821 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_820, "keys", True)
                        value_822 = _Cell(value_821)
                        value_823 = ", "
                        value_824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_823,))
                        value_825 = _Cell(value_824)
                        value_826 = _Vector([value_822, value_825], 2)
                        local_t2p_l80_57d75c6e32_826 = _Cell(value_826)
                        value_828 = local_t2p_l80_57d75c6e32_826
                        value_829 = value_828
                        value_830 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_817, value_818, value_819, value_829, True)
                        value_831 = value_830
                        value_832 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_831, True)
                        value_833 = ""
                        value_834 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_833,))
                        value_835 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_832, value_834, True)
                        value_836 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_804, value_835, True)
                        value_837 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_786, value_836, True)
                        raise _Return(value_837)
                    value_765()
                else:
                    pass
                value_838 = local_t2p_l24_80c640f929_10
                value_839 = value_838 <= 7
                if value_839:
                    def value_840():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_841 = "Llave inválida en "
                        value_842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_841,))
                        value_843 = local_t2p_l18_8601e4b9fd_2
                        value_844 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_843, True)
                        value_845 = local_t2p_l22_ac72df1520_6
                        value_846 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_845, "origin", True)
                        value_847 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_844, value_846, True)
                        local_t2p_l81_ac80d6242e_847 = value_847
                        value_849 = local_t2p_l81_ac80d6242e_847
                        value_850 = value_849.tag
                        value_851 = value_850 == 0
                        value_852 = value_851
                        if not value_851:
                            value_853 = local_t2p_l81_ac80d6242e_847
                            value_854 = value_853.tag
                            value_855 = value_854 == 1
                            value_852 = value_855
                        if value_852:
                            value_857 = local_t2p_l22_ac72df1520_6
                            value_858 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_857, "origin", True)
                            value_856 = value_858
                        else:
                            value_859 = local_t2p_l81_ac80d6242e_847
                            value_856 = value_859
                        value_860 = value_856
                        value_861 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_860, True)
                        value_862 = ""
                        value_863 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_862,))
                        value_864 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_861, value_863, True)
                        value_865 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_842, value_864, True)
                        raise _Return(value_865)
                    value_840()
                else:
                    pass
                value_866 = local_t2p_l24_80c640f929_10
                value_867 = value_866 <= 8
                if value_867:
                    def value_868():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_869 = "Entrada inválida"
                        value_870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_869,))
                        raise _Return(value_870)
                    value_868()
                else:
                    pass
                value_871 = local_t2p_l24_80c640f929_10
                value_872 = value_871 <= 9
                if value_872:
                    def value_873():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_874 = "Valor inválido en "
                        value_875 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_874,))
                        value_876 = local_t2p_l18_8601e4b9fd_2
                        value_877 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_876, True)
                        value_878 = local_t2p_l22_ac72df1520_6
                        value_879 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_878, "origin", True)
                        value_880 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_877, value_879, True)
                        local_t2p_l82_620cd159b2_880 = value_880
                        value_882 = local_t2p_l82_620cd159b2_880
                        value_883 = value_882.tag
                        value_884 = value_883 == 0
                        value_885 = value_884
                        if not value_884:
                            value_886 = local_t2p_l82_620cd159b2_880
                            value_887 = value_886.tag
                            value_888 = value_887 == 1
                            value_885 = value_888
                        if value_885:
                            value_890 = local_t2p_l22_ac72df1520_6
                            value_891 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_890, "origin", True)
                            value_889 = value_891
                        else:
                            value_892 = local_t2p_l82_620cd159b2_880
                            value_889 = value_892
                        value_893 = value_889
                        value_894 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_893, True)
                        value_895 = ""
                        value_896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_895,))
                        value_897 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_894, value_896, True)
                        value_898 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_875, value_897, True)
                        raise _Return(value_898)
                    value_873()
                else:
                    pass
                value_899 = local_t2p_l24_80c640f929_10
                value_900 = value_899 <= 10
                if value_900:
                    def value_901():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_902 = "Entrada inválida"
                        value_903 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_902,))
                        raise _Return(value_903)
                    value_901()
                else:
                    pass
            except _Thrown as value_13:
                if value_13.type_key == "_exception_43cd24125bf0e7":
                    local_t2p_l83_8862fa430a_903 = _Cell(value_13.value)
                else:
                    raise
        except BaseException as value_13:
            value_12 = value_13
        if not isinstance(value_12, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_12):
                    pass
            except BaseException as value_13:
                value_12 = value_13
        if value_12 is not None:
            raise value_12
        value_905 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_905)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, local_t2p_l88_53a4f681e3_4, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
        local_t2p_l86_e42fdd540d_2 = local_t2p_l86_e42fdd540d_2._value if not local_t2p_l86_e42fdd540d_2._state else local_t2p_l86_e42fdd540d_2.get()
        local_t2p_l87_b8501ed3b0_3 = local_t2p_l87_b8501ed3b0_3._value if not local_t2p_l87_b8501ed3b0_3._state else local_t2p_l87_b8501ed3b0_3.get()
        local_t2p_l88_53a4f681e3_4 = local_t2p_l88_53a4f681e3_4._value if not local_t2p_l88_53a4f681e3_4._state else local_t2p_l88_53a4f681e3_4.get()
        local_t2p_l90_7eadb0def4_6 = local_t2p_l90_7eadb0def4_6._value if not local_t2p_l90_7eadb0def4_6._state else local_t2p_l90_7eadb0def4_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f = True
    try:
        value_8 = local_t2p_l84_b80febd6a6_0
        value_9 = local_t2p_l85_d19e62c43f_1
        value_10 = local_t2p_l86_e42fdd540d_2
        value_11 = local_t2p_l90_7eadb0def4_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l87_b8501ed3b0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l88_53a4f681e3_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l90_7eadb0def4_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn____npm_cache_packages_e149b34141797f1bdf_6ab219e218(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getSizing", True, True)
        local_t2p_l94_457d2acd90_4 = value_4
        value_6 = local_t2p_l94_457d2acd90_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Sizable", False, True)
        local_t2p_l95_83189293b8_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FormatDictionary", False, True)
        local_t2p_l96_15cb31a92e_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "TypeDictionary", False, True)
        local_t2p_l97_710aa6b62f_13 = value_13
        value_15 = local_t2p_l94_457d2acd90_4
        value_16 = local_t2p_l95_83189293b8_9
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_09111166e5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_09111166e5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_09111166e5), (state, capture0,))
        value_21 = value_18(value_17)
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getSizing", 1.0, "function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }", True, True, value_21, True)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_15, value_22, True)
        value_24 = local_t2p_l95_83189293b8_9
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l98_fb80d8a83a_25 = value_25
        value_27 = local_t2p_l98_fb80d8a83a_25
        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l99_92f082e013_28 = value_28
        value_30 = local_t2p_l99_92f082e013_28
        value_31 = "caracteres"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "unit", value_32, True)
        value_34 = local_t2p_l99_92f082e013_28
        value_35 = "tener"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "verb", value_36, True)
        value_38 = local_t2p_l99_92f082e013_28
        value_39 = value_38
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "string", value_39, True)
        value_41 = local_t2p_l98_fb80d8a83a_25
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l100_b145b592de_42 = value_42
        value_44 = local_t2p_l100_b145b592de_42
        value_45 = "bytes"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "unit", value_46, True)
        value_48 = local_t2p_l100_b145b592de_42
        value_49 = "tener"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "verb", value_50, True)
        value_52 = local_t2p_l100_b145b592de_42
        value_53 = value_52
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "file", value_53, True)
        value_55 = local_t2p_l98_fb80d8a83a_25
        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l101_11840e347f_56 = value_56
        value_58 = local_t2p_l101_11840e347f_56
        value_59 = "elementos"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, "unit", value_60, True)
        value_62 = local_t2p_l101_11840e347f_56
        value_63 = "tener"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_62, "verb", value_64, True)
        value_66 = local_t2p_l101_11840e347f_56
        value_67 = value_66
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_55, "array", value_67, True)
        value_69 = local_t2p_l98_fb80d8a83a_25
        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l102_cfdbf1cea5_70 = value_70
        value_72 = local_t2p_l102_cfdbf1cea5_70
        value_73 = "elementos"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "unit", value_74, True)
        value_76 = local_t2p_l102_cfdbf1cea5_70
        value_77 = "tener"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "verb", value_78, True)
        value_80 = local_t2p_l102_cfdbf1cea5_70
        value_81 = value_80
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "set", value_81, True)
        value_83 = local_t2p_l98_fb80d8a83a_25
        value_84 = value_83
        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_84, True)
        value_86 = local_t2p_l96_15cb31a92e_11
        value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l103_c6600a5705_87 = value_87
        value_89 = local_t2p_l103_c6600a5705_87
        value_90 = "entrada"
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_89, "regex", value_91, True)
        value_93 = local_t2p_l103_c6600a5705_87
        value_94 = "dirección de correo electrónico"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_93, "email", value_95, True)
        value_97 = local_t2p_l103_c6600a5705_87
        value_98 = "URL"
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_97, "url", value_99, True)
        value_101 = local_t2p_l103_c6600a5705_87
        value_102 = "emoji"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_101, "emoji", value_103, True)
        value_105 = local_t2p_l103_c6600a5705_87
        value_106 = "UUID"
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_105, "uuid", value_107, True)
        value_109 = local_t2p_l103_c6600a5705_87
        value_110 = "UUIDv4"
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "uuidv4", value_111, True)
        value_113 = local_t2p_l103_c6600a5705_87
        value_114 = "UUIDv6"
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, "uuidv6", value_115, True)
        value_117 = local_t2p_l103_c6600a5705_87
        value_118 = "nanoid"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "nanoid", value_119, True)
        value_121 = local_t2p_l103_c6600a5705_87
        value_122 = "GUID"
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
        value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, "guid", value_123, True)
        value_125 = local_t2p_l103_c6600a5705_87
        value_126 = "cuid"
        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
        value_128 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_125, "cuid", value_127, True)
        value_129 = local_t2p_l103_c6600a5705_87
        value_130 = "cuid2"
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
        value_132 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_129, "cuid2", value_131, True)
        value_133 = local_t2p_l103_c6600a5705_87
        value_134 = "ULID"
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
        value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_133, "ulid", value_135, True)
        value_137 = local_t2p_l103_c6600a5705_87
        value_138 = "XID"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_137, "xid", value_139, True)
        value_141 = local_t2p_l103_c6600a5705_87
        value_142 = "KSUID"
        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
        value_144 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_141, "ksuid", value_143, True)
        value_145 = local_t2p_l103_c6600a5705_87
        value_146 = "fecha y hora ISO"
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
        value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_145, "datetime", value_147, True)
        value_149 = local_t2p_l103_c6600a5705_87
        value_150 = "fecha ISO"
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
        value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_149, "date", value_151, True)
        value_153 = local_t2p_l103_c6600a5705_87
        value_154 = "hora ISO"
        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
        value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_153, "time", value_155, True)
        value_157 = local_t2p_l103_c6600a5705_87
        value_158 = "duración ISO"
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
        value_160 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_157, "duration", value_159, True)
        value_161 = local_t2p_l103_c6600a5705_87
        value_162 = "dirección IPv4"
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
        value_164 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_161, "ipv4", value_163, True)
        value_165 = local_t2p_l103_c6600a5705_87
        value_166 = "dirección IPv6"
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
        value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_165, "ipv6", value_167, True)
        value_169 = local_t2p_l103_c6600a5705_87
        value_170 = "dirección MAC"
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
        value_172 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_169, "mac", value_171, True)
        value_173 = local_t2p_l103_c6600a5705_87
        value_174 = "rango IPv4"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_173, "cidrv4", value_175, True)
        value_177 = local_t2p_l103_c6600a5705_87
        value_178 = "rango IPv6"
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
        value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_177, "cidrv6", value_179, True)
        value_181 = local_t2p_l103_c6600a5705_87
        value_182 = "cadena codificada en base64"
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
        value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_181, "base64", value_183, True)
        value_185 = local_t2p_l103_c6600a5705_87
        value_186 = "URL codificada en base64"
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
        value_188 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_185, "base64url", value_187, True)
        value_189 = local_t2p_l103_c6600a5705_87
        value_190 = "cadena JSON"
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
        value_192 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_189, "json_string", value_191, True)
        value_193 = local_t2p_l103_c6600a5705_87
        value_194 = "número E.164"
        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
        value_196 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_193, "e164", value_195, True)
        value_197 = local_t2p_l103_c6600a5705_87
        value_198 = "número de tarjeta de crédito"
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
        value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_197, "credit_card", value_199, True)
        value_201 = local_t2p_l103_c6600a5705_87
        value_202 = "código de moneda"
        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
        value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_201, "currency_code", value_203, True)
        value_205 = local_t2p_l103_c6600a5705_87
        value_206 = "IBAN"
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
        value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_205, "iban", value_207, True)
        value_209 = local_t2p_l103_c6600a5705_87
        value_210 = "JWT"
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
        value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_209, "jwt", value_211, True)
        value_213 = local_t2p_l103_c6600a5705_87
        value_214 = "entrada"
        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
        value_216 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_213, "template_literal", value_215, True)
        value_217 = local_t2p_l103_c6600a5705_87
        value_218 = value_217
        value_219 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_218, True)
        value_220 = local_t2p_l97_710aa6b62f_13
        value_221 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l104_7e36effbcb_221 = value_221
        value_223 = local_t2p_l104_7e36effbcb_221
        value_224 = "NaN"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_223, "nan", value_225, True)
        value_227 = local_t2p_l104_7e36effbcb_221
        value_228 = "texto"
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_227, "string", value_229, True)
        value_231 = local_t2p_l104_7e36effbcb_221
        value_232 = "número"
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
        value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_231, "number", value_233, True)
        value_235 = local_t2p_l104_7e36effbcb_221
        value_236 = "booleano"
        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
        value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_235, "boolean", value_237, True)
        value_239 = local_t2p_l104_7e36effbcb_221
        value_240 = "arreglo"
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
        value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_239, "array", value_241, True)
        value_243 = local_t2p_l104_7e36effbcb_221
        value_244 = "objeto"
        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
        value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_243, "object", value_245, True)
        value_247 = local_t2p_l104_7e36effbcb_221
        value_248 = "conjunto"
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
        value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_247, "set", value_249, True)
        value_251 = local_t2p_l104_7e36effbcb_221
        value_252 = "archivo"
        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
        value_254 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_251, "file", value_253, True)
        value_255 = local_t2p_l104_7e36effbcb_221
        value_256 = "fecha"
        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
        value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_255, "date", value_257, True)
        value_259 = local_t2p_l104_7e36effbcb_221
        value_260 = "número grande"
        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
        value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_259, "bigint", value_261, True)
        value_263 = local_t2p_l104_7e36effbcb_221
        value_264 = "símbolo"
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
        value_266 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_263, "symbol", value_265, True)
        value_267 = local_t2p_l104_7e36effbcb_221
        value_268 = "indefinido"
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
        value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_267, "undefined", value_269, True)
        value_271 = local_t2p_l104_7e36effbcb_221
        value_272 = "nulo"
        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
        value_274 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_271, "null", value_273, True)
        value_275 = local_t2p_l104_7e36effbcb_221
        value_276 = "función"
        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
        value_278 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_275, "function", value_277, True)
        value_279 = local_t2p_l104_7e36effbcb_221
        value_280 = "mapa"
        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
        value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_279, "map", value_281, True)
        value_283 = local_t2p_l104_7e36effbcb_221
        value_284 = "registro"
        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
        value_286 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_283, "record", value_285, True)
        value_287 = local_t2p_l104_7e36effbcb_221
        value_288 = "tupla"
        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
        value_290 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_287, "tuple", value_289, True)
        value_291 = local_t2p_l104_7e36effbcb_221
        value_292 = "enumeración"
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
        value_294 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_291, "enum", value_293, True)
        value_295 = local_t2p_l104_7e36effbcb_221
        value_296 = "unión"
        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
        value_298 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_295, "union", value_297, True)
        value_299 = local_t2p_l104_7e36effbcb_221
        value_300 = "literal"
        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
        value_302 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_299, "literal", value_301, True)
        value_303 = local_t2p_l104_7e36effbcb_221
        value_304 = "promesa"
        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
        value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_303, "promise", value_305, True)
        value_307 = local_t2p_l104_7e36effbcb_221
        value_308 = "vacío"
        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
        value_310 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_307, "void", value_309, True)
        value_311 = local_t2p_l104_7e36effbcb_221
        value_312 = "nunca"
        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
        value_314 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_311, "never", value_313, True)
        value_315 = local_t2p_l104_7e36effbcb_221
        value_316 = "desconocido"
        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
        value_318 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_315, "unknown", value_317, True)
        value_319 = local_t2p_l104_7e36effbcb_221
        value_320 = "cualquiera"
        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
        value_322 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_319, "any", value_321, True)
        value_323 = local_t2p_l104_7e36effbcb_221
        value_324 = value_323
        value_325 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_220, value_324, True)
        value_326 = local_t2p_l94_457d2acd90_4
        value_327 = _Cell(value_326)
        value_328 = local_t2p_l96_15cb31a92e_11
        value_329 = _Cell(value_328)
        value_330 = local_t2p_l97_710aa6b62f_13
        value_331 = _Cell(value_330)
        def value_332(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_333 = capture0._value if not capture0._state else capture0.get()
                value_334 = _Cell(value_333)
                value_335 = capture1._value if not capture1._state else capture1.get()
                value_336 = _Cell(value_335)
                value_337 = capture2._value if not capture2._state else capture2.get()
                value_338 = _Cell(value_337)
                return value_332(value_334, value_336, value_338)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f9a8b4577f), (state, capture0, capture1, capture2,))
        value_339 = value_332(value_327, value_329, value_331)
        value_340 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Entrada inválida: se esperaba instanceof ${issue.expected}, recibido ${received}`;\n                }\n                return `Entrada inválida: se esperaba ${expected}, recibido ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Entrada inválida: se esperaba ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Opción inválida: se esperaba una de ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing)\n                    return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} tuviera ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                return `Demasiado grande: se esperaba que ${origin ?? \"valor\"} fuera ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                if (sizing) {\n                    return `Demasiado pequeño: se esperaba que ${origin} tuviera ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Demasiado pequeño: se esperaba que ${origin} fuera ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Cadena inválida: debe comenzar con \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Cadena inválida: debe terminar en \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Cadena inválida: debe incluir \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Cadena inválida: debe coincidir con el patrón ${_issue.pattern}`;\n                return `Inválido ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Número inválido: debe ser múltiplo de ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Llave${issue.keys.length > 1 ? \"s\" : \"\"} desconocida${issue.keys.length > 1 ? \"s\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Llave inválida en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            case \"invalid_union\":\n                return \"Entrada inválida\";\n            case \"invalid_element\":\n                return `Valor inválido en ${TypeDictionary[issue.origin] ?? issue.origin}`;\n            default:\n                return `Entrada inválida`;\n        }\n    }", False, True, value_339, True)
        return value_340
        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_341
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6494fbbc83"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l108_d9cd7b3475_3 = local_t2p_l108_d9cd7b3475_3._value if not local_t2p_l108_d9cd7b3475_3._state else local_t2p_l108_d9cd7b3475_3.get()
    try:
        value_5 = local_t2p_l108_d9cd7b3475_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l105_94afa48e74_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l106_ce297db04e_1
        value_10 = _Cell(value_9)
        value_11 = fn____npm_cache_packages_e149b34141797f1bdf_db10ad8929(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44 = True
    try:
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l113_2af19f2002_5 = value_5
        value_7 = local_t2p_l113_2af19f2002_5
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_bdddd35ab8
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "error", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _Vector([], 0)
        local_t2p_l114_c1b047f1d0_11 = _Cell(value_11)
        value_13 = local_t2p_l114_c1b047f1d0_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_14, "error", True, True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "localeError", value_15, True)
        value_17 = local_t2p_l113_2af19f2002_5
        value_18 = value_17
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2, local_t2p_l118_0f6ac37989_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
        local_t2p_l116_1b5eaeac14_1 = local_t2p_l116_1b5eaeac14_1._value if not local_t2p_l116_1b5eaeac14_1._state else local_t2p_l116_1b5eaeac14_1.get()
        local_t2p_l117_eddef7ff3e_2 = local_t2p_l117_eddef7ff3e_2._value if not local_t2p_l117_eddef7ff3e_2._state else local_t2p_l117_eddef7ff3e_2.get()
        local_t2p_l118_0f6ac37989_3 = local_t2p_l118_0f6ac37989_3._value if not local_t2p_l118_0f6ac37989_3._state else local_t2p_l118_0f6ac37989_3.get()
    try:
        value_5 = local_t2p_l118_0f6ac37989_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l115_7d3eede67d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l116_1b5eaeac14_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l117_eddef7ff3e_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_0ae6f8af44(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b0b99832c8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b0b99832c8"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_a783641f81(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a783641f81"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_36602b18a4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be = False
def fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_82a96f9f44), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_730f811f2c), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5993cd974b), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3344018fc5), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8fe8a6449 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f026a20cac), (state, ))
        value_2 = value_1()
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "default", 0.0, "function () {\n    return {\n        localeError: error(),\n    };\n}", True, True, value_2, True)
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, "default", value_3, True)
        return value_4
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
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_be84498b2d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be84498b2d"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_f83aae64be(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
