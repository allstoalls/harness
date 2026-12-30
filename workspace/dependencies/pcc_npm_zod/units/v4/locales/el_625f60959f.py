# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_fa18ba1a58(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f656c5f6a73_s7432705f7377697463685f627265616b5f31383430"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_fa18ba1a58._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_fa18ba1a58(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d862c51a29
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_c053e50ad6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c053e50ad6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c053e50ad6), (state, ))
        value_3 = value_2()
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 0.0, "() => {\n    const Sizable = {\n        string: { unit: \"χαρακτήρες\", verb: \"να έχει\" },\n        file: { unit: \"bytes\", verb: \"να έχει\" },\n        array: { unit: \"στοιχεία\", verb: \"να έχει\" },\n        set: { unit: \"στοιχεία\", verb: \"να έχει\" },\n        map: { unit: \"καταχωρήσεις\", verb: \"να έχει\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"είσοδος\",\n        email: \"διεύθυνση email\",\n        url: \"URL\",\n        emoji: \"emoji\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO ημερομηνία και ώρα\",\n        date: \"ISO ημερομηνία\",\n        time: \"ISO ώρα\",\n        duration: \"ISO διάρκεια\",\n        ipv4: \"διεύθυνση IPv4\",\n        ipv6: \"διεύθυνση IPv6\",\n        mac: \"διεύθυνση MAC\",\n        cidrv4: \"εύρος IPv4\",\n        cidrv6: \"εύρος IPv6\",\n        base64: \"συμβολοσειρά κωδικοποιημένη σε base64\",\n        base64url: \"συμβολοσειρά κωδικοποιημένη σε base64url\",\n        json_string: \"συμβολοσειρά JSON\",\n        e164: \"αριθμός E.164\",\n        credit_card: \"αριθμός πιστωτικής κάρτας\",\n        currency_code: \"κωδικός νομίσματος\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"είσοδος\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (typeof issue.expected === \"string\" && /^[A-Z]/.test(issue.expected)) {\n                    return `Μη έγκυρη είσοδος: αναμενόταν instanceof ${issue.expected}, λήφθηκε ${received}`;\n                }\n                return `Μη έγκυρη είσοδος: αναμενόταν ${expected}, λήφθηκε ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Μη έγκυρη είσοδος: αναμενόταν ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Μη έγκυρη επιλογή: αναμενόταν ένα από ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Πολύ μεγάλο: αναμενόταν ${issue.origin ?? \"τιμή\"} να έχει ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"στοιχεία\"}`;\n                return `Πολύ μεγάλο: αναμενόταν ${issue.origin ?? \"τιμή\"} να είναι ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Πολύ μικρό: αναμενόταν ${issue.origin} να έχει ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Πολύ μικρό: αναμενόταν ${issue.origin} να είναι ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να ξεκινά με \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να τελειώνει με \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να περιέχει \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να ταιριάζει με το μοτίβο ${_issue.pattern}`;\n                return `Μη έγκυρο: ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Μη έγκυρος αριθμός: πρέπει να είναι πολλαπλάσιο του ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Άγνωστ${issue.keys.length > 1 ? \"α\" : \"ο\"} κλειδ${issue.keys.length > 1 ? \"ιά\" : \"ί\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Μη έγκυρο κλειδί στο ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Μη έγκυρη είσοδος\";\n            case \"invalid_element\":\n                return `Μη έγκυρη τιμή στο ${issue.origin}`;\n            default:\n                return `Μη έγκυρη είσοδος`;\n        }\n    };\n}", False, True, value_3, True)
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1bee7f768d = False
def fn____npm_cache_packages_e149b34141797f1bdf_1bee7f768d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1bee7f768d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bee7f768d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bee7f768d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bee7f768d = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b = False
def fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_1649fd9a0f(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1649fd9a0f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1649fd9a0f), (state, ))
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

def fn____npm_cache_packages_e149b34141797f1bdf_26360dcc4c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26360dcc4c"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9c1a58d068 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9c1a58d068(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9c1a58d068"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c1a58d068, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c1a58d068:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c1a58d068 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_825b406ab5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_825b406ab5(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_825b406ab5"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l9_48b1474cb7_5 = local_t2p_l9_48b1474cb7_5._value if not local_t2p_l9_48b1474cb7_5._state else local_t2p_l9_48b1474cb7_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_825b406ab5, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_825b406ab5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_825b406ab5 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_68613a2020 = False
def fn____npm_cache_packages_e149b34141797f1bdf_68613a2020(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_68613a2020"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
        local_t2p_l13_7c5e0b83ce_2 = local_t2p_l13_7c5e0b83ce_2._value if not local_t2p_l13_7c5e0b83ce_2._state else local_t2p_l13_7c5e0b83ce_2.get()
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
        local_t2p_l15_c11a0aeb31_4 = local_t2p_l15_c11a0aeb31_4._value if not local_t2p_l15_c11a0aeb31_4._state else local_t2p_l15_c11a0aeb31_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_68613a2020, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_68613a2020:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_68613a2020 = True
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
        value_17 = fn____npm_cache_packages_e149b34141797f1bdf_825b406ab5(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa024c4f41 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa024c4f41(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa024c4f41"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
        local_t2p_l22_ac72df1520_6 = local_t2p_l22_ac72df1520_6._value if not local_t2p_l22_ac72df1520_6._state else local_t2p_l22_ac72df1520_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa024c4f41, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa024c4f41:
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa024c4f41 = True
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
                        value_172 = local_t2p_l22_ac72df1520_6
                        value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "expected", True)
                        value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_173, True)
                        value_175 = value_174
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                        value_177 = "string"
                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                        value_179 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_176, value_178, True)
                        value_180 = value_179
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_180,))
                        local_t2p_l34_ff37ecc8ca_181 = value_181
                        value_183 = local_t2p_l34_ff37ecc8ca_181
                        value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183, True)
                        if value_184:
                            value_186 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[A-Z]/", True)
                            local_t2p_l35_b2aa569bbd_186 = value_186
                            value_188 = local_t2p_l35_b2aa569bbd_186
                            value_189 = "test"
                            value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                            value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_188, value_190, True)
                            local_t2p_l36_817f2a98e4_191 = value_191
                            value_193 = local_t2p_l35_b2aa569bbd_186
                            value_194 = local_t2p_l36_817f2a98e4_191
                            value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_193, value_194, True)
                            local_t2p_l37_91a9f6584d_195 = value_195
                            value_197 = local_t2p_l37_91a9f6584d_195
                            value_198 = local_t2p_l35_b2aa569bbd_186
                            value_199 = local_t2p_l36_817f2a98e4_191
                            value_200 = local_t2p_l22_ac72df1520_6
                            value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_200, "expected", True)
                            value_202 = _Cell(value_201)
                            value_203 = _Vector([value_202], 1)
                            local_t2p_l38_1ba6fabe56_203 = _Cell(value_203)
                            value_205 = local_t2p_l38_1ba6fabe56_203
                            value_206 = value_205
                            value_207 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_197, value_198, value_199, value_206, True)
                            value_208 = value_207
                            value_185 = value_208
                        else:
                            value_209 = local_t2p_l34_ff37ecc8ca_181
                            value_185 = value_209
                        value_210 = value_185
                        value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_210, True)
                        if value_211:
                            value_212 = "Μη έγκυρη είσοδος: αναμενόταν instanceof "
                            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                            value_214 = local_t2p_l22_ac72df1520_6
                            value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_214, "expected", True)
                            value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_215, True)
                            value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_213, value_216, True)
                            value_218 = ", λήφθηκε "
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
                        else:
                            pass
                        value_228 = "Μη έγκυρη είσοδος: αναμενόταν "
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                        value_230 = local_t2p_l25_e68f9c066f_100
                        value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
                        value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_231, True)
                        value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_229, value_232, True)
                        value_234 = ", λήφθηκε "
                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
                        value_236 = local_t2p_l27_bbe1d21ecf_104
                        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
                        value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_237, True)
                        value_239 = ""
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_238, value_240, True)
                        value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_235, value_241, True)
                        value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_233, value_242, True)
                        raise _Return(value_243)
                    value_99()
                else:
                    pass
                value_244 = local_t2p_l24_80c640f929_10
                value_245 = value_244 <= 1
                if value_245:
                    def value_246():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_247 = local_t2p_l22_ac72df1520_6
                        value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_247, "values", True)
                        value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_248, "length", True)
                        value_250 = 1.0
                        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_250,))
                        value_252 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_249, value_251, True)
                        value_253 = value_252
                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_253,))
                        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_254, True)
                        if value_255:
                            value_256 = "Μη έγκυρη είσοδος: αναμενόταν "
                            value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                            value_258 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                            value_258 = value_258._value if not value_258._state else value_258.get()
                            value_259 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_258, True)
                            local_t2p_l39_f5e4bdac94_259 = value_259
                            value_261 = local_t2p_l39_f5e4bdac94_259
                            value_262 = "stringifyPrimitive"
                            value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                            value_264 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_261, value_263, True)
                            local_t2p_l40_8779ef86a9_264 = value_264
                            value_266 = local_t2p_l39_f5e4bdac94_259
                            value_267 = local_t2p_l40_8779ef86a9_264
                            value_268 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_266, value_267, True)
                            local_t2p_l41_2e65edf862_268 = value_268
                            value_270 = local_t2p_l41_2e65edf862_268
                            value_271 = local_t2p_l39_f5e4bdac94_259
                            value_272 = local_t2p_l40_8779ef86a9_264
                            value_273 = local_t2p_l22_ac72df1520_6
                            value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_273, "values", True)
                            value_275 = 0.0
                            value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_275,))
                            value_277 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_274, value_276, True)
                            value_278 = _Cell(value_277)
                            value_279 = _Vector([value_278], 1)
                            local_t2p_l42_cf6373f4d7_279 = _Cell(value_279)
                            value_281 = local_t2p_l42_cf6373f4d7_279
                            value_282 = value_281
                            value_283 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_270, value_271, value_272, value_282, True)
                            value_284 = value_283
                            value_285 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_284, True)
                            value_286 = ""
                            value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                            value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_285, value_287, True)
                            value_289 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_257, value_288, True)
                            raise _Return(value_289)
                        else:
                            pass
                        value_290 = "Μη έγκυρη επιλογή: αναμενόταν ένα από "
                        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                        value_292 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                        value_292 = value_292._value if not value_292._state else value_292.get()
                        value_293 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_292, True)
                        local_t2p_l43_afdf41e8b9_293 = value_293
                        value_295 = local_t2p_l43_afdf41e8b9_293
                        value_296 = "joinValues"
                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                        value_298 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_295, value_297, True)
                        local_t2p_l44_98e87f3811_298 = value_298
                        value_300 = local_t2p_l43_afdf41e8b9_293
                        value_301 = local_t2p_l44_98e87f3811_298
                        value_302 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_300, value_301, True)
                        local_t2p_l45_43479e4ff3_302 = value_302
                        value_304 = local_t2p_l45_43479e4ff3_302
                        value_305 = local_t2p_l43_afdf41e8b9_293
                        value_306 = local_t2p_l44_98e87f3811_298
                        value_307 = local_t2p_l22_ac72df1520_6
                        value_308 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_307, "values", True)
                        value_309 = _Cell(value_308)
                        value_310 = "|"
                        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                        value_312 = _Cell(value_311)
                        value_313 = _Vector([value_309, value_312], 2)
                        local_t2p_l46_1d7e83e9bb_313 = _Cell(value_313)
                        value_315 = local_t2p_l46_1d7e83e9bb_313
                        value_316 = value_315
                        value_317 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_304, value_305, value_306, value_316, True)
                        value_318 = value_317
                        value_319 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_318, True)
                        value_320 = ""
                        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                        value_322 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_319, value_321, True)
                        value_323 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_291, value_322, True)
                        raise _Return(value_323)
                    value_246()
                else:
                    pass
                value_324 = local_t2p_l24_80c640f929_10
                value_325 = value_324 <= 2
                if value_325:
                    def value_326():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_327 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "adj", False, True)
                        local_t2p_l47_e24738c294_327 = value_327
                        value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sizing", False, True)
                        local_t2p_l48_6e13c3f6c3_329 = value_329
                        value_331 = local_t2p_l47_e24738c294_327
                        value_332 = local_t2p_l22_ac72df1520_6
                        value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_332, "inclusive", True)
                        value_334 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_333, True)
                        if value_334:
                            value_336 = "<="
                            value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                            value_335 = value_337
                        else:
                            value_338 = "<"
                            value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_338,))
                            value_335 = value_339
                        value_340 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_331, value_335, True)
                        value_341 = local_t2p_l48_6e13c3f6c3_329
                        value_342 = local_t2p_l16_0ee134e0ea_0
                        value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_342, True)
                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_345 = local_t2p_l22_ac72df1520_6
                        value_346 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_345, "origin", True)
                        value_347 = _Cell(value_346)
                        value_348 = _Vector([value_347], 1)
                        local_t2p_l49_dfa465f779_348 = _Cell(value_348)
                        value_350 = local_t2p_l49_dfa465f779_348
                        value_351 = value_350
                        value_352 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_343, value_344, value_351, "getSizing", True, True)
                        value_353 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_341, value_352, True)
                        value_354 = local_t2p_l48_6e13c3f6c3_329
                        value_355 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_354, True)
                        value_356 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_355, True)
                        if value_356:
                            value_357 = "Πολύ μεγάλο: αναμενόταν "
                            value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                            value_359 = local_t2p_l22_ac72df1520_6
                            value_360 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_359, "origin", True)
                            local_t2p_l50_a93244f920_360 = value_360
                            value_362 = local_t2p_l50_a93244f920_360
                            value_363 = value_362.tag
                            value_364 = value_363 == 0
                            value_365 = value_364
                            if not value_364:
                                value_366 = local_t2p_l50_a93244f920_360
                                value_367 = value_366.tag
                                value_368 = value_367 == 1
                                value_365 = value_368
                            if value_365:
                                value_370 = "τιμή"
                                value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_370,))
                                value_369 = value_371
                            else:
                                value_372 = local_t2p_l50_a93244f920_360
                                value_369 = value_372
                            value_373 = value_369
                            value_374 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_373, True)
                            value_375 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_358, value_374, True)
                            value_376 = " να έχει "
                            value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_376,))
                            value_378 = local_t2p_l47_e24738c294_327
                            value_379 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_378, True)
                            value_380 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_379, True)
                            value_381 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_377, value_380, True)
                            value_382 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_375, value_381, True)
                            value_383 = ""
                            value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
                            value_385 = local_t2p_l22_ac72df1520_6
                            value_386 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_385, "maximum", True)
                            local_t2p_l51_495981ac44_386 = value_386
                            value_388 = local_t2p_l51_495981ac44_386
                            value_389 = "toString"
                            value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_389,))
                            value_391 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_388, value_390, True)
                            local_t2p_l52_4223434bf1_391 = value_391
                            value_393 = local_t2p_l51_495981ac44_386
                            value_394 = local_t2p_l52_4223434bf1_391
                            value_395 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_393, value_394, True)
                            local_t2p_l53_5fc9cb59f5_395 = value_395
                            value_397 = local_t2p_l53_5fc9cb59f5_395
                            value_398 = local_t2p_l51_495981ac44_386
                            value_399 = local_t2p_l52_4223434bf1_391
                            value_400 = _Vector([], 0)
                            local_t2p_l54_0591951947_400 = _Cell(value_400)
                            value_402 = local_t2p_l54_0591951947_400
                            value_403 = value_402
                            value_404 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_397, value_398, value_399, value_403, True)
                            value_405 = value_404
                            value_406 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_405, True)
                            value_407 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_384, value_406, True)
                            value_408 = " "
                            value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_408,))
                            value_410 = local_t2p_l48_6e13c3f6c3_329
                            value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410, True)
                            value_412 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_411, "unit", True)
                            local_t2p_l55_88de113ff7_412 = value_412
                            value_414 = local_t2p_l55_88de113ff7_412
                            value_415 = value_414.tag
                            value_416 = value_415 == 0
                            value_417 = value_416
                            if not value_416:
                                value_418 = local_t2p_l55_88de113ff7_412
                                value_419 = value_418.tag
                                value_420 = value_419 == 1
                                value_417 = value_420
                            if value_417:
                                value_422 = "στοιχεία"
                                value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_422,))
                                value_421 = value_423
                            else:
                                value_424 = local_t2p_l55_88de113ff7_412
                                value_421 = value_424
                            value_425 = value_421
                            value_426 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_425, True)
                            value_427 = ""
                            value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
                            value_429 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_426, value_428, True)
                            value_430 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_409, value_429, True)
                            value_431 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_407, value_430, True)
                            value_432 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_382, value_431, True)
                            raise _Return(value_432)
                        else:
                            pass
                        value_433 = "Πολύ μεγάλο: αναμενόταν "
                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_433,))
                        value_435 = local_t2p_l22_ac72df1520_6
                        value_436 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_435, "origin", True)
                        local_t2p_l56_3eec12e389_436 = value_436
                        value_438 = local_t2p_l56_3eec12e389_436
                        value_439 = value_438.tag
                        value_440 = value_439 == 0
                        value_441 = value_440
                        if not value_440:
                            value_442 = local_t2p_l56_3eec12e389_436
                            value_443 = value_442.tag
                            value_444 = value_443 == 1
                            value_441 = value_444
                        if value_441:
                            value_446 = "τιμή"
                            value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_446,))
                            value_445 = value_447
                        else:
                            value_448 = local_t2p_l56_3eec12e389_436
                            value_445 = value_448
                        value_449 = value_445
                        value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_449, True)
                        value_451 = " να είναι "
                        value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_451,))
                        value_453 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_450, value_452, True)
                        value_454 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_434, value_453, True)
                        value_455 = local_t2p_l47_e24738c294_327
                        value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455, True)
                        value_457 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_456, True)
                        value_458 = ""
                        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_458,))
                        value_460 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_457, value_459, True)
                        value_461 = local_t2p_l22_ac72df1520_6
                        value_462 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_461, "maximum", True)
                        local_t2p_l57_b6d032597d_462 = value_462
                        value_464 = local_t2p_l57_b6d032597d_462
                        value_465 = "toString"
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                        value_467 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_464, value_466, True)
                        local_t2p_l58_6c79e4146d_467 = value_467
                        value_469 = local_t2p_l57_b6d032597d_462
                        value_470 = local_t2p_l58_6c79e4146d_467
                        value_471 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_469, value_470, True)
                        local_t2p_l59_1390630493_471 = value_471
                        value_473 = local_t2p_l59_1390630493_471
                        value_474 = local_t2p_l57_b6d032597d_462
                        value_475 = local_t2p_l58_6c79e4146d_467
                        value_476 = _Vector([], 0)
                        local_t2p_l60_9f8a8b22eb_476 = _Cell(value_476)
                        value_478 = local_t2p_l60_9f8a8b22eb_476
                        value_479 = value_478
                        value_480 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_473, value_474, value_475, value_479, True)
                        value_481 = value_480
                        value_482 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_481, True)
                        value_483 = ""
                        value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_483,))
                        value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_482, value_484, True)
                        value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_460, value_485, True)
                        value_487 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_454, value_486, True)
                        raise _Return(value_487)
                    value_326()
                else:
                    pass
                value_488 = local_t2p_l24_80c640f929_10
                value_489 = value_488 <= 3
                if value_489:
                    def value_490():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_491 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "adj", False, True)
                        local_t2p_l61_2f58a2b6a6_491 = value_491
                        value_493 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sizing", False, True)
                        local_t2p_l62_b3013a9588_493 = value_493
                        value_495 = local_t2p_l61_2f58a2b6a6_491
                        value_496 = local_t2p_l22_ac72df1520_6
                        value_497 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_496, "inclusive", True)
                        value_498 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_497, True)
                        if value_498:
                            value_500 = ">="
                            value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_500,))
                            value_499 = value_501
                        else:
                            value_502 = ">"
                            value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_502,))
                            value_499 = value_503
                        value_504 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_495, value_499, True)
                        value_505 = local_t2p_l62_b3013a9588_493
                        value_506 = local_t2p_l16_0ee134e0ea_0
                        value_507 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_506, True)
                        value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_509 = local_t2p_l22_ac72df1520_6
                        value_510 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_509, "origin", True)
                        value_511 = _Cell(value_510)
                        value_512 = _Vector([value_511], 1)
                        local_t2p_l63_db453540ac_512 = _Cell(value_512)
                        value_514 = local_t2p_l63_db453540ac_512
                        value_515 = value_514
                        value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_507, value_508, value_515, "getSizing", True, True)
                        value_517 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_505, value_516, True)
                        value_518 = local_t2p_l62_b3013a9588_493
                        value_519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_518, True)
                        value_520 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_519, True)
                        if value_520:
                            value_521 = "Πολύ μικρό: αναμενόταν "
                            value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_521,))
                            value_523 = local_t2p_l22_ac72df1520_6
                            value_524 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_523, "origin", True)
                            value_525 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_524, True)
                            value_526 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_522, value_525, True)
                            value_527 = " να έχει "
                            value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_527,))
                            value_529 = local_t2p_l61_2f58a2b6a6_491
                            value_530 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_529, True)
                            value_531 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_530, True)
                            value_532 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_528, value_531, True)
                            value_533 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_526, value_532, True)
                            value_534 = ""
                            value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_534,))
                            value_536 = local_t2p_l22_ac72df1520_6
                            value_537 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_536, "minimum", True)
                            local_t2p_l64_adcd6ff785_537 = value_537
                            value_539 = local_t2p_l64_adcd6ff785_537
                            value_540 = "toString"
                            value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_540,))
                            value_542 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_539, value_541, True)
                            local_t2p_l65_f9c133897b_542 = value_542
                            value_544 = local_t2p_l64_adcd6ff785_537
                            value_545 = local_t2p_l65_f9c133897b_542
                            value_546 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_544, value_545, True)
                            local_t2p_l66_5e235f308e_546 = value_546
                            value_548 = local_t2p_l66_5e235f308e_546
                            value_549 = local_t2p_l64_adcd6ff785_537
                            value_550 = local_t2p_l65_f9c133897b_542
                            value_551 = _Vector([], 0)
                            local_t2p_l67_c324e1f797_551 = _Cell(value_551)
                            value_553 = local_t2p_l67_c324e1f797_551
                            value_554 = value_553
                            value_555 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_548, value_549, value_550, value_554, True)
                            value_556 = value_555
                            value_557 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_556, True)
                            value_558 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_535, value_557, True)
                            value_559 = " "
                            value_560 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_559,))
                            value_561 = local_t2p_l62_b3013a9588_493
                            value_562 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_561, True)
                            value_563 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_562, "unit", True)
                            value_564 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_563, True)
                            value_565 = ""
                            value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_565,))
                            value_567 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_564, value_566, True)
                            value_568 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_560, value_567, True)
                            value_569 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_558, value_568, True)
                            value_570 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_533, value_569, True)
                            raise _Return(value_570)
                        else:
                            pass
                        value_571 = "Πολύ μικρό: αναμενόταν "
                        value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_571,))
                        value_573 = local_t2p_l22_ac72df1520_6
                        value_574 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_573, "origin", True)
                        value_575 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_574, True)
                        value_576 = " να είναι "
                        value_577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_576,))
                        value_578 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_575, value_577, True)
                        value_579 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_572, value_578, True)
                        value_580 = local_t2p_l61_2f58a2b6a6_491
                        value_581 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_580, True)
                        value_582 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_581, True)
                        value_583 = ""
                        value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                        value_585 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_582, value_584, True)
                        value_586 = local_t2p_l22_ac72df1520_6
                        value_587 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_586, "minimum", True)
                        local_t2p_l68_7c1e8a52bd_587 = value_587
                        value_589 = local_t2p_l68_7c1e8a52bd_587
                        value_590 = "toString"
                        value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_590,))
                        value_592 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_589, value_591, True)
                        local_t2p_l69_b7c6e616fa_592 = value_592
                        value_594 = local_t2p_l68_7c1e8a52bd_587
                        value_595 = local_t2p_l69_b7c6e616fa_592
                        value_596 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_594, value_595, True)
                        local_t2p_l70_df915044d4_596 = value_596
                        value_598 = local_t2p_l70_df915044d4_596
                        value_599 = local_t2p_l68_7c1e8a52bd_587
                        value_600 = local_t2p_l69_b7c6e616fa_592
                        value_601 = _Vector([], 0)
                        local_t2p_l71_410ee583b3_601 = _Cell(value_601)
                        value_603 = local_t2p_l71_410ee583b3_601
                        value_604 = value_603
                        value_605 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_598, value_599, value_600, value_604, True)
                        value_606 = value_605
                        value_607 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_606, True)
                        value_608 = ""
                        value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_608,))
                        value_610 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_607, value_609, True)
                        value_611 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_585, value_610, True)
                        value_612 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_579, value_611, True)
                        raise _Return(value_612)
                    value_490()
                else:
                    pass
                value_613 = local_t2p_l24_80c640f929_10
                value_614 = value_613 <= 4
                if value_614:
                    def value_615():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_616 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_issue", False, True)
                        local_t2p_l72_8a8b358134_616 = value_616
                        value_618 = local_t2p_l72_8a8b358134_616
                        value_619 = local_t2p_l22_ac72df1520_6
                        value_620 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_618, value_619, True)
                        value_621 = local_t2p_l72_8a8b358134_616
                        value_622 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_621, True)
                        value_623 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_622, "format", True)
                        value_624 = "starts_with"
                        value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_624,))
                        value_626 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_623, value_625, True)
                        value_627 = value_626
                        value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_627,))
                        value_629 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_628, True)
                        if value_629:
                            value_630 = "Μη έγκυρη συμβολοσειρά: πρέπει να ξεκινά με \""
                            value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_630,))
                            value_632 = local_t2p_l72_8a8b358134_616
                            value_633 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_632, True)
                            value_634 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_633, "prefix", True)
                            value_635 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_634, True)
                            value_636 = "\""
                            value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_636,))
                            value_638 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_635, value_637, True)
                            value_639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_631, value_638, True)
                            raise _Return(value_639)
                        else:
                            pass
                        value_640 = local_t2p_l72_8a8b358134_616
                        value_641 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_640, True)
                        value_642 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_641, "format", True)
                        value_643 = "ends_with"
                        value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_643,))
                        value_645 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_642, value_644, True)
                        value_646 = value_645
                        value_647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_646,))
                        value_648 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_647, True)
                        if value_648:
                            value_649 = "Μη έγκυρη συμβολοσειρά: πρέπει να τελειώνει με \""
                            value_650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_649,))
                            value_651 = local_t2p_l72_8a8b358134_616
                            value_652 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_651, True)
                            value_653 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_652, "suffix", True)
                            value_654 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_653, True)
                            value_655 = "\""
                            value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_655,))
                            value_657 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_654, value_656, True)
                            value_658 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_650, value_657, True)
                            raise _Return(value_658)
                        else:
                            pass
                        value_659 = local_t2p_l72_8a8b358134_616
                        value_660 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_659, True)
                        value_661 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_660, "format", True)
                        value_662 = "includes"
                        value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_662,))
                        value_664 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_661, value_663, True)
                        value_665 = value_664
                        value_666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_665,))
                        value_667 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_666, True)
                        if value_667:
                            value_668 = "Μη έγκυρη συμβολοσειρά: πρέπει να περιέχει \""
                            value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_668,))
                            value_670 = local_t2p_l72_8a8b358134_616
                            value_671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_670, True)
                            value_672 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_671, "includes", True)
                            value_673 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_672, True)
                            value_674 = "\""
                            value_675 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_674,))
                            value_676 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_673, value_675, True)
                            value_677 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_669, value_676, True)
                            raise _Return(value_677)
                        else:
                            pass
                        value_678 = local_t2p_l72_8a8b358134_616
                        value_679 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_678, True)
                        value_680 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_679, "format", True)
                        value_681 = "regex"
                        value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_681,))
                        value_683 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_680, value_682, True)
                        value_684 = value_683
                        value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_684,))
                        value_686 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_685, True)
                        if value_686:
                            value_687 = "Μη έγκυρη συμβολοσειρά: πρέπει να ταιριάζει με το μοτίβο "
                            value_688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_687,))
                            value_689 = local_t2p_l72_8a8b358134_616
                            value_690 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_689, True)
                            value_691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_690, "pattern", True)
                            value_692 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_691, True)
                            value_693 = ""
                            value_694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_693,))
                            value_695 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_692, value_694, True)
                            value_696 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_688, value_695, True)
                            raise _Return(value_696)
                        else:
                            pass
                        value_697 = "Μη έγκυρο: "
                        value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_697,))
                        value_699 = local_t2p_l17_abcbcd630c_1
                        value_700 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_699, True)
                        value_701 = local_t2p_l72_8a8b358134_616
                        value_702 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_701, True)
                        value_703 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_702, "format", True)
                        value_704 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_700, value_703, True)
                        local_t2p_l73_0c46b7f83c_704 = value_704
                        value_706 = local_t2p_l73_0c46b7f83c_704
                        value_707 = value_706.tag
                        value_708 = value_707 == 0
                        value_709 = value_708
                        if not value_708:
                            value_710 = local_t2p_l73_0c46b7f83c_704
                            value_711 = value_710.tag
                            value_712 = value_711 == 1
                            value_709 = value_712
                        if value_709:
                            value_714 = local_t2p_l22_ac72df1520_6
                            value_715 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_714, "format", True)
                            value_713 = value_715
                        else:
                            value_716 = local_t2p_l73_0c46b7f83c_704
                            value_713 = value_716
                        value_717 = value_713
                        value_718 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_717, True)
                        value_719 = ""
                        value_720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_719,))
                        value_721 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_718, value_720, True)
                        value_722 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_698, value_721, True)
                        raise _Return(value_722)
                    value_615()
                else:
                    pass
                value_723 = local_t2p_l24_80c640f929_10
                value_724 = value_723 <= 5
                if value_724:
                    def value_725():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_726 = "Μη έγκυρος αριθμός: πρέπει να είναι πολλαπλάσιο του "
                        value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_726,))
                        value_728 = local_t2p_l22_ac72df1520_6
                        value_729 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_728, "divisor", True)
                        value_730 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_729, True)
                        value_731 = ""
                        value_732 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_731,))
                        value_733 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_730, value_732, True)
                        value_734 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_727, value_733, True)
                        raise _Return(value_734)
                    value_725()
                else:
                    pass
                value_735 = local_t2p_l24_80c640f929_10
                value_736 = value_735 <= 6
                if value_736:
                    def value_737():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_738 = "Άγνωστ"
                        value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_738,))
                        value_740 = local_t2p_l22_ac72df1520_6
                        value_741 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_740, "keys", True)
                        value_742 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_741, "length", True)
                        value_743 = 1.0
                        value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_743,))
                        value_745 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_742, value_744, "Gt", True)
                        value_746 = value_745
                        value_747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_746,))
                        value_748 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_747, True)
                        if value_748:
                            value_750 = "α"
                            value_751 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_750,))
                            value_749 = value_751
                        else:
                            value_752 = "ο"
                            value_753 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_752,))
                            value_749 = value_753
                        value_754 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_749, True)
                        value_755 = " κλειδ"
                        value_756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_755,))
                        value_757 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_754, value_756, True)
                        value_758 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_739, value_757, True)
                        value_759 = local_t2p_l22_ac72df1520_6
                        value_760 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_759, "keys", True)
                        value_761 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_760, "length", True)
                        value_762 = 1.0
                        value_763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_762,))
                        value_764 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_761, value_763, "Gt", True)
                        value_765 = value_764
                        value_766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_765,))
                        value_767 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_766, True)
                        if value_767:
                            value_769 = "ιά"
                            value_770 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_769,))
                            value_768 = value_770
                        else:
                            value_771 = "ί"
                            value_772 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_771,))
                            value_768 = value_772
                        value_773 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_768, True)
                        value_774 = ": "
                        value_775 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_774,))
                        value_776 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_773, value_775, True)
                        value_777 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                        value_777 = value_777._value if not value_777._state else value_777.get()
                        value_778 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_777, True)
                        local_t2p_l74_dfd2936577_778 = value_778
                        value_780 = local_t2p_l74_dfd2936577_778
                        value_781 = "joinValues"
                        value_782 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_781,))
                        value_783 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_780, value_782, True)
                        local_t2p_l75_8904cfc5f1_783 = value_783
                        value_785 = local_t2p_l74_dfd2936577_778
                        value_786 = local_t2p_l75_8904cfc5f1_783
                        value_787 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_785, value_786, True)
                        local_t2p_l76_7abea40ec6_787 = value_787
                        value_789 = local_t2p_l76_7abea40ec6_787
                        value_790 = local_t2p_l74_dfd2936577_778
                        value_791 = local_t2p_l75_8904cfc5f1_783
                        value_792 = local_t2p_l22_ac72df1520_6
                        value_793 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_792, "keys", True)
                        value_794 = _Cell(value_793)
                        value_795 = ", "
                        value_796 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_795,))
                        value_797 = _Cell(value_796)
                        value_798 = _Vector([value_794, value_797], 2)
                        local_t2p_l77_93acd82ba8_798 = _Cell(value_798)
                        value_800 = local_t2p_l77_93acd82ba8_798
                        value_801 = value_800
                        value_802 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_789, value_790, value_791, value_801, True)
                        value_803 = value_802
                        value_804 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_803, True)
                        value_805 = ""
                        value_806 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_805,))
                        value_807 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_804, value_806, True)
                        value_808 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_776, value_807, True)
                        value_809 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_758, value_808, True)
                        raise _Return(value_809)
                    value_737()
                else:
                    pass
                value_810 = local_t2p_l24_80c640f929_10
                value_811 = value_810 <= 7
                if value_811:
                    def value_812():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_813 = "Μη έγκυρο κλειδί στο "
                        value_814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_813,))
                        value_815 = local_t2p_l22_ac72df1520_6
                        value_816 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_815, "origin", True)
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
                value_823 = value_822 <= 8
                if value_823:
                    def value_824():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_825 = "Μη έγκυρη είσοδος"
                        value_826 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_825,))
                        raise _Return(value_826)
                    value_824()
                else:
                    pass
                value_827 = local_t2p_l24_80c640f929_10
                value_828 = value_827 <= 9
                if value_828:
                    def value_829():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_830 = "Μη έγκυρη τιμή στο "
                        value_831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_830,))
                        value_832 = local_t2p_l22_ac72df1520_6
                        value_833 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_832, "origin", True)
                        value_834 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_833, True)
                        value_835 = ""
                        value_836 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_835,))
                        value_837 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_834, value_836, True)
                        value_838 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_831, value_837, True)
                        raise _Return(value_838)
                    value_829()
                else:
                    pass
                value_839 = local_t2p_l24_80c640f929_10
                value_840 = value_839 <= 10
                if value_840:
                    def value_841():
                        nonlocal local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l22_ac72df1520_6, local_t2p_l24_80c640f929_10
                        value_842 = "Μη έγκυρη είσοδος"
                        value_843 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_842,))
                        raise _Return(value_843)
                    value_841()
                else:
                    pass
            except _Thrown as value_13:
                if value_13.type_key == "_exception_e86f00f00feca7":
                    local_t2p_l78_74f2c69a00_843 = _Cell(value_13.value)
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
        value_845 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_845)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3, local_t2p_l83_8862fa430a_4, local_t2p_l84_b80febd6a6_5, local_t2p_l85_d19e62c43f_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
        local_t2p_l81_ac80d6242e_2 = local_t2p_l81_ac80d6242e_2._value if not local_t2p_l81_ac80d6242e_2._state else local_t2p_l81_ac80d6242e_2.get()
        local_t2p_l82_620cd159b2_3 = local_t2p_l82_620cd159b2_3._value if not local_t2p_l82_620cd159b2_3._state else local_t2p_l82_620cd159b2_3.get()
        local_t2p_l83_8862fa430a_4 = local_t2p_l83_8862fa430a_4._value if not local_t2p_l83_8862fa430a_4._state else local_t2p_l83_8862fa430a_4.get()
        local_t2p_l85_d19e62c43f_6 = local_t2p_l85_d19e62c43f_6._value if not local_t2p_l85_d19e62c43f_6._state else local_t2p_l85_d19e62c43f_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548 = True
    try:
        value_8 = local_t2p_l79_e582939d8a_0
        value_9 = local_t2p_l80_57d75c6e32_1
        value_10 = local_t2p_l81_ac80d6242e_2
        value_11 = local_t2p_l85_d19e62c43f_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l82_620cd159b2_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l83_8862fa430a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l85_d19e62c43f_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn____npm_cache_packages_e149b34141797f1bdf_fa024c4f41(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46513e4430 = False
def fn____npm_cache_packages_e149b34141797f1bdf_46513e4430(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46513e4430"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46513e4430, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46513e4430:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46513e4430 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getSizing", True, True)
        local_t2p_l89_8ab40717a2_4 = value_4
        value_6 = local_t2p_l89_8ab40717a2_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Sizable", False, True)
        local_t2p_l90_7eadb0def4_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FormatDictionary", False, True)
        local_t2p_l91_73f9084c56_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "TypeDictionary", False, True)
        local_t2p_l92_887e886a3b_13 = value_13
        value_15 = local_t2p_l89_8ab40717a2_4
        value_16 = local_t2p_l90_7eadb0def4_9
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_68613a2020(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_68613a2020, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_68613a2020), (state, capture0,))
        value_21 = value_18(value_17)
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getSizing", 1.0, "function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }", True, True, value_21, True)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_15, value_22, True)
        value_24 = local_t2p_l90_7eadb0def4_9
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l93_bae8f70828_25 = value_25
        value_27 = local_t2p_l93_bae8f70828_25
        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l94_457d2acd90_28 = value_28
        value_30 = local_t2p_l94_457d2acd90_28
        value_31 = "χαρακτήρες"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "unit", value_32, True)
        value_34 = local_t2p_l94_457d2acd90_28
        value_35 = "να έχει"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "verb", value_36, True)
        value_38 = local_t2p_l94_457d2acd90_28
        value_39 = value_38
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "string", value_39, True)
        value_41 = local_t2p_l93_bae8f70828_25
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l95_83189293b8_42 = value_42
        value_44 = local_t2p_l95_83189293b8_42
        value_45 = "bytes"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "unit", value_46, True)
        value_48 = local_t2p_l95_83189293b8_42
        value_49 = "να έχει"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "verb", value_50, True)
        value_52 = local_t2p_l95_83189293b8_42
        value_53 = value_52
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "file", value_53, True)
        value_55 = local_t2p_l93_bae8f70828_25
        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l96_15cb31a92e_56 = value_56
        value_58 = local_t2p_l96_15cb31a92e_56
        value_59 = "στοιχεία"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, "unit", value_60, True)
        value_62 = local_t2p_l96_15cb31a92e_56
        value_63 = "να έχει"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_62, "verb", value_64, True)
        value_66 = local_t2p_l96_15cb31a92e_56
        value_67 = value_66
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_55, "array", value_67, True)
        value_69 = local_t2p_l93_bae8f70828_25
        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l97_710aa6b62f_70 = value_70
        value_72 = local_t2p_l97_710aa6b62f_70
        value_73 = "στοιχεία"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "unit", value_74, True)
        value_76 = local_t2p_l97_710aa6b62f_70
        value_77 = "να έχει"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "verb", value_78, True)
        value_80 = local_t2p_l97_710aa6b62f_70
        value_81 = value_80
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "set", value_81, True)
        value_83 = local_t2p_l93_bae8f70828_25
        value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l98_fb80d8a83a_84 = value_84
        value_86 = local_t2p_l98_fb80d8a83a_84
        value_87 = "καταχωρήσεις"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "unit", value_88, True)
        value_90 = local_t2p_l98_fb80d8a83a_84
        value_91 = "να έχει"
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_90, "verb", value_92, True)
        value_94 = local_t2p_l98_fb80d8a83a_84
        value_95 = value_94
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_83, "map", value_95, True)
        value_97 = local_t2p_l93_bae8f70828_25
        value_98 = value_97
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_98, True)
        value_100 = local_t2p_l91_73f9084c56_11
        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l99_92f082e013_101 = value_101
        value_103 = local_t2p_l99_92f082e013_101
        value_104 = "είσοδος"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_103, "regex", value_105, True)
        value_107 = local_t2p_l99_92f082e013_101
        value_108 = "διεύθυνση email"
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
        value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_107, "email", value_109, True)
        value_111 = local_t2p_l99_92f082e013_101
        value_112 = "URL"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_111, "url", value_113, True)
        value_115 = local_t2p_l99_92f082e013_101
        value_116 = "emoji"
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
        value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_115, "emoji", value_117, True)
        value_119 = local_t2p_l99_92f082e013_101
        value_120 = "UUID"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_119, "uuid", value_121, True)
        value_123 = local_t2p_l99_92f082e013_101
        value_124 = "UUIDv4"
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_123, "uuidv4", value_125, True)
        value_127 = local_t2p_l99_92f082e013_101
        value_128 = "UUIDv6"
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_127, "uuidv6", value_129, True)
        value_131 = local_t2p_l99_92f082e013_101
        value_132 = "nanoid"
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "nanoid", value_133, True)
        value_135 = local_t2p_l99_92f082e013_101
        value_136 = "GUID"
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_135, "guid", value_137, True)
        value_139 = local_t2p_l99_92f082e013_101
        value_140 = "cuid"
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
        value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_139, "cuid", value_141, True)
        value_143 = local_t2p_l99_92f082e013_101
        value_144 = "cuid2"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, "cuid2", value_145, True)
        value_147 = local_t2p_l99_92f082e013_101
        value_148 = "ULID"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_147, "ulid", value_149, True)
        value_151 = local_t2p_l99_92f082e013_101
        value_152 = "XID"
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
        value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "xid", value_153, True)
        value_155 = local_t2p_l99_92f082e013_101
        value_156 = "KSUID"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "ksuid", value_157, True)
        value_159 = local_t2p_l99_92f082e013_101
        value_160 = "ISO ημερομηνία και ώρα"
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
        value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "datetime", value_161, True)
        value_163 = local_t2p_l99_92f082e013_101
        value_164 = "ISO ημερομηνία"
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
        value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_163, "date", value_165, True)
        value_167 = local_t2p_l99_92f082e013_101
        value_168 = "ISO ώρα"
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
        value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_167, "time", value_169, True)
        value_171 = local_t2p_l99_92f082e013_101
        value_172 = "ISO διάρκεια"
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
        value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_171, "duration", value_173, True)
        value_175 = local_t2p_l99_92f082e013_101
        value_176 = "διεύθυνση IPv4"
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
        value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_175, "ipv4", value_177, True)
        value_179 = local_t2p_l99_92f082e013_101
        value_180 = "διεύθυνση IPv6"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "ipv6", value_181, True)
        value_183 = local_t2p_l99_92f082e013_101
        value_184 = "διεύθυνση MAC"
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
        value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_183, "mac", value_185, True)
        value_187 = local_t2p_l99_92f082e013_101
        value_188 = "εύρος IPv4"
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
        value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_187, "cidrv4", value_189, True)
        value_191 = local_t2p_l99_92f082e013_101
        value_192 = "εύρος IPv6"
        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
        value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_191, "cidrv6", value_193, True)
        value_195 = local_t2p_l99_92f082e013_101
        value_196 = "συμβολοσειρά κωδικοποιημένη σε base64"
        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
        value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_195, "base64", value_197, True)
        value_199 = local_t2p_l99_92f082e013_101
        value_200 = "συμβολοσειρά κωδικοποιημένη σε base64url"
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
        value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_199, "base64url", value_201, True)
        value_203 = local_t2p_l99_92f082e013_101
        value_204 = "συμβολοσειρά JSON"
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
        value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_203, "json_string", value_205, True)
        value_207 = local_t2p_l99_92f082e013_101
        value_208 = "αριθμός E.164"
        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
        value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_207, "e164", value_209, True)
        value_211 = local_t2p_l99_92f082e013_101
        value_212 = "αριθμός πιστωτικής κάρτας"
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
        value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_211, "credit_card", value_213, True)
        value_215 = local_t2p_l99_92f082e013_101
        value_216 = "κωδικός νομίσματος"
        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
        value_218 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_215, "currency_code", value_217, True)
        value_219 = local_t2p_l99_92f082e013_101
        value_220 = "IBAN"
        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
        value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_219, "iban", value_221, True)
        value_223 = local_t2p_l99_92f082e013_101
        value_224 = "JWT"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_223, "jwt", value_225, True)
        value_227 = local_t2p_l99_92f082e013_101
        value_228 = "είσοδος"
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_227, "template_literal", value_229, True)
        value_231 = local_t2p_l99_92f082e013_101
        value_232 = value_231
        value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_232, True)
        value_234 = local_t2p_l92_887e886a3b_13
        value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l100_b145b592de_235 = value_235
        value_237 = local_t2p_l100_b145b592de_235
        value_238 = "NaN"
        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
        value_240 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_237, "nan", value_239, True)
        value_241 = local_t2p_l100_b145b592de_235
        value_242 = value_241
        value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_234, value_242, True)
        value_244 = local_t2p_l89_8ab40717a2_4
        value_245 = _Cell(value_244)
        value_246 = local_t2p_l91_73f9084c56_11
        value_247 = _Cell(value_246)
        value_248 = local_t2p_l92_887e886a3b_13
        value_249 = _Cell(value_248)
        def value_250(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_251 = capture0._value if not capture0._state else capture0.get()
                value_252 = _Cell(value_251)
                value_253 = capture1._value if not capture1._state else capture1.get()
                value_254 = _Cell(value_253)
                value_255 = capture2._value if not capture2._state else capture2.get()
                value_256 = _Cell(value_255)
                return value_250(value_252, value_254, value_256)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d6ddfc1548), (state, capture0, capture1, capture2,))
        value_257 = value_250(value_245, value_247, value_249)
        value_258 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (typeof issue.expected === \"string\" && /^[A-Z]/.test(issue.expected)) {\n                    return `Μη έγκυρη είσοδος: αναμενόταν instanceof ${issue.expected}, λήφθηκε ${received}`;\n                }\n                return `Μη έγκυρη είσοδος: αναμενόταν ${expected}, λήφθηκε ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Μη έγκυρη είσοδος: αναμενόταν ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Μη έγκυρη επιλογή: αναμενόταν ένα από ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Πολύ μεγάλο: αναμενόταν ${issue.origin ?? \"τιμή\"} να έχει ${adj}${issue.maximum.toString()} ${sizing.unit ?? \"στοιχεία\"}`;\n                return `Πολύ μεγάλο: αναμενόταν ${issue.origin ?? \"τιμή\"} να είναι ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Πολύ μικρό: αναμενόταν ${issue.origin} να έχει ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `Πολύ μικρό: αναμενόταν ${issue.origin} να είναι ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να ξεκινά με \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να τελειώνει με \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να περιέχει \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Μη έγκυρη συμβολοσειρά: πρέπει να ταιριάζει με το μοτίβο ${_issue.pattern}`;\n                return `Μη έγκυρο: ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Μη έγκυρος αριθμός: πρέπει να είναι πολλαπλάσιο του ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Άγνωστ${issue.keys.length > 1 ? \"α\" : \"ο\"} κλειδ${issue.keys.length > 1 ? \"ιά\" : \"ί\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Μη έγκυρο κλειδί στο ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Μη έγκυρη είσοδος\";\n            case \"invalid_element\":\n                return `Μη έγκυρη τιμή στο ${issue.origin}`;\n            default:\n                return `Μη έγκυρη είσοδος`;\n        }\n    }", False, True, value_257, True)
        return value_258
        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_259
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_c053e50ad6(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c053e50ad6"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
    try:
        value_5 = local_t2p_l104_7e36effbcb_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l101_11840e347f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l102_cfdbf1cea5_1
        value_10 = _Cell(value_9)
        value_11 = fn____npm_cache_packages_e149b34141797f1bdf_46513e4430(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_81dd1dbc49 = False
def fn____npm_cache_packages_e149b34141797f1bdf_81dd1dbc49(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_81dd1dbc49"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_81dd1dbc49, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_81dd1dbc49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_81dd1dbc49 = True
    try:
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l109_9cb708f1bd_5 = value_5
        value_7 = local_t2p_l109_9cb708f1bd_5
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_d862c51a29
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "error", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _Vector([], 0)
        local_t2p_l110_ea352cdc7a_11 = _Cell(value_11)
        value_13 = local_t2p_l110_ea352cdc7a_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_14, "error", True, True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "localeError", value_15, True)
        value_17 = local_t2p_l109_9cb708f1bd_5
        value_18 = value_17
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_3869709ae0(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3869709ae0"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
        local_t2p_l113_2af19f2002_2 = local_t2p_l113_2af19f2002_2._value if not local_t2p_l113_2af19f2002_2._state else local_t2p_l113_2af19f2002_2.get()
        local_t2p_l114_c1b047f1d0_3 = local_t2p_l114_c1b047f1d0_3._value if not local_t2p_l114_c1b047f1d0_3._state else local_t2p_l114_c1b047f1d0_3.get()
    try:
        value_5 = local_t2p_l114_c1b047f1d0_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l111_90fcc95819_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l112_d2555c70f0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l113_2af19f2002_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_81dd1dbc49(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_f55761b2f2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f55761b2f2"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_1649fd9a0f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1649fd9a0f"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_07ce733ae4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24ba713285 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24ba713285(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24ba713285"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24ba713285, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24ba713285:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24ba713285 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2648cd54e5), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6b34b54502), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_65ce96714b), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_26360dcc4c(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_26360dcc4c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_26360dcc4c), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_89e5b6d037 = False
def fn____npm_cache_packages_e149b34141797f1bdf_89e5b6d037(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_89e5b6d037"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_89e5b6d037, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_89e5b6d037:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_89e5b6d037 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5533f71aef = False
def fn____npm_cache_packages_e149b34141797f1bdf_5533f71aef(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5533f71aef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5533f71aef, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5533f71aef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5533f71aef = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_3869709ae0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3869709ae0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3869709ae0), (state, ))
        value_2 = value_1()
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "default", 0.0, "function () {\n    return {\n        localeError: error(),\n    };\n}", True, True, value_2, True)
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, "default", value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae16f4441 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ae16f4441(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ae16f4441"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae16f4441, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae16f4441:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae16f4441 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_a6ce5f43d4(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a6ce5f43d4"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_24ba713285(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
