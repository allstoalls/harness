# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_8dc9583f91(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f66695f6a73_s7432705f7377697463685f627265616b5f31373737"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_8dc9583f91._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_8dc9583f91(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_69433ebeb9
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_cfd52e7c72(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cfd52e7c72, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cfd52e7c72), (state, ))
        value_3 = value_2()
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 0.0, "() => {\n    const Sizable = {\n        string: { unit: \"merkkiä\", subject: \"merkkijonon\" },\n        file: { unit: \"tavua\", subject: \"tiedoston\" },\n        array: { unit: \"alkiota\", subject: \"listan\" },\n        set: { unit: \"alkiota\", subject: \"joukon\" },\n        map: { unit: \"alkiota\", subject: \"kuvauksen\" },\n        number: { unit: \"\", subject: \"luvun\" },\n        bigint: { unit: \"\", subject: \"suuren kokonaisluvun\" },\n        int: { unit: \"\", subject: \"kokonaisluvun\" },\n        date: { unit: \"\", subject: \"päivämäärän\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"säännöllinen lauseke\",\n        email: \"sähköpostiosoite\",\n        url: \"URL-osoite\",\n        emoji: \"emoji\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO-aikaleima\",\n        date: \"ISO-päivämäärä\",\n        time: \"ISO-aika\",\n        duration: \"ISO-kesto\",\n        ipv4: \"IPv4-osoite\",\n        ipv6: \"IPv6-osoite\",\n        mac: \"MAC-osoite\",\n        cidrv4: \"IPv4-alue\",\n        cidrv6: \"IPv6-alue\",\n        base64: \"base64-koodattu merkkijono\",\n        base64url: \"base64url-koodattu merkkijono\",\n        json_string: \"JSON-merkkijono\",\n        e164: \"E.164-luku\",\n        credit_card: \"luottokortin numero\",\n        currency_code: \"valuuttakoodi\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"templaattimerkkijono\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Virheellinen tyyppi: odotettiin instanceof ${issue.expected}, oli ${received}`;\n                }\n                return `Virheellinen tyyppi: odotettiin ${expected}, oli ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Virheellinen syöte: täytyy olla ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Virheellinen valinta: täytyy olla yksi seuraavista: ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Liian suuri: ${sizing.subject} täytyy olla ${adj}${issue.maximum.toString()} ${sizing.unit}`.trim();\n                }\n                return `Liian suuri: arvon täytyy olla ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Liian pieni: ${sizing.subject} täytyy olla ${adj}${issue.minimum.toString()} ${sizing.unit}`.trim();\n                }\n                return `Liian pieni: arvon täytyy olla ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Virheellinen syöte: täytyy alkaa \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Virheellinen syöte: täytyy loppua \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Virheellinen syöte: täytyy sisältää \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\") {\n                    return `Virheellinen syöte: täytyy vastata säännöllistä lauseketta ${_issue.pattern}`;\n                }\n                return `Virheellinen ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Virheellinen luku: täytyy olla luvun ${issue.divisor} monikerta`;\n            case \"unrecognized_keys\":\n                return `${issue.keys.length > 1 ? \"Tuntemattomat avaimet\" : \"Tuntematon avain\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return \"Virheellinen avain tietueessa\";\n            case \"invalid_union\":\n                return \"Virheellinen unioni\";\n            case \"invalid_element\":\n                return \"Virheellinen arvo joukossa\";\n            default:\n                return `Virheellinen syöte`;\n        }\n    };\n}", False, True, value_3, True)
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f3cefd46f = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f3cefd46f(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f3cefd46f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f3cefd46f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f3cefd46f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f3cefd46f = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_187e66044a(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_187e66044a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_187e66044a), (state, ))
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

def fn____npm_cache_packages_e149b34141797f1bdf_6fb3cffd25(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6fb3cffd25"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7613d7536e = False
def fn____npm_cache_packages_e149b34141797f1bdf_7613d7536e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7613d7536e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7613d7536e, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7613d7536e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7613d7536e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d04a2c28da = False
def fn____npm_cache_packages_e149b34141797f1bdf_d04a2c28da(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d04a2c28da"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l9_48b1474cb7_5 = local_t2p_l9_48b1474cb7_5._value if not local_t2p_l9_48b1474cb7_5._state else local_t2p_l9_48b1474cb7_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d04a2c28da, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d04a2c28da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d04a2c28da = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f = False
def fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
        local_t2p_l13_7c5e0b83ce_2 = local_t2p_l13_7c5e0b83ce_2._value if not local_t2p_l13_7c5e0b83ce_2._state else local_t2p_l13_7c5e0b83ce_2.get()
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
        local_t2p_l15_c11a0aeb31_4 = local_t2p_l15_c11a0aeb31_4._value if not local_t2p_l15_c11a0aeb31_4._state else local_t2p_l15_c11a0aeb31_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f = True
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
        value_17 = fn____npm_cache_packages_e149b34141797f1bdf_d04a2c28da(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7437c40098 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7437c40098(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7437c40098"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
        local_t2p_l22_ac72df1520_6 = local_t2p_l22_ac72df1520_6._value if not local_t2p_l22_ac72df1520_6._state else local_t2p_l22_ac72df1520_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7437c40098, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7437c40098:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7437c40098 = True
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
                            value_196 = "Virheellinen tyyppi: odotettiin instanceof "
                            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                            value_198 = local_t2p_l22_ac72df1520_6
                            value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_198, "expected", True)
                            value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_199, True)
                            value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_197, value_200, True)
                            value_202 = ", oli "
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
                        value_212 = "Virheellinen tyyppi: odotettiin "
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        value_214 = local_t2p_l25_e68f9c066f_100
                        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214, True)
                        value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_215, True)
                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_213, value_216, True)
                        value_218 = ", oli "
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
                            value_240 = "Virheellinen syöte: täytyy olla "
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
                        value_274 = "Virheellinen valinta: täytyy olla yksi seuraavista: "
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
                            value_341 = "Liian suuri: "
                            value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                            value_343 = local_t2p_l47_e24738c294_313
                            value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343, True)
                            value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_344, "subject", True)
                            value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_345, True)
                            value_347 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_342, value_346, True)
                            value_348 = " täytyy olla "
                            value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_348,))
                            value_350 = local_t2p_l46_1d7e83e9bb_311
                            value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350, True)
                            value_352 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_351, True)
                            value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_349, value_352, True)
                            value_354 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_347, value_353, True)
                            value_355 = ""
                            value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                            value_357 = local_t2p_l22_ac72df1520_6
                            value_358 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_357, "maximum", True)
                            local_t2p_l49_dfa465f779_358 = value_358
                            value_360 = local_t2p_l49_dfa465f779_358
                            value_361 = "toString"
                            value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                            value_363 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_360, value_362, True)
                            local_t2p_l50_a93244f920_363 = value_363
                            value_365 = local_t2p_l49_dfa465f779_358
                            value_366 = local_t2p_l50_a93244f920_363
                            value_367 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_365, value_366, True)
                            local_t2p_l51_495981ac44_367 = value_367
                            value_369 = local_t2p_l51_495981ac44_367
                            value_370 = local_t2p_l49_dfa465f779_358
                            value_371 = local_t2p_l50_a93244f920_363
                            value_372 = _Vector([], 0)
                            local_t2p_l52_4223434bf1_372 = _Cell(value_372)
                            value_374 = local_t2p_l52_4223434bf1_372
                            value_375 = value_374
                            value_376 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_369, value_370, value_371, value_375, True)
                            value_377 = value_376
                            value_378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_377, True)
                            value_379 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_356, value_378, True)
                            value_380 = " "
                            value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_380,))
                            value_382 = local_t2p_l47_e24738c294_313
                            value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382, True)
                            value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_383, "unit", True)
                            value_385 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_384, True)
                            value_386 = ""
                            value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
                            value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_385, value_387, True)
                            value_389 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_381, value_388, True)
                            value_390 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_379, value_389, True)
                            value_391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_354, value_390, True)
                            local_t2p_l53_5fc9cb59f5_391 = value_391
                            value_393 = local_t2p_l53_5fc9cb59f5_391
                            value_394 = "trim"
                            value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                            value_396 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_393, value_395, True)
                            local_t2p_l54_0591951947_396 = value_396
                            value_398 = local_t2p_l53_5fc9cb59f5_391
                            value_399 = local_t2p_l54_0591951947_396
                            value_400 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_398, value_399, True)
                            local_t2p_l55_88de113ff7_400 = value_400
                            value_402 = local_t2p_l55_88de113ff7_400
                            value_403 = local_t2p_l53_5fc9cb59f5_391
                            value_404 = local_t2p_l54_0591951947_396
                            value_405 = _Vector([], 0)
                            local_t2p_l56_3eec12e389_405 = _Cell(value_405)
                            value_407 = local_t2p_l56_3eec12e389_405
                            value_408 = value_407
                            value_409 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_402, value_403, value_404, value_408, True)
                            value_410 = value_409
                            raise _Return(value_410)
                        else:
                            pass
                        value_411 = "Liian suuri: arvon täytyy olla "
                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                        value_413 = local_t2p_l46_1d7e83e9bb_311
                        value_414 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_413, True)
                        value_415 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_414, True)
                        value_416 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_412, value_415, True)
                        value_417 = ""
                        value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                        value_419 = local_t2p_l22_ac72df1520_6
                        value_420 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_419, "maximum", True)
                        local_t2p_l57_b6d032597d_420 = value_420
                        value_422 = local_t2p_l57_b6d032597d_420
                        value_423 = "toString"
                        value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_423,))
                        value_425 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_422, value_424, True)
                        local_t2p_l58_6c79e4146d_425 = value_425
                        value_427 = local_t2p_l57_b6d032597d_420
                        value_428 = local_t2p_l58_6c79e4146d_425
                        value_429 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_427, value_428, True)
                        local_t2p_l59_1390630493_429 = value_429
                        value_431 = local_t2p_l59_1390630493_429
                        value_432 = local_t2p_l57_b6d032597d_420
                        value_433 = local_t2p_l58_6c79e4146d_425
                        value_434 = _Vector([], 0)
                        local_t2p_l60_9f8a8b22eb_434 = _Cell(value_434)
                        value_436 = local_t2p_l60_9f8a8b22eb_434
                        value_437 = value_436
                        value_438 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_431, value_432, value_433, value_437, True)
                        value_439 = value_438
                        value_440 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_439, True)
                        value_441 = ""
                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                        value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_440, value_442, True)
                        value_444 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_418, value_443, True)
                        value_445 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_416, value_444, True)
                        raise _Return(value_445)
                    value_310()
                else:
                    pass
                value_446 = local_t2p_l24_80c640f929_10
                value_447 = value_446 <= 3
                if value_447:
                    def value_448():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_449 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "adj", False, True)
                        local_t2p_l61_2f58a2b6a6_449 = value_449
                        value_451 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sizing", False, True)
                        local_t2p_l62_b3013a9588_451 = value_451
                        value_453 = local_t2p_l61_2f58a2b6a6_449
                        value_454 = local_t2p_l22_ac72df1520_6
                        value_455 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_454, "inclusive", True)
                        value_456 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_455, True)
                        if value_456:
                            value_458 = ">="
                            value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_458,))
                            value_457 = value_459
                        else:
                            value_460 = ">"
                            value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                            value_457 = value_461
                        value_462 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_453, value_457, True)
                        value_463 = local_t2p_l62_b3013a9588_451
                        value_464 = local_t2p_l16_0ee134e0ea_0
                        value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464, True)
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_467 = local_t2p_l22_ac72df1520_6
                        value_468 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_467, "origin", True)
                        value_469 = _Cell(value_468)
                        value_470 = _Vector([value_469], 1)
                        local_t2p_l63_db453540ac_470 = _Cell(value_470)
                        value_472 = local_t2p_l63_db453540ac_470
                        value_473 = value_472
                        value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_465, value_466, value_473, "getSizing", True, True)
                        value_475 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_463, value_474, True)
                        value_476 = local_t2p_l62_b3013a9588_451
                        value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476, True)
                        value_478 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_477, True)
                        if value_478:
                            value_479 = "Liian pieni: "
                            value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_479,))
                            value_481 = local_t2p_l62_b3013a9588_451
                            value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_481, True)
                            value_483 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_482, "subject", True)
                            value_484 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_483, True)
                            value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_480, value_484, True)
                            value_486 = " täytyy olla "
                            value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_486,))
                            value_488 = local_t2p_l61_2f58a2b6a6_449
                            value_489 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_488, True)
                            value_490 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_489, True)
                            value_491 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_487, value_490, True)
                            value_492 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_485, value_491, True)
                            value_493 = ""
                            value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                            value_495 = local_t2p_l22_ac72df1520_6
                            value_496 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_495, "minimum", True)
                            local_t2p_l64_adcd6ff785_496 = value_496
                            value_498 = local_t2p_l64_adcd6ff785_496
                            value_499 = "toString"
                            value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_499,))
                            value_501 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_498, value_500, True)
                            local_t2p_l65_f9c133897b_501 = value_501
                            value_503 = local_t2p_l64_adcd6ff785_496
                            value_504 = local_t2p_l65_f9c133897b_501
                            value_505 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_503, value_504, True)
                            local_t2p_l66_5e235f308e_505 = value_505
                            value_507 = local_t2p_l66_5e235f308e_505
                            value_508 = local_t2p_l64_adcd6ff785_496
                            value_509 = local_t2p_l65_f9c133897b_501
                            value_510 = _Vector([], 0)
                            local_t2p_l67_c324e1f797_510 = _Cell(value_510)
                            value_512 = local_t2p_l67_c324e1f797_510
                            value_513 = value_512
                            value_514 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_507, value_508, value_509, value_513, True)
                            value_515 = value_514
                            value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_515, True)
                            value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_494, value_516, True)
                            value_518 = " "
                            value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_518,))
                            value_520 = local_t2p_l62_b3013a9588_451
                            value_521 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_520, True)
                            value_522 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_521, "unit", True)
                            value_523 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_522, True)
                            value_524 = ""
                            value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_524,))
                            value_526 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_523, value_525, True)
                            value_527 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_519, value_526, True)
                            value_528 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_517, value_527, True)
                            value_529 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_492, value_528, True)
                            local_t2p_l68_7c1e8a52bd_529 = value_529
                            value_531 = local_t2p_l68_7c1e8a52bd_529
                            value_532 = "trim"
                            value_533 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_532,))
                            value_534 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_531, value_533, True)
                            local_t2p_l69_b7c6e616fa_534 = value_534
                            value_536 = local_t2p_l68_7c1e8a52bd_529
                            value_537 = local_t2p_l69_b7c6e616fa_534
                            value_538 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_536, value_537, True)
                            local_t2p_l70_df915044d4_538 = value_538
                            value_540 = local_t2p_l70_df915044d4_538
                            value_541 = local_t2p_l68_7c1e8a52bd_529
                            value_542 = local_t2p_l69_b7c6e616fa_534
                            value_543 = _Vector([], 0)
                            local_t2p_l71_410ee583b3_543 = _Cell(value_543)
                            value_545 = local_t2p_l71_410ee583b3_543
                            value_546 = value_545
                            value_547 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_540, value_541, value_542, value_546, True)
                            value_548 = value_547
                            raise _Return(value_548)
                        else:
                            pass
                        value_549 = "Liian pieni: arvon täytyy olla "
                        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_549,))
                        value_551 = local_t2p_l61_2f58a2b6a6_449
                        value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551, True)
                        value_553 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_552, True)
                        value_554 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_550, value_553, True)
                        value_555 = ""
                        value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_555,))
                        value_557 = local_t2p_l22_ac72df1520_6
                        value_558 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_557, "minimum", True)
                        local_t2p_l72_8a8b358134_558 = value_558
                        value_560 = local_t2p_l72_8a8b358134_558
                        value_561 = "toString"
                        value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_561,))
                        value_563 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_560, value_562, True)
                        local_t2p_l73_0c46b7f83c_563 = value_563
                        value_565 = local_t2p_l72_8a8b358134_558
                        value_566 = local_t2p_l73_0c46b7f83c_563
                        value_567 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_565, value_566, True)
                        local_t2p_l74_dfd2936577_567 = value_567
                        value_569 = local_t2p_l74_dfd2936577_567
                        value_570 = local_t2p_l72_8a8b358134_558
                        value_571 = local_t2p_l73_0c46b7f83c_563
                        value_572 = _Vector([], 0)
                        local_t2p_l75_8904cfc5f1_572 = _Cell(value_572)
                        value_574 = local_t2p_l75_8904cfc5f1_572
                        value_575 = value_574
                        value_576 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_569, value_570, value_571, value_575, True)
                        value_577 = value_576
                        value_578 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_577, True)
                        value_579 = ""
                        value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_579,))
                        value_581 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_578, value_580, True)
                        value_582 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_556, value_581, True)
                        value_583 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_554, value_582, True)
                        raise _Return(value_583)
                    value_448()
                else:
                    pass
                value_584 = local_t2p_l24_80c640f929_10
                value_585 = value_584 <= 4
                if value_585:
                    def value_586():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_587 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_issue", False, True)
                        local_t2p_l76_7abea40ec6_587 = value_587
                        value_589 = local_t2p_l76_7abea40ec6_587
                        value_590 = local_t2p_l22_ac72df1520_6
                        value_591 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_589, value_590, True)
                        value_592 = local_t2p_l76_7abea40ec6_587
                        value_593 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_592, True)
                        value_594 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_593, "format", True)
                        value_595 = "starts_with"
                        value_596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_595,))
                        value_597 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_594, value_596, True)
                        value_598 = value_597
                        value_599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_598,))
                        value_600 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_599, True)
                        if value_600:
                            value_601 = "Virheellinen syöte: täytyy alkaa \""
                            value_602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_601,))
                            value_603 = local_t2p_l76_7abea40ec6_587
                            value_604 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_603, True)
                            value_605 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_604, "prefix", True)
                            value_606 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_605, True)
                            value_607 = "\""
                            value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_607,))
                            value_609 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_606, value_608, True)
                            value_610 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_602, value_609, True)
                            raise _Return(value_610)
                        else:
                            pass
                        value_611 = local_t2p_l76_7abea40ec6_587
                        value_612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_611, True)
                        value_613 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_612, "format", True)
                        value_614 = "ends_with"
                        value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_614,))
                        value_616 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_613, value_615, True)
                        value_617 = value_616
                        value_618 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_617,))
                        value_619 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_618, True)
                        if value_619:
                            value_620 = "Virheellinen syöte: täytyy loppua \""
                            value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_620,))
                            value_622 = local_t2p_l76_7abea40ec6_587
                            value_623 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_622, True)
                            value_624 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_623, "suffix", True)
                            value_625 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_624, True)
                            value_626 = "\""
                            value_627 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_626,))
                            value_628 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_625, value_627, True)
                            value_629 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_621, value_628, True)
                            raise _Return(value_629)
                        else:
                            pass
                        value_630 = local_t2p_l76_7abea40ec6_587
                        value_631 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_630, True)
                        value_632 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_631, "format", True)
                        value_633 = "includes"
                        value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_633,))
                        value_635 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_632, value_634, True)
                        value_636 = value_635
                        value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_636,))
                        value_638 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_637, True)
                        if value_638:
                            value_639 = "Virheellinen syöte: täytyy sisältää \""
                            value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_639,))
                            value_641 = local_t2p_l76_7abea40ec6_587
                            value_642 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_641, True)
                            value_643 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_642, "includes", True)
                            value_644 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_643, True)
                            value_645 = "\""
                            value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_645,))
                            value_647 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_644, value_646, True)
                            value_648 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_640, value_647, True)
                            raise _Return(value_648)
                        else:
                            pass
                        value_649 = local_t2p_l76_7abea40ec6_587
                        value_650 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_649, True)
                        value_651 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_650, "format", True)
                        value_652 = "regex"
                        value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
                        value_654 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_651, value_653, True)
                        value_655 = value_654
                        value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_655,))
                        value_657 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_656, True)
                        if value_657:
                            value_658 = "Virheellinen syöte: täytyy vastata säännöllistä lauseketta "
                            value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_658,))
                            value_660 = local_t2p_l76_7abea40ec6_587
                            value_661 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_660, True)
                            value_662 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_661, "pattern", True)
                            value_663 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_662, True)
                            value_664 = ""
                            value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_664,))
                            value_666 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_663, value_665, True)
                            value_667 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_659, value_666, True)
                            raise _Return(value_667)
                        else:
                            pass
                        value_668 = "Virheellinen "
                        value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_668,))
                        value_670 = local_t2p_l17_abcbcd630c_1
                        value_671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_670, True)
                        value_672 = local_t2p_l76_7abea40ec6_587
                        value_673 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_672, True)
                        value_674 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_673, "format", True)
                        value_675 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_671, value_674, True)
                        local_t2p_l77_93acd82ba8_675 = value_675
                        value_677 = local_t2p_l77_93acd82ba8_675
                        value_678 = value_677.tag
                        value_679 = value_678 == 0
                        value_680 = value_679
                        if not value_679:
                            value_681 = local_t2p_l77_93acd82ba8_675
                            value_682 = value_681.tag
                            value_683 = value_682 == 1
                            value_680 = value_683
                        if value_680:
                            value_685 = local_t2p_l22_ac72df1520_6
                            value_686 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_685, "format", True)
                            value_684 = value_686
                        else:
                            value_687 = local_t2p_l77_93acd82ba8_675
                            value_684 = value_687
                        value_688 = value_684
                        value_689 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_688, True)
                        value_690 = ""
                        value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_690,))
                        value_692 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_689, value_691, True)
                        value_693 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_669, value_692, True)
                        raise _Return(value_693)
                    value_586()
                else:
                    pass
                value_694 = local_t2p_l24_80c640f929_10
                value_695 = value_694 <= 5
                if value_695:
                    def value_696():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_697 = "Virheellinen luku: täytyy olla luvun "
                        value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_697,))
                        value_699 = local_t2p_l22_ac72df1520_6
                        value_700 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_699, "divisor", True)
                        value_701 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_700, True)
                        value_702 = " monikerta"
                        value_703 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_702,))
                        value_704 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_701, value_703, True)
                        value_705 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_698, value_704, True)
                        raise _Return(value_705)
                    value_696()
                else:
                    pass
                value_706 = local_t2p_l24_80c640f929_10
                value_707 = value_706 <= 6
                if value_707:
                    def value_708():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_709 = ""
                        value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_709,))
                        value_711 = local_t2p_l22_ac72df1520_6
                        value_712 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_711, "keys", True)
                        value_713 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_712, "length", True)
                        value_714 = 1.0
                        value_715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_714,))
                        value_716 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_713, value_715, "Gt", True)
                        value_717 = value_716
                        value_718 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_717,))
                        value_719 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_718, True)
                        if value_719:
                            value_721 = "Tuntemattomat avaimet"
                            value_722 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_721,))
                            value_720 = value_722
                        else:
                            value_723 = "Tuntematon avain"
                            value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_723,))
                            value_720 = value_724
                        value_725 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_720, True)
                        value_726 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_710, value_725, True)
                        value_727 = ": "
                        value_728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_727,))
                        value_729 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                        value_729 = value_729._value if not value_729._state else value_729.get()
                        value_730 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_729, True)
                        local_t2p_l78_74f2c69a00_730 = value_730
                        value_732 = local_t2p_l78_74f2c69a00_730
                        value_733 = "joinValues"
                        value_734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_733,))
                        value_735 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_732, value_734, True)
                        local_t2p_l79_e582939d8a_735 = value_735
                        value_737 = local_t2p_l78_74f2c69a00_730
                        value_738 = local_t2p_l79_e582939d8a_735
                        value_739 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_737, value_738, True)
                        local_t2p_l80_57d75c6e32_739 = value_739
                        value_741 = local_t2p_l80_57d75c6e32_739
                        value_742 = local_t2p_l78_74f2c69a00_730
                        value_743 = local_t2p_l79_e582939d8a_735
                        value_744 = local_t2p_l22_ac72df1520_6
                        value_745 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_744, "keys", True)
                        value_746 = _Cell(value_745)
                        value_747 = ", "
                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_747,))
                        value_749 = _Cell(value_748)
                        value_750 = _Vector([value_746, value_749], 2)
                        local_t2p_l81_ac80d6242e_750 = _Cell(value_750)
                        value_752 = local_t2p_l81_ac80d6242e_750
                        value_753 = value_752
                        value_754 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_741, value_742, value_743, value_753, True)
                        value_755 = value_754
                        value_756 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_755, True)
                        value_757 = ""
                        value_758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_757,))
                        value_759 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_756, value_758, True)
                        value_760 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_728, value_759, True)
                        value_761 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_726, value_760, True)
                        raise _Return(value_761)
                    value_708()
                else:
                    pass
                value_762 = local_t2p_l24_80c640f929_10
                value_763 = value_762 <= 7
                if value_763:
                    def value_764():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_765 = "Virheellinen avain tietueessa"
                        value_766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_765,))
                        raise _Return(value_766)
                    value_764()
                else:
                    pass
                value_767 = local_t2p_l24_80c640f929_10
                value_768 = value_767 <= 8
                if value_768:
                    def value_769():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_770 = "Virheellinen unioni"
                        value_771 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_770,))
                        raise _Return(value_771)
                    value_769()
                else:
                    pass
                value_772 = local_t2p_l24_80c640f929_10
                value_773 = value_772 <= 9
                if value_773:
                    def value_774():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_775 = "Virheellinen arvo joukossa"
                        value_776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_775,))
                        raise _Return(value_776)
                    value_774()
                else:
                    pass
                value_777 = local_t2p_l24_80c640f929_10
                value_778 = value_777 <= 10
                if value_778:
                    def value_779():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_780 = "Virheellinen syöte"
                        value_781 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_780,))
                        raise _Return(value_781)
                    value_779()
                else:
                    pass
            except _Thrown as value_13:
                if value_13.type_key == "_exception_b935f5855c8005":
                    local_t2p_l82_620cd159b2_781 = _Cell(value_13.value)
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
        value_783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_783)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5, local_t2p_l89_8ab40717a2_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l85_d19e62c43f_2 = local_t2p_l85_d19e62c43f_2._value if not local_t2p_l85_d19e62c43f_2._state else local_t2p_l85_d19e62c43f_2.get()
        local_t2p_l86_e42fdd540d_3 = local_t2p_l86_e42fdd540d_3._value if not local_t2p_l86_e42fdd540d_3._state else local_t2p_l86_e42fdd540d_3.get()
        local_t2p_l87_b8501ed3b0_4 = local_t2p_l87_b8501ed3b0_4._value if not local_t2p_l87_b8501ed3b0_4._state else local_t2p_l87_b8501ed3b0_4.get()
        local_t2p_l89_8ab40717a2_6 = local_t2p_l89_8ab40717a2_6._value if not local_t2p_l89_8ab40717a2_6._state else local_t2p_l89_8ab40717a2_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1 = True
    try:
        value_8 = local_t2p_l83_8862fa430a_0
        value_9 = local_t2p_l84_b80febd6a6_1
        value_10 = local_t2p_l85_d19e62c43f_2
        value_11 = local_t2p_l89_8ab40717a2_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l86_e42fdd540d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l87_b8501ed3b0_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l89_8ab40717a2_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn____npm_cache_packages_e149b34141797f1bdf_7437c40098(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74719225c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74719225c7(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74719225c7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74719225c7, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74719225c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74719225c7 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getSizing", True, True)
        local_t2p_l93_bae8f70828_4 = value_4
        value_6 = local_t2p_l93_bae8f70828_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Sizable", False, True)
        local_t2p_l94_457d2acd90_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FormatDictionary", False, True)
        local_t2p_l95_83189293b8_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "TypeDictionary", False, True)
        local_t2p_l96_15cb31a92e_13 = value_13
        value_15 = local_t2p_l93_bae8f70828_4
        value_16 = local_t2p_l94_457d2acd90_9
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_358c610b2f), (state, capture0,))
        value_21 = value_18(value_17)
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getSizing", 1.0, "function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }", True, True, value_21, True)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_15, value_22, True)
        value_24 = local_t2p_l94_457d2acd90_9
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l97_710aa6b62f_25 = value_25
        value_27 = local_t2p_l97_710aa6b62f_25
        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l98_fb80d8a83a_28 = value_28
        value_30 = local_t2p_l98_fb80d8a83a_28
        value_31 = "merkkiä"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "unit", value_32, True)
        value_34 = local_t2p_l98_fb80d8a83a_28
        value_35 = "merkkijonon"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "subject", value_36, True)
        value_38 = local_t2p_l98_fb80d8a83a_28
        value_39 = value_38
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "string", value_39, True)
        value_41 = local_t2p_l97_710aa6b62f_25
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l99_92f082e013_42 = value_42
        value_44 = local_t2p_l99_92f082e013_42
        value_45 = "tavua"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "unit", value_46, True)
        value_48 = local_t2p_l99_92f082e013_42
        value_49 = "tiedoston"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "subject", value_50, True)
        value_52 = local_t2p_l99_92f082e013_42
        value_53 = value_52
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "file", value_53, True)
        value_55 = local_t2p_l97_710aa6b62f_25
        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l100_b145b592de_56 = value_56
        value_58 = local_t2p_l100_b145b592de_56
        value_59 = "alkiota"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, "unit", value_60, True)
        value_62 = local_t2p_l100_b145b592de_56
        value_63 = "listan"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_62, "subject", value_64, True)
        value_66 = local_t2p_l100_b145b592de_56
        value_67 = value_66
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_55, "array", value_67, True)
        value_69 = local_t2p_l97_710aa6b62f_25
        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l101_11840e347f_70 = value_70
        value_72 = local_t2p_l101_11840e347f_70
        value_73 = "alkiota"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "unit", value_74, True)
        value_76 = local_t2p_l101_11840e347f_70
        value_77 = "joukon"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "subject", value_78, True)
        value_80 = local_t2p_l101_11840e347f_70
        value_81 = value_80
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "set", value_81, True)
        value_83 = local_t2p_l97_710aa6b62f_25
        value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l102_cfdbf1cea5_84 = value_84
        value_86 = local_t2p_l102_cfdbf1cea5_84
        value_87 = "alkiota"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "unit", value_88, True)
        value_90 = local_t2p_l102_cfdbf1cea5_84
        value_91 = "kuvauksen"
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_90, "subject", value_92, True)
        value_94 = local_t2p_l102_cfdbf1cea5_84
        value_95 = value_94
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_83, "map", value_95, True)
        value_97 = local_t2p_l97_710aa6b62f_25
        value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l103_c6600a5705_98 = value_98
        value_100 = local_t2p_l103_c6600a5705_98
        value_101 = ""
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_100, "unit", value_102, True)
        value_104 = local_t2p_l103_c6600a5705_98
        value_105 = "luvun"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_104, "subject", value_106, True)
        value_108 = local_t2p_l103_c6600a5705_98
        value_109 = value_108
        value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_97, "number", value_109, True)
        value_111 = local_t2p_l97_710aa6b62f_25
        value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l104_7e36effbcb_112 = value_112
        value_114 = local_t2p_l104_7e36effbcb_112
        value_115 = ""
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_114, "unit", value_116, True)
        value_118 = local_t2p_l104_7e36effbcb_112
        value_119 = "suuren kokonaisluvun"
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
        value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_118, "subject", value_120, True)
        value_122 = local_t2p_l104_7e36effbcb_112
        value_123 = value_122
        value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_111, "bigint", value_123, True)
        value_125 = local_t2p_l97_710aa6b62f_25
        value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l105_94afa48e74_126 = value_126
        value_128 = local_t2p_l105_94afa48e74_126
        value_129 = ""
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_128, "unit", value_130, True)
        value_132 = local_t2p_l105_94afa48e74_126
        value_133 = "kokonaisluvun"
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
        value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_132, "subject", value_134, True)
        value_136 = local_t2p_l105_94afa48e74_126
        value_137 = value_136
        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_125, "int", value_137, True)
        value_139 = local_t2p_l97_710aa6b62f_25
        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l106_ce297db04e_140 = value_140
        value_142 = local_t2p_l106_ce297db04e_140
        value_143 = ""
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
        value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_142, "unit", value_144, True)
        value_146 = local_t2p_l106_ce297db04e_140
        value_147 = "päivämäärän"
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
        value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_146, "subject", value_148, True)
        value_150 = local_t2p_l106_ce297db04e_140
        value_151 = value_150
        value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_139, "date", value_151, True)
        value_153 = local_t2p_l97_710aa6b62f_25
        value_154 = value_153
        value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_154, True)
        value_156 = local_t2p_l95_83189293b8_11
        value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l107_4e12ac27c8_157 = value_157
        value_159 = local_t2p_l107_4e12ac27c8_157
        value_160 = "säännöllinen lauseke"
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
        value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "regex", value_161, True)
        value_163 = local_t2p_l107_4e12ac27c8_157
        value_164 = "sähköpostiosoite"
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
        value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_163, "email", value_165, True)
        value_167 = local_t2p_l107_4e12ac27c8_157
        value_168 = "URL-osoite"
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
        value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_167, "url", value_169, True)
        value_171 = local_t2p_l107_4e12ac27c8_157
        value_172 = "emoji"
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
        value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_171, "emoji", value_173, True)
        value_175 = local_t2p_l107_4e12ac27c8_157
        value_176 = "UUID"
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
        value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_175, "uuid", value_177, True)
        value_179 = local_t2p_l107_4e12ac27c8_157
        value_180 = "UUIDv4"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "uuidv4", value_181, True)
        value_183 = local_t2p_l107_4e12ac27c8_157
        value_184 = "UUIDv6"
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
        value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_183, "uuidv6", value_185, True)
        value_187 = local_t2p_l107_4e12ac27c8_157
        value_188 = "nanoid"
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
        value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_187, "nanoid", value_189, True)
        value_191 = local_t2p_l107_4e12ac27c8_157
        value_192 = "GUID"
        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
        value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_191, "guid", value_193, True)
        value_195 = local_t2p_l107_4e12ac27c8_157
        value_196 = "cuid"
        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
        value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_195, "cuid", value_197, True)
        value_199 = local_t2p_l107_4e12ac27c8_157
        value_200 = "cuid2"
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
        value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_199, "cuid2", value_201, True)
        value_203 = local_t2p_l107_4e12ac27c8_157
        value_204 = "ULID"
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
        value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_203, "ulid", value_205, True)
        value_207 = local_t2p_l107_4e12ac27c8_157
        value_208 = "XID"
        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
        value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_207, "xid", value_209, True)
        value_211 = local_t2p_l107_4e12ac27c8_157
        value_212 = "KSUID"
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
        value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_211, "ksuid", value_213, True)
        value_215 = local_t2p_l107_4e12ac27c8_157
        value_216 = "ISO-aikaleima"
        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
        value_218 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_215, "datetime", value_217, True)
        value_219 = local_t2p_l107_4e12ac27c8_157
        value_220 = "ISO-päivämäärä"
        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
        value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_219, "date", value_221, True)
        value_223 = local_t2p_l107_4e12ac27c8_157
        value_224 = "ISO-aika"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_223, "time", value_225, True)
        value_227 = local_t2p_l107_4e12ac27c8_157
        value_228 = "ISO-kesto"
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_227, "duration", value_229, True)
        value_231 = local_t2p_l107_4e12ac27c8_157
        value_232 = "IPv4-osoite"
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
        value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_231, "ipv4", value_233, True)
        value_235 = local_t2p_l107_4e12ac27c8_157
        value_236 = "IPv6-osoite"
        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
        value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_235, "ipv6", value_237, True)
        value_239 = local_t2p_l107_4e12ac27c8_157
        value_240 = "MAC-osoite"
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
        value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_239, "mac", value_241, True)
        value_243 = local_t2p_l107_4e12ac27c8_157
        value_244 = "IPv4-alue"
        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
        value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_243, "cidrv4", value_245, True)
        value_247 = local_t2p_l107_4e12ac27c8_157
        value_248 = "IPv6-alue"
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
        value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_247, "cidrv6", value_249, True)
        value_251 = local_t2p_l107_4e12ac27c8_157
        value_252 = "base64-koodattu merkkijono"
        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
        value_254 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_251, "base64", value_253, True)
        value_255 = local_t2p_l107_4e12ac27c8_157
        value_256 = "base64url-koodattu merkkijono"
        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
        value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_255, "base64url", value_257, True)
        value_259 = local_t2p_l107_4e12ac27c8_157
        value_260 = "JSON-merkkijono"
        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
        value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_259, "json_string", value_261, True)
        value_263 = local_t2p_l107_4e12ac27c8_157
        value_264 = "E.164-luku"
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
        value_266 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_263, "e164", value_265, True)
        value_267 = local_t2p_l107_4e12ac27c8_157
        value_268 = "luottokortin numero"
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
        value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_267, "credit_card", value_269, True)
        value_271 = local_t2p_l107_4e12ac27c8_157
        value_272 = "valuuttakoodi"
        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
        value_274 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_271, "currency_code", value_273, True)
        value_275 = local_t2p_l107_4e12ac27c8_157
        value_276 = "IBAN"
        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
        value_278 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_275, "iban", value_277, True)
        value_279 = local_t2p_l107_4e12ac27c8_157
        value_280 = "JWT"
        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
        value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_279, "jwt", value_281, True)
        value_283 = local_t2p_l107_4e12ac27c8_157
        value_284 = "templaattimerkkijono"
        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
        value_286 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_283, "template_literal", value_285, True)
        value_287 = local_t2p_l107_4e12ac27c8_157
        value_288 = value_287
        value_289 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_288, True)
        value_290 = local_t2p_l96_15cb31a92e_13
        value_291 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l108_d9cd7b3475_291 = value_291
        value_293 = local_t2p_l108_d9cd7b3475_291
        value_294 = "NaN"
        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
        value_296 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_293, "nan", value_295, True)
        value_297 = local_t2p_l108_d9cd7b3475_291
        value_298 = value_297
        value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_290, value_298, True)
        value_300 = local_t2p_l93_bae8f70828_4
        value_301 = _Cell(value_300)
        value_302 = local_t2p_l95_83189293b8_11
        value_303 = _Cell(value_302)
        value_304 = local_t2p_l96_15cb31a92e_13
        value_305 = _Cell(value_304)
        def value_306(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_307 = capture0._value if not capture0._state else capture0.get()
                value_308 = _Cell(value_307)
                value_309 = capture1._value if not capture1._state else capture1.get()
                value_310 = _Cell(value_309)
                value_311 = capture2._value if not capture2._state else capture2.get()
                value_312 = _Cell(value_311)
                return value_306(value_308, value_310, value_312)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4b28a4ffd1), (state, capture0, capture1, capture2,))
        value_313 = value_306(value_301, value_303, value_305)
        value_314 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Virheellinen tyyppi: odotettiin instanceof ${issue.expected}, oli ${received}`;\n                }\n                return `Virheellinen tyyppi: odotettiin ${expected}, oli ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Virheellinen syöte: täytyy olla ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Virheellinen valinta: täytyy olla yksi seuraavista: ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Liian suuri: ${sizing.subject} täytyy olla ${adj}${issue.maximum.toString()} ${sizing.unit}`.trim();\n                }\n                return `Liian suuri: arvon täytyy olla ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Liian pieni: ${sizing.subject} täytyy olla ${adj}${issue.minimum.toString()} ${sizing.unit}`.trim();\n                }\n                return `Liian pieni: arvon täytyy olla ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Virheellinen syöte: täytyy alkaa \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Virheellinen syöte: täytyy loppua \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Virheellinen syöte: täytyy sisältää \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\") {\n                    return `Virheellinen syöte: täytyy vastata säännöllistä lauseketta ${_issue.pattern}`;\n                }\n                return `Virheellinen ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Virheellinen luku: täytyy olla luvun ${issue.divisor} monikerta`;\n            case \"unrecognized_keys\":\n                return `${issue.keys.length > 1 ? \"Tuntemattomat avaimet\" : \"Tuntematon avain\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return \"Virheellinen avain tietueessa\";\n            case \"invalid_union\":\n                return \"Virheellinen unioni\";\n            case \"invalid_element\":\n                return \"Virheellinen arvo joukossa\";\n            default:\n                return `Virheellinen syöte`;\n        }\n    }", False, True, value_313, True)
        return value_314
        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_315
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_cfd52e7c72(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cfd52e7c72"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
    try:
        value_5 = local_t2p_l112_d2555c70f0_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l109_9cb708f1bd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l110_ea352cdc7a_1
        value_10 = _Cell(value_9)
        value_11 = fn____npm_cache_packages_e149b34141797f1bdf_74719225c7(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45f5b10360 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45f5b10360(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45f5b10360"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f5b10360, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f5b10360:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f5b10360 = True
    try:
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l117_eddef7ff3e_5 = value_5
        value_7 = local_t2p_l117_eddef7ff3e_5
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_69433ebeb9
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "error", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _Vector([], 0)
        local_t2p_l118_0f6ac37989_11 = _Cell(value_11)
        value_13 = local_t2p_l118_0f6ac37989_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_14, "error", True, True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "localeError", value_15, True)
        value_17 = local_t2p_l117_eddef7ff3e_5
        value_18 = value_17
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_7b8675fefb(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b8675fefb"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
        local_t2p_l120_83e9545801_1 = local_t2p_l120_83e9545801_1._value if not local_t2p_l120_83e9545801_1._state else local_t2p_l120_83e9545801_1.get()
        local_t2p_l121_e79894b9e9_2 = local_t2p_l121_e79894b9e9_2._value if not local_t2p_l121_e79894b9e9_2._state else local_t2p_l121_e79894b9e9_2.get()
        local_t2p_l122_6062ad4e09_3 = local_t2p_l122_6062ad4e09_3._value if not local_t2p_l122_6062ad4e09_3._state else local_t2p_l122_6062ad4e09_3.get()
    try:
        value_5 = local_t2p_l122_6062ad4e09_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l119_ee62bc8e3f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l120_83e9545801_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l121_e79894b9e9_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_45f5b10360(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_afc4d0e8dd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_afc4d0e8dd"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_187e66044a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_187e66044a"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_50b509b1df
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c098fc10ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_c098fc10ff(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c098fc10ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c098fc10ff, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c098fc10ff:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c098fc10ff = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_59a44c48f6), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7825007ba1), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2b8a45fe75), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_6fb3cffd25(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6fb3cffd25, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6fb3cffd25), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0719999750 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0719999750(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0719999750"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0719999750, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0719999750:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0719999750 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_461b6c787e = False
def fn____npm_cache_packages_e149b34141797f1bdf_461b6c787e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_461b6c787e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_461b6c787e, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_461b6c787e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_461b6c787e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_7b8675fefb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7b8675fefb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7b8675fefb), (state, ))
        value_2 = value_1()
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "default", 0.0, "function () {\n    return {\n        localeError: error(),\n    };\n}", True, True, value_2, True)
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, "default", value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78c5f6e323 = False
def fn____npm_cache_packages_e149b34141797f1bdf_78c5f6e323(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78c5f6e323"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78c5f6e323, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78c5f6e323:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78c5f6e323 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_90d1ca8ce3(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90d1ca8ce3"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_c098fc10ff(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
