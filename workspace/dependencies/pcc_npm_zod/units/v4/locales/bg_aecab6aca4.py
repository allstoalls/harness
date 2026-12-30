# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_728ecfc0e8(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f62675f6a73_s7432705f7377697463685f627265616b5f31373730"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_728ecfc0e8._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_728ecfc0e8(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4984d81164 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4984d81164(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4984d81164"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4984d81164, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4984d81164:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4984d81164 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7abee8c748
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_251c31c50f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_251c31c50f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_251c31c50f), (state, ))
        value_3 = value_2()
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 0.0, "() => {\n    const Sizable = {\n        string: { unit: \"символа\", verb: \"да съдържа\" },\n        file: { unit: \"байта\", verb: \"да съдържа\" },\n        array: { unit: \"елемента\", verb: \"да съдържа\" },\n        set: { unit: \"елемента\", verb: \"да съдържа\" },\n        map: { unit: \"елемента\", verb: \"да съдържа\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"вход\",\n        email: \"имейл адрес\",\n        url: \"URL\",\n        emoji: \"емоджи\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO време\",\n        date: \"ISO дата\",\n        time: \"ISO време\",\n        duration: \"ISO продължителност\",\n        ipv4: \"IPv4 адрес\",\n        ipv6: \"IPv6 адрес\",\n        mac: \"MAC адрес\",\n        cidrv4: \"IPv4 диапазон\",\n        cidrv6: \"IPv6 диапазон\",\n        base64: \"base64-кодиран низ\",\n        base64url: \"base64url-кодиран низ\",\n        json_string: \"JSON низ\",\n        e164: \"E.164 номер\",\n        credit_card: \"номер на кредитна карта\",\n        currency_code: \"код на валута\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"вход\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        number: \"число\",\n        array: \"масив\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Невалиден вход: очакван instanceof ${issue.expected}, получен ${received}`;\n                }\n                return `Невалиден вход: очакван ${expected}, получен ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Невалиден вход: очакван ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Невалидна опция: очаквано едно от ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Твърде голямо: очаква се ${issue.origin ?? \"стойност\"} да съдържа ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"елемента\"}`;\n                return `Твърде голямо: очаква се ${issue.origin ?? \"стойност\"} да бъде ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Твърде малко: очаква се ${issue.origin} да съдържа ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Твърде малко: очаква се ${issue.origin} да бъде ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Невалиден низ: трябва да започва с \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Невалиден низ: трябва да завършва с \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Невалиден низ: трябва да включва \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Невалиден низ: трябва да съвпада с ${_issue.pattern}`;\n                let invalid_adj = \"Невалиден\";\n                if (_issue.format === \"emoji\")\n                    invalid_adj = \"Невалидно\";\n                if (_issue.format === \"datetime\")\n                    invalid_adj = \"Невалидно\";\n                if (_issue.format === \"date\")\n                    invalid_adj = \"Невалидна\";\n                if (_issue.format === \"time\")\n                    invalid_adj = \"Невалидно\";\n                if (_issue.format === \"duration\")\n                    invalid_adj = \"Невалидна\";\n                return `${invalid_adj} ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Невалидно число: трябва да бъде кратно на ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Неразпознат${issue.keys.length > 1 ? \"и\" : \"\"} ключ${issue.keys.length > 1 ? \"ове\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Невалиден ключ в ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Невалиден вход\";\n            case \"invalid_element\":\n                return `Невалидна стойност в ${issue.origin}`;\n            default:\n                return `Невалиден вход`;\n        }\n    };\n}", False, True, value_3, True)
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7eb6fb0a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7eb6fb0a2(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7eb6fb0a2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7eb6fb0a2, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7eb6fb0a2:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7eb6fb0a2 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_37bdc2ee56(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_37bdc2ee56, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_37bdc2ee56), (state, ))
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

def fn____npm_cache_packages_e149b34141797f1bdf_e484b5b73e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e484b5b73e"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed424de1ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed424de1ba(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed424de1ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed424de1ba, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed424de1ba:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed424de1ba = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_48be6aa883 = False
def fn____npm_cache_packages_e149b34141797f1bdf_48be6aa883(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_48be6aa883"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l9_48b1474cb7_5 = local_t2p_l9_48b1474cb7_5._value if not local_t2p_l9_48b1474cb7_5._state else local_t2p_l9_48b1474cb7_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_48be6aa883, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_48be6aa883:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_48be6aa883 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_92634cc858 = False
def fn____npm_cache_packages_e149b34141797f1bdf_92634cc858(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_92634cc858"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
        local_t2p_l13_7c5e0b83ce_2 = local_t2p_l13_7c5e0b83ce_2._value if not local_t2p_l13_7c5e0b83ce_2._state else local_t2p_l13_7c5e0b83ce_2.get()
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
        local_t2p_l15_c11a0aeb31_4 = local_t2p_l15_c11a0aeb31_4._value if not local_t2p_l15_c11a0aeb31_4._state else local_t2p_l15_c11a0aeb31_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_92634cc858, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_92634cc858:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_92634cc858 = True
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
        value_17 = fn____npm_cache_packages_e149b34141797f1bdf_48be6aa883(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94fd5bee94 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94fd5bee94(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94fd5bee94"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
        local_t2p_l22_ac72df1520_6 = local_t2p_l22_ac72df1520_6._value if not local_t2p_l22_ac72df1520_6._state else local_t2p_l22_ac72df1520_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94fd5bee94, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94fd5bee94:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94fd5bee94 = True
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
                            value_196 = "Невалиден вход: очакван instanceof "
                            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                            value_198 = local_t2p_l22_ac72df1520_6
                            value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_198, "expected", True)
                            value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_199, True)
                            value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_197, value_200, True)
                            value_202 = ", получен "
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
                        value_212 = "Невалиден вход: очакван "
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        value_214 = local_t2p_l25_e68f9c066f_100
                        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214, True)
                        value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_215, True)
                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_213, value_216, True)
                        value_218 = ", получен "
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
                            value_240 = "Невалиден вход: очакван "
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
                        value_274 = "Невалидна опция: очаквано едно от "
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
                        value_315 = local_t2p_l46_1d7e83e9bb_311
                        value_316 = local_t2p_l22_ac72df1520_6
                        value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_316, "inclusive", True)
                        value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_317, True)
                        if value_318:
                            value_320 = "<="
                            value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                            value_319 = value_321
                        else:
                            value_322 = "<"
                            value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                            value_319 = value_323
                        value_324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_315, value_319, True)
                        value_325 = local_t2p_l47_e24738c294_313
                        value_326 = local_t2p_l16_0ee134e0ea_0
                        value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326, True)
                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_329 = local_t2p_l22_ac72df1520_6
                        value_330 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_329, "origin", True)
                        value_331 = _Cell(value_330)
                        value_332 = _Vector([value_331], 1)
                        local_t2p_l48_6e13c3f6c3_332 = _Cell(value_332)
                        value_334 = local_t2p_l48_6e13c3f6c3_332
                        value_335 = value_334
                        value_336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_327, value_328, value_335, "getSizing", True, True)
                        value_337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_325, value_336, True)
                        value_338 = local_t2p_l47_e24738c294_313
                        value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338, True)
                        value_340 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_339, True)
                        if value_340:
                            value_341 = "Твърде голямо: очаква се "
                            value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                            value_343 = local_t2p_l22_ac72df1520_6
                            value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_343, "origin", True)
                            local_t2p_l49_dfa465f779_344 = value_344
                            value_346 = local_t2p_l49_dfa465f779_344
                            value_347 = value_346.tag
                            value_348 = value_347 == 0
                            value_349 = value_348
                            if not value_348:
                                value_350 = local_t2p_l49_dfa465f779_344
                                value_351 = value_350.tag
                                value_352 = value_351 == 1
                                value_349 = value_352
                            if value_349:
                                value_354 = "стойност"
                                value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
                                value_353 = value_355
                            else:
                                value_356 = local_t2p_l49_dfa465f779_344
                                value_353 = value_356
                            value_357 = value_353
                            value_358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_357, True)
                            value_359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_342, value_358, True)
                            value_360 = " да съдържа "
                            value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                            value_362 = local_t2p_l46_1d7e83e9bb_311
                            value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362, True)
                            value_364 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_363, True)
                            value_365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_361, value_364, True)
                            value_366 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_359, value_365, True)
                            value_367 = ""
                            value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                            value_369 = local_t2p_l22_ac72df1520_6
                            value_370 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_369, "maximum", True)
                            local_t2p_l50_a93244f920_370 = value_370
                            value_372 = local_t2p_l50_a93244f920_370
                            value_373 = "toString"
                            value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                            value_375 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_372, value_374, True)
                            local_t2p_l51_495981ac44_375 = value_375
                            value_377 = local_t2p_l50_a93244f920_370
                            value_378 = local_t2p_l51_495981ac44_375
                            value_379 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_377, value_378, True)
                            local_t2p_l52_4223434bf1_379 = value_379
                            value_381 = local_t2p_l52_4223434bf1_379
                            value_382 = local_t2p_l50_a93244f920_370
                            value_383 = local_t2p_l51_495981ac44_375
                            value_384 = _Vector([], 0)
                            local_t2p_l53_5fc9cb59f5_384 = _Cell(value_384)
                            value_386 = local_t2p_l53_5fc9cb59f5_384
                            value_387 = value_386
                            value_388 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_381, value_382, value_383, value_387, True)
                            value_389 = value_388
                            value_390 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_389, True)
                            value_391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_368, value_390, True)
                            value_392 = " "
                            value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                            value_394 = local_t2p_l47_e24738c294_313
                            value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394, True)
                            value_396 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_395, "unit", True)
                            local_t2p_l54_0591951947_396 = value_396
                            value_398 = local_t2p_l54_0591951947_396
                            value_399 = value_398.tag
                            value_400 = value_399 == 0
                            value_401 = value_400
                            if not value_400:
                                value_402 = local_t2p_l54_0591951947_396
                                value_403 = value_402.tag
                                value_404 = value_403 == 1
                                value_401 = value_404
                            if value_401:
                                value_406 = "елемента"
                                value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                                value_405 = value_407
                            else:
                                value_408 = local_t2p_l54_0591951947_396
                                value_405 = value_408
                            value_409 = value_405
                            value_410 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_409, True)
                            value_411 = ""
                            value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                            value_413 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_410, value_412, True)
                            value_414 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_393, value_413, True)
                            value_415 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_391, value_414, True)
                            value_416 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_366, value_415, True)
                            raise _Return(value_416)
                        else:
                            pass
                        value_417 = "Твърде голямо: очаква се "
                        value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                        value_419 = local_t2p_l22_ac72df1520_6
                        value_420 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_419, "origin", True)
                        local_t2p_l55_88de113ff7_420 = value_420
                        value_422 = local_t2p_l55_88de113ff7_420
                        value_423 = value_422.tag
                        value_424 = value_423 == 0
                        value_425 = value_424
                        if not value_424:
                            value_426 = local_t2p_l55_88de113ff7_420
                            value_427 = value_426.tag
                            value_428 = value_427 == 1
                            value_425 = value_428
                        if value_425:
                            value_430 = "стойност"
                            value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                            value_429 = value_431
                        else:
                            value_432 = local_t2p_l55_88de113ff7_420
                            value_429 = value_432
                        value_433 = value_429
                        value_434 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_433, True)
                        value_435 = " да бъде "
                        value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_435,))
                        value_437 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_434, value_436, True)
                        value_438 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_418, value_437, True)
                        value_439 = local_t2p_l46_1d7e83e9bb_311
                        value_440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_439, True)
                        value_441 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_440, True)
                        value_442 = ""
                        value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_442,))
                        value_444 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_441, value_443, True)
                        value_445 = local_t2p_l22_ac72df1520_6
                        value_446 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_445, "maximum", True)
                        local_t2p_l56_3eec12e389_446 = value_446
                        value_448 = local_t2p_l56_3eec12e389_446
                        value_449 = "toString"
                        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                        value_451 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_448, value_450, True)
                        local_t2p_l57_b6d032597d_451 = value_451
                        value_453 = local_t2p_l56_3eec12e389_446
                        value_454 = local_t2p_l57_b6d032597d_451
                        value_455 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_453, value_454, True)
                        local_t2p_l58_6c79e4146d_455 = value_455
                        value_457 = local_t2p_l58_6c79e4146d_455
                        value_458 = local_t2p_l56_3eec12e389_446
                        value_459 = local_t2p_l57_b6d032597d_451
                        value_460 = _Vector([], 0)
                        local_t2p_l59_1390630493_460 = _Cell(value_460)
                        value_462 = local_t2p_l59_1390630493_460
                        value_463 = value_462
                        value_464 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_457, value_458, value_459, value_463, True)
                        value_465 = value_464
                        value_466 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_465, True)
                        value_467 = ""
                        value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_467,))
                        value_469 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_466, value_468, True)
                        value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_444, value_469, True)
                        value_471 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_438, value_470, True)
                        raise _Return(value_471)
                    value_310()
                else:
                    pass
                value_472 = local_t2p_l24_80c640f929_10
                value_473 = value_472 <= 3
                if value_473:
                    def value_474():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_475 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "adj", False, True)
                        local_t2p_l60_9f8a8b22eb_475 = value_475
                        value_477 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sizing", False, True)
                        local_t2p_l61_2f58a2b6a6_477 = value_477
                        value_479 = local_t2p_l60_9f8a8b22eb_475
                        value_480 = local_t2p_l22_ac72df1520_6
                        value_481 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_480, "inclusive", True)
                        value_482 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_481, True)
                        if value_482:
                            value_484 = ">="
                            value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
                            value_483 = value_485
                        else:
                            value_486 = ">"
                            value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_486,))
                            value_483 = value_487
                        value_488 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_479, value_483, True)
                        value_489 = local_t2p_l61_2f58a2b6a6_477
                        value_490 = local_t2p_l16_0ee134e0ea_0
                        value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490, True)
                        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_493 = local_t2p_l22_ac72df1520_6
                        value_494 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_493, "origin", True)
                        value_495 = _Cell(value_494)
                        value_496 = _Vector([value_495], 1)
                        local_t2p_l62_b3013a9588_496 = _Cell(value_496)
                        value_498 = local_t2p_l62_b3013a9588_496
                        value_499 = value_498
                        value_500 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_491, value_492, value_499, "getSizing", True, True)
                        value_501 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_489, value_500, True)
                        value_502 = local_t2p_l61_2f58a2b6a6_477
                        value_503 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_502, True)
                        value_504 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_503, True)
                        if value_504:
                            value_505 = "Твърде малко: очаква се "
                            value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_505,))
                            value_507 = local_t2p_l22_ac72df1520_6
                            value_508 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_507, "origin", True)
                            value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_508, True)
                            value_510 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_506, value_509, True)
                            value_511 = " да съдържа "
                            value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_511,))
                            value_513 = local_t2p_l60_9f8a8b22eb_475
                            value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513, True)
                            value_515 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_514, True)
                            value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_512, value_515, True)
                            value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_510, value_516, True)
                            value_518 = ""
                            value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_518,))
                            value_520 = local_t2p_l22_ac72df1520_6
                            value_521 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_520, "minimum", True)
                            local_t2p_l63_db453540ac_521 = value_521
                            value_523 = local_t2p_l63_db453540ac_521
                            value_524 = "toString"
                            value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_524,))
                            value_526 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_523, value_525, True)
                            local_t2p_l64_adcd6ff785_526 = value_526
                            value_528 = local_t2p_l63_db453540ac_521
                            value_529 = local_t2p_l64_adcd6ff785_526
                            value_530 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_528, value_529, True)
                            local_t2p_l65_f9c133897b_530 = value_530
                            value_532 = local_t2p_l65_f9c133897b_530
                            value_533 = local_t2p_l63_db453540ac_521
                            value_534 = local_t2p_l64_adcd6ff785_526
                            value_535 = _Vector([], 0)
                            local_t2p_l66_5e235f308e_535 = _Cell(value_535)
                            value_537 = local_t2p_l66_5e235f308e_535
                            value_538 = value_537
                            value_539 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_532, value_533, value_534, value_538, True)
                            value_540 = value_539
                            value_541 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_540, True)
                            value_542 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_519, value_541, True)
                            value_543 = " "
                            value_544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_543,))
                            value_545 = local_t2p_l61_2f58a2b6a6_477
                            value_546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_545, True)
                            value_547 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_546, "unit", True)
                            value_548 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_547, True)
                            value_549 = ""
                            value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_549,))
                            value_551 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_548, value_550, True)
                            value_552 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_544, value_551, True)
                            value_553 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_542, value_552, True)
                            value_554 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_517, value_553, True)
                            raise _Return(value_554)
                        else:
                            pass
                        value_555 = "Твърде малко: очаква се "
                        value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_555,))
                        value_557 = local_t2p_l22_ac72df1520_6
                        value_558 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_557, "origin", True)
                        value_559 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_558, True)
                        value_560 = " да бъде "
                        value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_560,))
                        value_562 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_559, value_561, True)
                        value_563 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_556, value_562, True)
                        value_564 = local_t2p_l60_9f8a8b22eb_475
                        value_565 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_564, True)
                        value_566 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_565, True)
                        value_567 = ""
                        value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_567,))
                        value_569 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_566, value_568, True)
                        value_570 = local_t2p_l22_ac72df1520_6
                        value_571 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_570, "minimum", True)
                        local_t2p_l67_c324e1f797_571 = value_571
                        value_573 = local_t2p_l67_c324e1f797_571
                        value_574 = "toString"
                        value_575 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_574,))
                        value_576 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_573, value_575, True)
                        local_t2p_l68_7c1e8a52bd_576 = value_576
                        value_578 = local_t2p_l67_c324e1f797_571
                        value_579 = local_t2p_l68_7c1e8a52bd_576
                        value_580 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_578, value_579, True)
                        local_t2p_l69_b7c6e616fa_580 = value_580
                        value_582 = local_t2p_l69_b7c6e616fa_580
                        value_583 = local_t2p_l67_c324e1f797_571
                        value_584 = local_t2p_l68_7c1e8a52bd_576
                        value_585 = _Vector([], 0)
                        local_t2p_l70_df915044d4_585 = _Cell(value_585)
                        value_587 = local_t2p_l70_df915044d4_585
                        value_588 = value_587
                        value_589 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_582, value_583, value_584, value_588, True)
                        value_590 = value_589
                        value_591 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_590, True)
                        value_592 = ""
                        value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_592,))
                        value_594 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_591, value_593, True)
                        value_595 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_569, value_594, True)
                        value_596 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_563, value_595, True)
                        raise _Return(value_596)
                    value_474()
                else:
                    pass
                value_597 = local_t2p_l24_80c640f929_10
                value_598 = value_597 <= 4
                if value_598:
                    def value_599():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_600 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_issue", False, True)
                        local_t2p_l71_410ee583b3_600 = value_600
                        value_602 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "invalid_adj", True, True)
                        local_t2p_l72_8a8b358134_602 = value_602
                        value_604 = local_t2p_l71_410ee583b3_600
                        value_605 = local_t2p_l22_ac72df1520_6
                        value_606 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_604, value_605, True)
                        value_607 = local_t2p_l71_410ee583b3_600
                        value_608 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_607, True)
                        value_609 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_608, "format", True)
                        value_610 = "starts_with"
                        value_611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_610,))
                        value_612 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_609, value_611, True)
                        value_613 = value_612
                        value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_613,))
                        value_615 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_614, True)
                        if value_615:
                            value_616 = "Невалиден низ: трябва да започва с \""
                            value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_616,))
                            value_618 = local_t2p_l71_410ee583b3_600
                            value_619 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_618, True)
                            value_620 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_619, "prefix", True)
                            value_621 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_620, True)
                            value_622 = "\""
                            value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_622,))
                            value_624 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_621, value_623, True)
                            value_625 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_617, value_624, True)
                            raise _Return(value_625)
                        else:
                            pass
                        value_626 = local_t2p_l71_410ee583b3_600
                        value_627 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_626, True)
                        value_628 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_627, "format", True)
                        value_629 = "ends_with"
                        value_630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_629,))
                        value_631 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_628, value_630, True)
                        value_632 = value_631
                        value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_632,))
                        value_634 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_633, True)
                        if value_634:
                            value_635 = "Невалиден низ: трябва да завършва с \""
                            value_636 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_635,))
                            value_637 = local_t2p_l71_410ee583b3_600
                            value_638 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_637, True)
                            value_639 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_638, "suffix", True)
                            value_640 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_639, True)
                            value_641 = "\""
                            value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_641,))
                            value_643 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_640, value_642, True)
                            value_644 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_636, value_643, True)
                            raise _Return(value_644)
                        else:
                            pass
                        value_645 = local_t2p_l71_410ee583b3_600
                        value_646 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_645, True)
                        value_647 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_646, "format", True)
                        value_648 = "includes"
                        value_649 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_648,))
                        value_650 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_647, value_649, True)
                        value_651 = value_650
                        value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_651,))
                        value_653 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_652, True)
                        if value_653:
                            value_654 = "Невалиден низ: трябва да включва \""
                            value_655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_654,))
                            value_656 = local_t2p_l71_410ee583b3_600
                            value_657 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_656, True)
                            value_658 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_657, "includes", True)
                            value_659 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_658, True)
                            value_660 = "\""
                            value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_660,))
                            value_662 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_659, value_661, True)
                            value_663 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_655, value_662, True)
                            raise _Return(value_663)
                        else:
                            pass
                        value_664 = local_t2p_l71_410ee583b3_600
                        value_665 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_664, True)
                        value_666 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_665, "format", True)
                        value_667 = "regex"
                        value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_667,))
                        value_669 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_666, value_668, True)
                        value_670 = value_669
                        value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_670,))
                        value_672 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_671, True)
                        if value_672:
                            value_673 = "Невалиден низ: трябва да съвпада с "
                            value_674 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_673,))
                            value_675 = local_t2p_l71_410ee583b3_600
                            value_676 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_675, True)
                            value_677 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_676, "pattern", True)
                            value_678 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_677, True)
                            value_679 = ""
                            value_680 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_679,))
                            value_681 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_678, value_680, True)
                            value_682 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_674, value_681, True)
                            raise _Return(value_682)
                        else:
                            pass
                        value_683 = local_t2p_l72_8a8b358134_602
                        value_684 = "Невалиден"
                        value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_684,))
                        value_686 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_683, value_685, True)
                        value_687 = local_t2p_l71_410ee583b3_600
                        value_688 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_687, True)
                        value_689 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_688, "format", True)
                        value_690 = "emoji"
                        value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_690,))
                        value_692 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_689, value_691, True)
                        value_693 = value_692
                        value_694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_693,))
                        value_695 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_694, True)
                        if value_695:
                            value_696 = "Невалидно"
                            value_697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_696,))
                            local_t2p_l73_0c46b7f83c_697 = value_697
                            value_699 = local_t2p_l72_8a8b358134_602
                            value_700 = local_t2p_l73_0c46b7f83c_697
                            value_701 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_699, value_700, True)
                            value_702 = local_t2p_l73_0c46b7f83c_697
                            value_703 = value_702
                            value_704 = value_703
                        else:
                            pass
                        value_705 = local_t2p_l71_410ee583b3_600
                        value_706 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_705, True)
                        value_707 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_706, "format", True)
                        value_708 = "datetime"
                        value_709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_708,))
                        value_710 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_707, value_709, True)
                        value_711 = value_710
                        value_712 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_711,))
                        value_713 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_712, True)
                        if value_713:
                            value_714 = "Невалидно"
                            value_715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_714,))
                            local_t2p_l74_dfd2936577_715 = value_715
                            value_717 = local_t2p_l72_8a8b358134_602
                            value_718 = local_t2p_l74_dfd2936577_715
                            value_719 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_717, value_718, True)
                            value_720 = local_t2p_l74_dfd2936577_715
                            value_721 = value_720
                            value_722 = value_721
                        else:
                            pass
                        value_723 = local_t2p_l71_410ee583b3_600
                        value_724 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_723, True)
                        value_725 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_724, "format", True)
                        value_726 = "date"
                        value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_726,))
                        value_728 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_725, value_727, True)
                        value_729 = value_728
                        value_730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_729,))
                        value_731 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_730, True)
                        if value_731:
                            value_732 = "Невалидна"
                            value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_732,))
                            local_t2p_l75_8904cfc5f1_733 = value_733
                            value_735 = local_t2p_l72_8a8b358134_602
                            value_736 = local_t2p_l75_8904cfc5f1_733
                            value_737 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_735, value_736, True)
                            value_738 = local_t2p_l75_8904cfc5f1_733
                            value_739 = value_738
                            value_740 = value_739
                        else:
                            pass
                        value_741 = local_t2p_l71_410ee583b3_600
                        value_742 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_741, True)
                        value_743 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_742, "format", True)
                        value_744 = "time"
                        value_745 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_744,))
                        value_746 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_743, value_745, True)
                        value_747 = value_746
                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_747,))
                        value_749 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_748, True)
                        if value_749:
                            value_750 = "Невалидно"
                            value_751 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_750,))
                            local_t2p_l76_7abea40ec6_751 = value_751
                            value_753 = local_t2p_l72_8a8b358134_602
                            value_754 = local_t2p_l76_7abea40ec6_751
                            value_755 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_753, value_754, True)
                            value_756 = local_t2p_l76_7abea40ec6_751
                            value_757 = value_756
                            value_758 = value_757
                        else:
                            pass
                        value_759 = local_t2p_l71_410ee583b3_600
                        value_760 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_759, True)
                        value_761 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_760, "format", True)
                        value_762 = "duration"
                        value_763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_762,))
                        value_764 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_761, value_763, True)
                        value_765 = value_764
                        value_766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_765,))
                        value_767 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_766, True)
                        if value_767:
                            value_768 = "Невалидна"
                            value_769 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_768,))
                            local_t2p_l77_93acd82ba8_769 = value_769
                            value_771 = local_t2p_l72_8a8b358134_602
                            value_772 = local_t2p_l77_93acd82ba8_769
                            value_773 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_771, value_772, True)
                            value_774 = local_t2p_l77_93acd82ba8_769
                            value_775 = value_774
                            value_776 = value_775
                        else:
                            pass
                        value_777 = ""
                        value_778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_777,))
                        value_779 = local_t2p_l72_8a8b358134_602
                        value_780 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_779, True)
                        value_781 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_780, True)
                        value_782 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_778, value_781, True)
                        value_783 = " "
                        value_784 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_783,))
                        value_785 = local_t2p_l17_abcbcd630c_1
                        value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785, True)
                        value_787 = local_t2p_l71_410ee583b3_600
                        value_788 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_787, True)
                        value_789 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_788, "format", True)
                        value_790 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_786, value_789, True)
                        local_t2p_l78_74f2c69a00_790 = value_790
                        value_792 = local_t2p_l78_74f2c69a00_790
                        value_793 = value_792.tag
                        value_794 = value_793 == 0
                        value_795 = value_794
                        if not value_794:
                            value_796 = local_t2p_l78_74f2c69a00_790
                            value_797 = value_796.tag
                            value_798 = value_797 == 1
                            value_795 = value_798
                        if value_795:
                            value_800 = local_t2p_l22_ac72df1520_6
                            value_801 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_800, "format", True)
                            value_799 = value_801
                        else:
                            value_802 = local_t2p_l78_74f2c69a00_790
                            value_799 = value_802
                        value_803 = value_799
                        value_804 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_803, True)
                        value_805 = ""
                        value_806 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_805,))
                        value_807 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_804, value_806, True)
                        value_808 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_784, value_807, True)
                        value_809 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_782, value_808, True)
                        raise _Return(value_809)
                    value_599()
                else:
                    pass
                value_810 = local_t2p_l24_80c640f929_10
                value_811 = value_810 <= 5
                if value_811:
                    def value_812():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_813 = "Невалидно число: трябва да бъде кратно на "
                        value_814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_813,))
                        value_815 = local_t2p_l22_ac72df1520_6
                        value_816 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_815, "divisor", True)
                        value_817 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_816, True)
                        value_818 = ""
                        value_819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_818,))
                        value_820 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_817, value_819, True)
                        value_821 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_814, value_820, True)
                        raise _Return(value_821)
                    value_812()
                else:
                    pass
                value_822 = local_t2p_l24_80c640f929_10
                value_823 = value_822 <= 6
                if value_823:
                    def value_824():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_825 = "Неразпознат"
                        value_826 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_825,))
                        value_827 = local_t2p_l22_ac72df1520_6
                        value_828 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_827, "keys", True)
                        value_829 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_828, "length", True)
                        value_830 = 1.0
                        value_831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_830,))
                        value_832 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_829, value_831, "Gt", True)
                        value_833 = value_832
                        value_834 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_833,))
                        value_835 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_834, True)
                        if value_835:
                            value_837 = "и"
                            value_838 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_837,))
                            value_836 = value_838
                        else:
                            value_839 = ""
                            value_840 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_839,))
                            value_836 = value_840
                        value_841 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_836, True)
                        value_842 = " ключ"
                        value_843 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_842,))
                        value_844 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_841, value_843, True)
                        value_845 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_826, value_844, True)
                        value_846 = local_t2p_l22_ac72df1520_6
                        value_847 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_846, "keys", True)
                        value_848 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_847, "length", True)
                        value_849 = 1.0
                        value_850 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_849,))
                        value_851 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_848, value_850, "Gt", True)
                        value_852 = value_851
                        value_853 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_852,))
                        value_854 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_853, True)
                        if value_854:
                            value_856 = "ове"
                            value_857 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_856,))
                            value_855 = value_857
                        else:
                            value_858 = ""
                            value_859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_858,))
                            value_855 = value_859
                        value_860 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_855, True)
                        value_861 = ": "
                        value_862 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_861,))
                        value_863 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_860, value_862, True)
                        value_864 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                        value_864 = value_864._value if not value_864._state else value_864.get()
                        value_865 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_864, True)
                        local_t2p_l79_e582939d8a_865 = value_865
                        value_867 = local_t2p_l79_e582939d8a_865
                        value_868 = "joinValues"
                        value_869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_868,))
                        value_870 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_867, value_869, True)
                        local_t2p_l80_57d75c6e32_870 = value_870
                        value_872 = local_t2p_l79_e582939d8a_865
                        value_873 = local_t2p_l80_57d75c6e32_870
                        value_874 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_872, value_873, True)
                        local_t2p_l81_ac80d6242e_874 = value_874
                        value_876 = local_t2p_l81_ac80d6242e_874
                        value_877 = local_t2p_l79_e582939d8a_865
                        value_878 = local_t2p_l80_57d75c6e32_870
                        value_879 = local_t2p_l22_ac72df1520_6
                        value_880 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_879, "keys", True)
                        value_881 = _Cell(value_880)
                        value_882 = ", "
                        value_883 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_882,))
                        value_884 = _Cell(value_883)
                        value_885 = _Vector([value_881, value_884], 2)
                        local_t2p_l82_620cd159b2_885 = _Cell(value_885)
                        value_887 = local_t2p_l82_620cd159b2_885
                        value_888 = value_887
                        value_889 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_876, value_877, value_878, value_888, True)
                        value_890 = value_889
                        value_891 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_890, True)
                        value_892 = ""
                        value_893 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_892,))
                        value_894 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_891, value_893, True)
                        value_895 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_863, value_894, True)
                        value_896 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_845, value_895, True)
                        raise _Return(value_896)
                    value_824()
                else:
                    pass
                value_897 = local_t2p_l24_80c640f929_10
                value_898 = value_897 <= 7
                if value_898:
                    def value_899():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_900 = "Невалиден ключ в "
                        value_901 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_900,))
                        value_902 = local_t2p_l22_ac72df1520_6
                        value_903 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_902, "origin", True)
                        value_904 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_903, True)
                        value_905 = ""
                        value_906 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_905,))
                        value_907 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_904, value_906, True)
                        value_908 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_901, value_907, True)
                        raise _Return(value_908)
                    value_899()
                else:
                    pass
                value_909 = local_t2p_l24_80c640f929_10
                value_910 = value_909 <= 8
                if value_910:
                    def value_911():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_912 = "Невалиден вход"
                        value_913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_912,))
                        raise _Return(value_913)
                    value_911()
                else:
                    pass
                value_914 = local_t2p_l24_80c640f929_10
                value_915 = value_914 <= 9
                if value_915:
                    def value_916():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_917 = "Невалидна стойност в "
                        value_918 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_917,))
                        value_919 = local_t2p_l22_ac72df1520_6
                        value_920 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_919, "origin", True)
                        value_921 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_920, True)
                        value_922 = ""
                        value_923 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_922,))
                        value_924 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_921, value_923, True)
                        value_925 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_918, value_924, True)
                        raise _Return(value_925)
                    value_916()
                else:
                    pass
                value_926 = local_t2p_l24_80c640f929_10
                value_927 = value_926 <= 10
                if value_927:
                    def value_928():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_929 = "Невалиден вход"
                        value_930 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_929,))
                        raise _Return(value_930)
                    value_928()
                else:
                    pass
            except _Thrown as value_13:
                if value_13.type_key == "_exception_07eca02d06b1fe":
                    local_t2p_l83_8862fa430a_930 = _Cell(value_13.value)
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
        value_932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_932)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, local_t2p_l88_53a4f681e3_4, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
        local_t2p_l86_e42fdd540d_2 = local_t2p_l86_e42fdd540d_2._value if not local_t2p_l86_e42fdd540d_2._state else local_t2p_l86_e42fdd540d_2.get()
        local_t2p_l87_b8501ed3b0_3 = local_t2p_l87_b8501ed3b0_3._value if not local_t2p_l87_b8501ed3b0_3._state else local_t2p_l87_b8501ed3b0_3.get()
        local_t2p_l88_53a4f681e3_4 = local_t2p_l88_53a4f681e3_4._value if not local_t2p_l88_53a4f681e3_4._state else local_t2p_l88_53a4f681e3_4.get()
        local_t2p_l90_7eadb0def4_6 = local_t2p_l90_7eadb0def4_6._value if not local_t2p_l90_7eadb0def4_6._state else local_t2p_l90_7eadb0def4_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1 = True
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
        value_19 = fn____npm_cache_packages_e149b34141797f1bdf_94fd5bee94(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd340b3ea7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd340b3ea7(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd340b3ea7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd340b3ea7, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd340b3ea7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd340b3ea7 = True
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
                return fn____npm_cache_packages_e149b34141797f1bdf_92634cc858(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_92634cc858, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_92634cc858), (state, capture0,))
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
        value_31 = "символа"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "unit", value_32, True)
        value_34 = local_t2p_l99_92f082e013_28
        value_35 = "да съдържа"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "verb", value_36, True)
        value_38 = local_t2p_l99_92f082e013_28
        value_39 = value_38
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "string", value_39, True)
        value_41 = local_t2p_l98_fb80d8a83a_25
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l100_b145b592de_42 = value_42
        value_44 = local_t2p_l100_b145b592de_42
        value_45 = "байта"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "unit", value_46, True)
        value_48 = local_t2p_l100_b145b592de_42
        value_49 = "да съдържа"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "verb", value_50, True)
        value_52 = local_t2p_l100_b145b592de_42
        value_53 = value_52
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "file", value_53, True)
        value_55 = local_t2p_l98_fb80d8a83a_25
        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l101_11840e347f_56 = value_56
        value_58 = local_t2p_l101_11840e347f_56
        value_59 = "елемента"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, "unit", value_60, True)
        value_62 = local_t2p_l101_11840e347f_56
        value_63 = "да съдържа"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_62, "verb", value_64, True)
        value_66 = local_t2p_l101_11840e347f_56
        value_67 = value_66
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_55, "array", value_67, True)
        value_69 = local_t2p_l98_fb80d8a83a_25
        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l102_cfdbf1cea5_70 = value_70
        value_72 = local_t2p_l102_cfdbf1cea5_70
        value_73 = "елемента"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "unit", value_74, True)
        value_76 = local_t2p_l102_cfdbf1cea5_70
        value_77 = "да съдържа"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "verb", value_78, True)
        value_80 = local_t2p_l102_cfdbf1cea5_70
        value_81 = value_80
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "set", value_81, True)
        value_83 = local_t2p_l98_fb80d8a83a_25
        value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l103_c6600a5705_84 = value_84
        value_86 = local_t2p_l103_c6600a5705_84
        value_87 = "елемента"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "unit", value_88, True)
        value_90 = local_t2p_l103_c6600a5705_84
        value_91 = "да съдържа"
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_90, "verb", value_92, True)
        value_94 = local_t2p_l103_c6600a5705_84
        value_95 = value_94
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_83, "map", value_95, True)
        value_97 = local_t2p_l98_fb80d8a83a_25
        value_98 = value_97
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_98, True)
        value_100 = local_t2p_l96_15cb31a92e_11
        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l104_7e36effbcb_101 = value_101
        value_103 = local_t2p_l104_7e36effbcb_101
        value_104 = "вход"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_103, "regex", value_105, True)
        value_107 = local_t2p_l104_7e36effbcb_101
        value_108 = "имейл адрес"
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
        value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_107, "email", value_109, True)
        value_111 = local_t2p_l104_7e36effbcb_101
        value_112 = "URL"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_111, "url", value_113, True)
        value_115 = local_t2p_l104_7e36effbcb_101
        value_116 = "емоджи"
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
        value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_115, "emoji", value_117, True)
        value_119 = local_t2p_l104_7e36effbcb_101
        value_120 = "UUID"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_119, "uuid", value_121, True)
        value_123 = local_t2p_l104_7e36effbcb_101
        value_124 = "UUIDv4"
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_123, "uuidv4", value_125, True)
        value_127 = local_t2p_l104_7e36effbcb_101
        value_128 = "UUIDv6"
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_127, "uuidv6", value_129, True)
        value_131 = local_t2p_l104_7e36effbcb_101
        value_132 = "nanoid"
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "nanoid", value_133, True)
        value_135 = local_t2p_l104_7e36effbcb_101
        value_136 = "GUID"
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_135, "guid", value_137, True)
        value_139 = local_t2p_l104_7e36effbcb_101
        value_140 = "cuid"
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
        value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_139, "cuid", value_141, True)
        value_143 = local_t2p_l104_7e36effbcb_101
        value_144 = "cuid2"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, "cuid2", value_145, True)
        value_147 = local_t2p_l104_7e36effbcb_101
        value_148 = "ULID"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_147, "ulid", value_149, True)
        value_151 = local_t2p_l104_7e36effbcb_101
        value_152 = "XID"
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
        value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "xid", value_153, True)
        value_155 = local_t2p_l104_7e36effbcb_101
        value_156 = "KSUID"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "ksuid", value_157, True)
        value_159 = local_t2p_l104_7e36effbcb_101
        value_160 = "ISO време"
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
        value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "datetime", value_161, True)
        value_163 = local_t2p_l104_7e36effbcb_101
        value_164 = "ISO дата"
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
        value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_163, "date", value_165, True)
        value_167 = local_t2p_l104_7e36effbcb_101
        value_168 = "ISO време"
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
        value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_167, "time", value_169, True)
        value_171 = local_t2p_l104_7e36effbcb_101
        value_172 = "ISO продължителност"
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
        value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_171, "duration", value_173, True)
        value_175 = local_t2p_l104_7e36effbcb_101
        value_176 = "IPv4 адрес"
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
        value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_175, "ipv4", value_177, True)
        value_179 = local_t2p_l104_7e36effbcb_101
        value_180 = "IPv6 адрес"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "ipv6", value_181, True)
        value_183 = local_t2p_l104_7e36effbcb_101
        value_184 = "MAC адрес"
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
        value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_183, "mac", value_185, True)
        value_187 = local_t2p_l104_7e36effbcb_101
        value_188 = "IPv4 диапазон"
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
        value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_187, "cidrv4", value_189, True)
        value_191 = local_t2p_l104_7e36effbcb_101
        value_192 = "IPv6 диапазон"
        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
        value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_191, "cidrv6", value_193, True)
        value_195 = local_t2p_l104_7e36effbcb_101
        value_196 = "base64-кодиран низ"
        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
        value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_195, "base64", value_197, True)
        value_199 = local_t2p_l104_7e36effbcb_101
        value_200 = "base64url-кодиран низ"
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
        value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_199, "base64url", value_201, True)
        value_203 = local_t2p_l104_7e36effbcb_101
        value_204 = "JSON низ"
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
        value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_203, "json_string", value_205, True)
        value_207 = local_t2p_l104_7e36effbcb_101
        value_208 = "E.164 номер"
        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
        value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_207, "e164", value_209, True)
        value_211 = local_t2p_l104_7e36effbcb_101
        value_212 = "номер на кредитна карта"
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
        value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_211, "credit_card", value_213, True)
        value_215 = local_t2p_l104_7e36effbcb_101
        value_216 = "код на валута"
        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
        value_218 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_215, "currency_code", value_217, True)
        value_219 = local_t2p_l104_7e36effbcb_101
        value_220 = "IBAN"
        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
        value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_219, "iban", value_221, True)
        value_223 = local_t2p_l104_7e36effbcb_101
        value_224 = "JWT"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_223, "jwt", value_225, True)
        value_227 = local_t2p_l104_7e36effbcb_101
        value_228 = "вход"
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_227, "template_literal", value_229, True)
        value_231 = local_t2p_l104_7e36effbcb_101
        value_232 = value_231
        value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_232, True)
        value_234 = local_t2p_l97_710aa6b62f_13
        value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l105_94afa48e74_235 = value_235
        value_237 = local_t2p_l105_94afa48e74_235
        value_238 = "NaN"
        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
        value_240 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_237, "nan", value_239, True)
        value_241 = local_t2p_l105_94afa48e74_235
        value_242 = "число"
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
        value_244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_241, "number", value_243, True)
        value_245 = local_t2p_l105_94afa48e74_235
        value_246 = "масив"
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
        value_248 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_245, "array", value_247, True)
        value_249 = local_t2p_l105_94afa48e74_235
        value_250 = value_249
        value_251 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_234, value_250, True)
        value_252 = local_t2p_l94_457d2acd90_4
        value_253 = _Cell(value_252)
        value_254 = local_t2p_l96_15cb31a92e_11
        value_255 = _Cell(value_254)
        value_256 = local_t2p_l97_710aa6b62f_13
        value_257 = _Cell(value_256)
        def value_258(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_259 = capture0._value if not capture0._state else capture0.get()
                value_260 = _Cell(value_259)
                value_261 = capture1._value if not capture1._state else capture1.get()
                value_262 = _Cell(value_261)
                value_263 = capture2._value if not capture2._state else capture2.get()
                value_264 = _Cell(value_263)
                return value_258(value_260, value_262, value_264)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_eed2104db1), (state, capture0, capture1, capture2,))
        value_265 = value_258(value_253, value_255, value_257)
        value_266 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Невалиден вход: очакван instanceof ${issue.expected}, получен ${received}`;\n                }\n                return `Невалиден вход: очакван ${expected}, получен ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Невалиден вход: очакван ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Невалидна опция: очаквано едно от ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Твърде голямо: очаква се ${issue.origin ?? \"стойност\"} да съдържа ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"елемента\"}`;\n                return `Твърде голямо: очаква се ${issue.origin ?? \"стойност\"} да бъде ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Твърде малко: очаква се ${issue.origin} да съдържа ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Твърде малко: очаква се ${issue.origin} да бъде ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Невалиден низ: трябва да започва с \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Невалиден низ: трябва да завършва с \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Невалиден низ: трябва да включва \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Невалиден низ: трябва да съвпада с ${_issue.pattern}`;\n                let invalid_adj = \"Невалиден\";\n                if (_issue.format === \"emoji\")\n                    invalid_adj = \"Невалидно\";\n                if (_issue.format === \"datetime\")\n                    invalid_adj = \"Невалидно\";\n                if (_issue.format === \"date\")\n                    invalid_adj = \"Невалидна\";\n                if (_issue.format === \"time\")\n                    invalid_adj = \"Невалидно\";\n                if (_issue.format === \"duration\")\n                    invalid_adj = \"Невалидна\";\n                return `${invalid_adj} ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Невалидно число: трябва да бъде кратно на ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Неразпознат${issue.keys.length > 1 ? \"и\" : \"\"} ключ${issue.keys.length > 1 ? \"ове\" : \"\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Невалиден ключ в ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Невалиден вход\";\n            case \"invalid_element\":\n                return `Невалидна стойност в ${issue.origin}`;\n            default:\n                return `Невалиден вход`;\n        }\n    }", False, True, value_265, True)
        return value_266
        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_267
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_251c31c50f(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_251c31c50f"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
        local_t2p_l107_4e12ac27c8_1 = local_t2p_l107_4e12ac27c8_1._value if not local_t2p_l107_4e12ac27c8_1._state else local_t2p_l107_4e12ac27c8_1.get()
        local_t2p_l109_9cb708f1bd_3 = local_t2p_l109_9cb708f1bd_3._value if not local_t2p_l109_9cb708f1bd_3._state else local_t2p_l109_9cb708f1bd_3.get()
    try:
        value_5 = local_t2p_l109_9cb708f1bd_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l106_ce297db04e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l107_4e12ac27c8_1
        value_10 = _Cell(value_9)
        value_11 = fn____npm_cache_packages_e149b34141797f1bdf_bd340b3ea7(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5ca84e58d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5ca84e58d6(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5ca84e58d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ca84e58d6, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ca84e58d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ca84e58d6 = True
    try:
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l114_c1b047f1d0_5 = value_5
        value_7 = local_t2p_l114_c1b047f1d0_5
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_7abee8c748
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "error", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _Vector([], 0)
        local_t2p_l115_7d3eede67d_11 = _Cell(value_11)
        value_13 = local_t2p_l115_7d3eede67d_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_14, "error", True, True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "localeError", value_15, True)
        value_17 = local_t2p_l114_c1b047f1d0_5
        value_18 = value_17
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_560ebd1e47(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_560ebd1e47"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
        local_t2p_l118_0f6ac37989_2 = local_t2p_l118_0f6ac37989_2._value if not local_t2p_l118_0f6ac37989_2._state else local_t2p_l118_0f6ac37989_2.get()
        local_t2p_l119_ee62bc8e3f_3 = local_t2p_l119_ee62bc8e3f_3._value if not local_t2p_l119_ee62bc8e3f_3._state else local_t2p_l119_ee62bc8e3f_3.get()
    try:
        value_5 = local_t2p_l119_ee62bc8e3f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l116_1b5eaeac14_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l117_eddef7ff3e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l118_0f6ac37989_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_5ca84e58d6(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_62e1ee8864(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_62e1ee8864"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_37bdc2ee56(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_37bdc2ee56"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d6354bece3
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2ce53cfb24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2ce53cfb24(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ce53cfb24"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ce53cfb24, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ce53cfb24:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ce53cfb24 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fa5730635e), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_4984d81164(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4984d81164, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4984d81164), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b9ba0972e5), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_e484b5b73e(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e484b5b73e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e484b5b73e), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_393fdedd2f = False
def fn____npm_cache_packages_e149b34141797f1bdf_393fdedd2f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_393fdedd2f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_393fdedd2f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_393fdedd2f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_393fdedd2f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a494e79feb = False
def fn____npm_cache_packages_e149b34141797f1bdf_a494e79feb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a494e79feb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a494e79feb, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a494e79feb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a494e79feb = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_560ebd1e47(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_560ebd1e47, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_560ebd1e47), (state, ))
        value_2 = value_1()
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "default", 0.0, "function () {\n    return {\n        localeError: error(),\n    };\n}", True, True, value_2, True)
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, "default", value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d24a71b75f = False
def fn____npm_cache_packages_e149b34141797f1bdf_d24a71b75f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d24a71b75f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d24a71b75f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d24a71b75f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d24a71b75f = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_5d8a21ebec(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d8a21ebec"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_2ce53cfb24(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
