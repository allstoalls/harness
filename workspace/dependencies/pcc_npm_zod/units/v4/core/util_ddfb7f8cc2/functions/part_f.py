# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, local_t2p_l420_2323411c5e_3, local_t2p_l421_8683cd7679_4, local_t2p_l422_e0d8907585_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2"
    if not _by_value:
        local_t2p_l420_2323411c5e_3 = local_t2p_l420_2323411c5e_3._value if not local_t2p_l420_2323411c5e_3._state else local_t2p_l420_2323411c5e_3.get()
        local_t2p_l421_8683cd7679_4 = local_t2p_l421_8683cd7679_4._value if not local_t2p_l421_8683cd7679_4._state else local_t2p_l421_8683cd7679_4.get()
        local_t2p_l422_e0d8907585_5 = local_t2p_l422_e0d8907585_5._value if not local_t2p_l422_e0d8907585_5._state else local_t2p_l422_e0d8907585_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2, unit_4d89f1d7a209, unit_73e301235121, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cl", False, True)
        local_t2p_l423_fc274b76e1_7 = value_7
        value_9 = local_t2p_l423_fc274b76e1_7
        value_10 = local_t2p_l420_2323411c5e_3
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_zod", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "constr", True)
        value_13 = local_t2p_l421_8683cd7679_4
        local_t2p_l424_7b20a309d4_13 = value_13
        value_15 = local_t2p_l424_7b20a309d4_13
        value_16 = value_15.tag
        value_17 = value_16 == 0
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l424_7b20a309d4_13
            value_20 = value_19.tag
            value_21 = value_20 == 1
            value_18 = value_21
        if value_18:
            value_23 = local_t2p_l420_2323411c5e_3
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "_zod", True)
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "def", True)
            value_22 = value_25
        else:
            value_26 = local_t2p_l424_7b20a309d4_13
            value_22 = value_26
        value_27 = value_22
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l425_ecf64a3b95_29 = _Cell(value_29)
        value_31 = local_t2p_l425_ecf64a3b95_29
        value_32 = value_31
        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_12, value_32, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_33, True)
        value_35 = local_t2p_l421_8683cd7679_4
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        value_37 = not (value_36)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        local_t2p_l426_7af04a8f4d_39 = value_39
        value_41 = local_t2p_l426_7af04a8f4d_39
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_44 = local_t2p_l426_7af04a8f4d_39
            value_43 = value_44
        else:
            value_45 = local_t2p_l422_e0d8907585_5
            local_t2p_l427_7597dba74e_45 = value_45
            value_47 = local_t2p_l427_7597dba74e_45
            value_48 = value_47.tag
            value_49 = value_48 == 0
            value_50 = value_49
            if not value_49:
                value_51 = local_t2p_l427_7597dba74e_45
                value_52 = value_51.tag
                value_53 = value_52 == 1
                value_50 = value_53
            if value_50:
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_54 = value_55
            else:
                value_56 = local_t2p_l427_7597dba74e_45
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "parent", True)
                value_54 = value_57
            value_58 = value_54
            value_43 = value_58
        value_59 = value_43
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_61 = local_t2p_l423_fc274b76e1_7
            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
            value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "_zod", True)
            local_t2p_l428_bb839307d8_63 = value_63
            value_65 = "parent"
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            local_t2p_l429_566fb868c4_66 = value_66
            value_68 = local_t2p_l420_2323411c5e_3
            local_t2p_l430_688a88d892_68 = value_68
            value_70 = local_t2p_l428_bb839307d8_63
            value_71 = local_t2p_l429_566fb868c4_66
            value_72 = local_t2p_l430_688a88d892_68
            value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_70, value_71, value_72, True, True)
            value_74 = local_t2p_l430_688a88d892_68
            value_75 = value_74
            value_76 = value_75
        else:
            pass
        value_77 = local_t2p_l423_fc274b76e1_7
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        return value_78
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_79
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d = False
def fn____npm_cache_packages_e149b34141797f1bdf_16931e639d(state, local_t2p_l1012_d9641f60b9_0, local_t2p_l1013_78f7c393d1_1, local_t2p_l1014_c613cca9a6_2, local_t2p_l1015_0e45ce844a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_16931e639d"
    if not _by_value:
        local_t2p_l1015_0e45ce844a_3 = local_t2p_l1015_0e45ce844a_3._value if not local_t2p_l1015_0e45ce844a_3._state else local_t2p_l1015_0e45ce844a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cleanHex", False, True)
        local_t2p_l1016_c31e294762_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "bytes", False, True)
        local_t2p_l1017_9476119c8e_7 = value_7
        value_9 = local_t2p_l1016_c31e294762_5
        value_10 = local_t2p_l1015_0e45ce844a_3
        local_t2p_l1018_14cb2ba68c_10 = value_10
        value_12 = local_t2p_l1018_14cb2ba68c_10
        value_13 = "replace"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l1019_ac9ed1027f_15 = value_15
        value_17 = local_t2p_l1018_14cb2ba68c_10
        value_18 = local_t2p_l1019_ac9ed1027f_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l1020_1030a3f7bd_19 = value_19
        value_21 = local_t2p_l1020_1030a3f7bd_19
        value_22 = local_t2p_l1018_14cb2ba68c_10
        value_23 = local_t2p_l1019_ac9ed1027f_15
        value_24 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^0x/", True)
        value_25 = _Cell(value_24)
        value_26 = ""
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_25, value_28], 2)
        local_t2p_l1021_4bcb4f8976_29 = _Cell(value_29)
        value_31 = local_t2p_l1021_4bcb4f8976_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_32, True)
        value_34 = value_33
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_34, True)
        value_36 = local_t2p_l1016_c31e294762_5
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "length", True)
        value_39 = 2.0
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, value_38, value_40, True)
        value_42 = 0.0
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_41, value_43, True)
        value_45 = not (value_44)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_50 = "Invalid hex string length"
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_52], 1)
            local_t2p_l1022_a0269abee9_53 = _Cell(value_53)
            value_55 = local_t2p_l1022_a0269abee9_53
            value_56 = value_55
            value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_49, value_56, True)
            raise _Thrown("_exception_e18b50ad06c684", value_57, True)
        else:
            pass
        value_58 = local_t2p_l1017_9476119c8e_7
        value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        value_60 = local_t2p_l1016_c31e294762_5
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "length", True)
        value_63 = 2.0
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
        value_65 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_62, value_64, True)
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_66], 1)
        local_t2p_l1023_c295018892_67 = _Cell(value_67)
        value_69 = local_t2p_l1023_c295018892_67
        value_70 = value_69
        value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_59, value_70, True)
        value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_71, True)
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1024_b77f686448_73 = _Cell(value_73)
        value_75 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
        value_76 = 0.0
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_76,))
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_77, True)
        value_79 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_79, True)
        local_t2p_l1024_b77f686448_73._value = value_80
        local_t2p_l1024_b77f686448_73._state = 0
        while True:
            value_81 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
            value_83 = local_t2p_l1016_c31e294762_5
            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "length", True)
            value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_82, value_85, "Lt", True)
            value_87 = value_86
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
            value_90 = value_89
            if not value_90:
                break
            try:
                value_91 = local_t2p_l1017_9476119c8e_7
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
                local_t2p_l1025_d9659c70bd_92 = value_92
                value_94 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
                value_96 = 2.0
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_96,))
                value_98 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_95, value_97, True)
                local_t2p_l1026_e9986fd524_98 = value_98
                def value_100():
                    nonlocal local_t2p_l1015_0e45ce844a_3
                    value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                    local_t2p_l1027_13f322c0dc_101 = value_101
                    value_103 = local_t2p_l1027_13f322c0dc_101
                    value_104 = "parseInt"
                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                    value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_103, value_105, True)
                    local_t2p_l1028_479a90378c_106 = value_106
                    value_108 = local_t2p_l1027_13f322c0dc_101
                    value_109 = local_t2p_l1028_479a90378c_106
                    value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_108, value_109, True)
                    local_t2p_l1029_2426763fb3_110 = value_110
                    value_112 = local_t2p_l1029_2426763fb3_110
                    value_113 = local_t2p_l1027_13f322c0dc_101
                    value_114 = local_t2p_l1028_479a90378c_106
                    value_115 = local_t2p_l1016_c31e294762_5
                    value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
                    local_t2p_l1030_27ce635381_116 = value_116
                    value_118 = local_t2p_l1030_27ce635381_116
                    value_119 = "slice"
                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                    value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_118, value_120, True)
                    local_t2p_l1031_6529ea265b_121 = value_121
                    value_123 = local_t2p_l1030_27ce635381_116
                    value_124 = local_t2p_l1031_6529ea265b_121
                    value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_123, value_124, True)
                    local_t2p_l1032_ef2c76b35d_125 = value_125
                    value_127 = local_t2p_l1032_ef2c76b35d_125
                    value_128 = local_t2p_l1030_27ce635381_116
                    value_129 = local_t2p_l1031_6529ea265b_121
                    value_130 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
                    value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
                    value_132 = _Cell(value_131)
                    value_133 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
                    value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
                    value_135 = 2.0
                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
                    value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_134, value_136, True)
                    value_138 = _Cell(value_137)
                    value_139 = _Vector([value_132, value_138], 2)
                    local_t2p_l1033_2226c52d3e_139 = _Cell(value_139)
                    value_141 = local_t2p_l1033_2226c52d3e_139
                    value_142 = value_141
                    value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_128, value_129, value_142, True)
                    value_144 = value_143
                    value_145 = _Cell(value_144)
                    value_146 = 16.0
                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                    value_148 = _Cell(value_147)
                    value_149 = _Vector([value_145, value_148], 2)
                    local_t2p_l1034_89709077ed_149 = _Cell(value_149)
                    value_151 = local_t2p_l1034_89709077ed_149
                    value_152 = value_151
                    value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_112, value_113, value_114, value_152, True)
                    value_154 = value_153
                    local_t2p_l1035_96afe2a29e_154 = value_154
                    value_156 = local_t2p_l1025_d9659c70bd_92
                    value_157 = local_t2p_l1026_e9986fd524_98
                    value_158 = local_t2p_l1035_96afe2a29e_154
                    value_159 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_156, value_157, value_158, True, True)
                    value_160 = local_t2p_l1035_96afe2a29e_154
                    value_161 = value_160
                    return value_161
                value_162 = value_100()
                value_163 = value_162
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_164 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
                value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_164, True)
                local_t2p_l1024_b77f686448_73._value = value_165
                local_t2p_l1024_b77f686448_73._state = 0
                def value_166():
                    nonlocal local_t2p_l1015_0e45ce844a_3
                    value_167 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
                    value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_167, "i", True)
                    local_t2p_l1036_fc230e2556_168 = value_168
                    value_170 = local_t2p_l1036_fc230e2556_168
                    value_171 = 2.0
                    value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_171,))
                    value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_170, value_172, True)
                    local_t2p_l1037_810c09e7d3_173 = value_173
                    value_175 = local_t2p_l1024_b77f686448_73._value if not local_t2p_l1024_b77f686448_73._state else local_t2p_l1024_b77f686448_73.get()
                    value_176 = local_t2p_l1037_810c09e7d3_173
                    value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_175, value_176, True)
                    value_178 = local_t2p_l1037_810c09e7d3_173
                    value_179 = value_178
                    value_180 = value_179
                    return value_180
                value_181 = value_166()
                value_182 = value_181
            except _Continue:
                continue
            except _Break:
                break
        value_183 = local_t2p_l1017_9476119c8e_7
        value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183, True)
        raise _Return(value_184)
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_185)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc, unit_232313f05355, unit_27fa1200fdb8, unit_377699ecef4b, unit_4d89f1d7a209, unit_51fda80c043a, unit_62b9d80a1bba, unit_73e301235121, unit_7b3fe7ddb961, unit_8fb20d2375d2, unit_961bc577af81, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_a6ebd21cccb4, unit_a87369164ae0, unit_ac2a4879f67a, unit_ad57b99a2732, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_eff2fff6b687, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64bb8b1048
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Cached", False, True)
        local_t2p_l1170_35fe6f9258_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l1171_ea6239606a_4 = value_4
        value_6 = local_t2p_l1170_35fe6f9258_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l1171_ea6239606a_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Cached", value_11, value_12, True)
        local_t2p_l1172_1d2f792765_13 = value_13
        value_15 = local_t2p_l1172_1d2f792765_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l1173_1088a66643_16 = value_16
        value_18 = local_t2p_l1173_1088a66643_16
        value_19 = local_t2p_l1170_35fe6f9258_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_9939512faf(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_9939512faf, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_9939512faf), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_18, "value", value_25, value_26, False, True)
        value_28 = local_t2p_l1170_35fe6f9258_2
        value_29 = local_t2p_l1172_1d2f792765_13
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_29, True)
        value_31 = local_t2p_l1172_1d2f792765_13
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_32, True)
        value_34 = state.global____npm_cache_packages_e149b34141797f1bdf_d251c82728
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_37 = "evaluating"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l1174_300cd6e339_40 = _Cell(value_40)
        value_42 = local_t2p_l1174_300cd6e339_40
        value_43 = value_42
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_35, value_36, value_43, "Symbol", True, True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_44, True)
        value_46 = state.global____npm_cache_packages_e149b34141797f1bdf_8513f2387f
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_48 = "captureStackTrace"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_47, value_49, True)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
        if value_53:
            value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "captureStackTrace", True)
            value_54 = value_56
        else:
            def value_57():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_289392b10f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_57()
                return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_289392b10f, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_289392b10f), (state, ))
            value_58 = value_57()
            value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "(..._args) => { }", False, True, value_58, True)
            value_54 = value_59
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_54, True)
        value_61 = state.global____npm_cache_packages_e149b34141797f1bdf_299fd24ed0
        value_61 = value_61._value if not value_61._state else value_61.get()
        def value_62():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_62()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a), (state, ))
        value_63 = value_62()
        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:1449", "cached", 1.0, "function cached(getter) {\n    return new Cached(getter);\n}", True, True, value_63, True)
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_66():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_66()
            return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1), (state, ))
        value_67 = value_66()
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n    // Skip the probe under `jitless`: strict CSPs report the caught `new Function` as a `securitypolicyviolation` even though the throw is swallowed.\n    if (globalConfig.jitless) {\n        return false;\n    }\n    // @ts-ignore\n    if (typeof navigator !== \"undefined\" && navigator?.userAgent?.includes(\"Cloudflare\")) {\n        return false;\n    }\n    try {\n        const F = Function;\n        new F(\"\");\n        return true;\n    }\n    catch (_) {\n        return false;\n    }\n}", False, True, value_67, True)
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_69], 1)
        local_t2p_l1175_28e549dce9_70 = _Cell(value_70)
        value_72 = local_t2p_l1175_28e549dce9_70
        value_73 = value_72
        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_64, value_65, value_73, "cached", True, True)
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_74, True)
        value_76 = state.global____npm_cache_packages_e149b34141797f1bdf_e163909798
        value_76 = value_76._value if not value_76._state else value_76.get()
        def value_77():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_48239309cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_77()
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_48239309cc, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_48239309cc), (state, ))
        value_78 = value_77()
        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getParsedType", 1.0, "(data) => {\n    const t = typeof data;\n    switch (t) {\n        case \"undefined\":\n            return \"undefined\";\n        case \"string\":\n            return \"string\";\n        case \"number\":\n            return Number.isNaN(data) ? \"nan\" : \"number\";\n        case \"boolean\":\n            return \"boolean\";\n        case \"function\":\n            return \"function\";\n        case \"bigint\":\n            return \"bigint\";\n        case \"symbol\":\n            return \"symbol\";\n        case \"object\":\n            if (Array.isArray(data)) {\n                return \"array\";\n            }\n            if (data === null) {\n                return \"null\";\n            }\n            if (data.then && typeof data.then === \"function\" && data.catch && typeof data.catch === \"function\") {\n                return \"promise\";\n            }\n            if (typeof Map !== \"undefined\" && data instanceof Map) {\n                return \"map\";\n            }\n            if (typeof Set !== \"undefined\" && data instanceof Set) {\n                return \"set\";\n            }\n            if (typeof Date !== \"undefined\" && data instanceof Date) {\n                return \"date\";\n            }\n            // @ts-ignore\n            if (typeof File !== \"undefined\" && data instanceof File) {\n                return \"file\";\n            }\n            return \"object\";\n        default:\n            throw new Error(`Unknown data type: ${t}`);\n    }\n}", False, True, value_78, True)
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_79, True)
        value_81 = state.global____npm_cache_packages_e149b34141797f1bdf_14e47328c1
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_83 = "string"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = _Cell(value_84)
        value_86 = "number"
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
        value_88 = _Cell(value_87)
        value_89 = "symbol"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = _Cell(value_90)
        value_92 = _Vector([value_85, value_88, value_91], 3)
        local_t2p_l1176_0132ea759c_92 = _Cell(value_92)
        value_94 = local_t2p_l1176_0132ea759c_92
        value_95 = value_94
        value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_95, True)
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_97], 1)
        local_t2p_l1177_430b8f22ad_98 = _Cell(value_98)
        value_100 = local_t2p_l1177_430b8f22ad_98
        value_101 = value_100
        value_102 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_82, value_101, True)
        value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_102, True)
        value_104 = state.global____npm_cache_packages_e149b34141797f1bdf_8dd50283d5
        value_104 = value_104._value if not value_104._state else value_104.get()
        value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_106 = "string"
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = _Cell(value_107)
        value_109 = "number"
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
        value_111 = _Cell(value_110)
        value_112 = "bigint"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = _Cell(value_113)
        value_115 = "boolean"
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = _Cell(value_116)
        value_118 = "symbol"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        value_120 = _Cell(value_119)
        value_121 = "undefined"
        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
        value_123 = _Cell(value_122)
        value_124 = _Vector([value_108, value_111, value_114, value_117, value_120, value_123], 6)
        local_t2p_l1178_c094519707_124 = _Cell(value_124)
        value_126 = local_t2p_l1178_c094519707_124
        value_127 = value_126
        value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_127, True)
        value_129 = _Cell(value_128)
        value_130 = _Vector([value_129], 1)
        local_t2p_l1179_e093c216ba_130 = _Cell(value_130)
        value_132 = local_t2p_l1179_e093c216ba_130
        value_133 = value_132
        value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_105, value_133, True)
        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_134, True)
        value_136 = state.global____npm_cache_packages_e149b34141797f1bdf_c386d22ab9
        value_136 = value_136._value if not value_136._state else value_136.get()
        def value_137():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_0116134e03(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_137()
            return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_0116134e03, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_0116134e03), (state, ))
        value_138 = value_137()
        value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => ({\n    safeint: [Number.MIN_SAFE_INTEGER, Number.MAX_SAFE_INTEGER],\n    int32: [-2147483648, 2147483647],\n    uint32: [0, 4294967295],\n    float32: [-3.4028234663852886e38, 3.4028234663852886e38],\n    float64: [-Number.MAX_VALUE, Number.MAX_VALUE],\n})", False, True, value_138, True)
        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_141 = _Vector([], 0)
        local_t2p_l1180_69ee3a64e9_141 = _Cell(value_141)
        value_143 = local_t2p_l1180_69ee3a64e9_141
        value_144 = value_143
        value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_139, value_140, value_144, "", False, True)
        value_146 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_145, True)
        value_147 = state.global____npm_cache_packages_e149b34141797f1bdf_01d8bf9ed3
        value_147 = value_147._value if not value_147._state else value_147.get()
        value_148 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1181_a60fc97425_148 = value_148
        value_150 = local_t2p_l1181_a60fc97425_148
        value_151 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "BigInt", True, True)
        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_153 = "-9223372036854775808"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = _Cell(value_154)
        value_156 = _Vector([value_155], 1)
        local_t2p_l1182_251035fd7c_156 = _Cell(value_156)
        value_158 = local_t2p_l1182_251035fd7c_156
        value_159 = value_158
        value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_151, value_152, value_159, "BigInt", True, True)
        value_161 = _Cell(value_160)
        value_162 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "BigInt", True, True)
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_164 = "9223372036854775807"
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
        value_166 = _Cell(value_165)
        value_167 = _Vector([value_166], 1)
        local_t2p_l1183_8fe28f77ba_167 = _Cell(value_167)
        value_169 = local_t2p_l1183_8fe28f77ba_167
        value_170 = value_169
        value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_162, value_163, value_170, "BigInt", True, True)
        value_172 = _Cell(value_171)
        value_173 = _Vector([value_161, value_172], 2)
        local_t2p_l1184_b10d0301a2_173 = _Cell(value_173)
        value_175 = local_t2p_l1184_b10d0301a2_173
        value_176 = value_175
        value_177 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_176, True)
        value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_150, "int64", value_177, True)
        value_179 = local_t2p_l1181_a60fc97425_148
        value_180 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "BigInt", True, True)
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_182 = 0.0
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_182,))
        value_184 = _Cell(value_183)
        value_185 = _Vector([value_184], 1)
        local_t2p_l1185_7b73861719_185 = _Cell(value_185)
        value_187 = local_t2p_l1185_7b73861719_185
        value_188 = value_187
        value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_180, value_181, value_188, "BigInt", True, True)
        value_190 = _Cell(value_189)
        value_191 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "BigInt", True, True)
        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_193 = "18446744073709551615"
        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
        value_195 = _Cell(value_194)
        value_196 = _Vector([value_195], 1)
        local_t2p_l1186_950a6d2e5f_196 = _Cell(value_196)
        value_198 = local_t2p_l1186_950a6d2e5f_196
        value_199 = value_198
        value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_191, value_192, value_199, "BigInt", True, True)
        value_201 = _Cell(value_200)
        value_202 = _Vector([value_190, value_201], 2)
        local_t2p_l1187_2a81d63ded_202 = _Cell(value_202)
        value_204 = local_t2p_l1187_2a81d63ded_202
        value_205 = value_204
        value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_205, True)
        value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "uint64", value_206, True)
        value_208 = local_t2p_l1181_a60fc97425_148
        value_209 = value_208
        value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_209, True)
        value_211 = state.global____npm_cache_packages_e149b34141797f1bdf_f4f8b55836
        value_211 = value_211._value if not value_211._state else value_211.get()
        value_212 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/[\\uD800-\\uDBFF]/", True)
        value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_211, value_212, True)
        value_214 = state.global____npm_cache_packages_e149b34141797f1bdf_0e9ae3bef3
        value_214 = value_214._value if not value_214._state else value_214.get()
        value_215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Class", False, True)
        local_t2p_l1188_6e0034f751_215 = value_215
        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l1189_3bb59b895a_217 = value_217
        value_219 = local_t2p_l1188_6e0034f751_215
        value_220 = _Cell(value_219)
        def value_221(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_38165026b8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_222 = capture0._value if not capture0._state else capture0.get()
                value_223 = _Cell(value_222)
                return value_221(value_223)
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_38165026b8, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_38165026b8), (state, capture0,))
        value_224 = value_221(value_220)
        value_225 = local_t2p_l1189_3bb59b895a_217
        value_226 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Class", value_224, value_225, True)
        local_t2p_l1190_7168b3a1f4_226 = value_226
        value_228 = local_t2p_l1190_7168b3a1f4_226
        value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_228, "prototype", True)
        local_t2p_l1191_f17017950f_229 = value_229
        value_231 = local_t2p_l1188_6e0034f751_215
        value_232 = local_t2p_l1190_7168b3a1f4_226
        value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_231, value_232, True)
        value_234 = local_t2p_l1190_7168b3a1f4_226
        value_235 = value_234
        value_236 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_214, value_235, True)
        value_237 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf
        value_237 = value_237._value if not value_237._state else value_237.get()
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_237, value_238, True)
        value_240 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509
        value_240 = value_240._value if not value_240._state else value_240.get()
        value_241 = False
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_241,))
        value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_240, value_242, True)
        value_244 = state.global____npm_cache_packages_e149b34141797f1bdf_8ac071e138
        value_244 = value_244._value if not value_244._state else value_244.get()
        value_245 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1192_c7aab0fa79_245 = value_245
        value_247 = local_t2p_l1192_c7aab0fa79_245
        value_248 = True
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_248,))
        value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_247, "configurable", value_249, True)
        value_251 = local_t2p_l1192_c7aab0fa79_245
        def value_252():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_252()
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17), (state, ))
        value_253 = value_252()
        value_254 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n        broke = true;\n        return undefined;\n    }", False, True, value_253, True)
        value_255 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_251, "get", value_254, True)
        value_256 = local_t2p_l1192_c7aab0fa79_245
        value_257 = value_256
        value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_244, value_257, True)
        value_259 = state.global____npm_cache_packages_e149b34141797f1bdf_def400f395
        value_259 = value_259._value if not value_259._state else value_259.get()
        value_260 = "~constantCatch"
        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
        value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_259, value_261, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6(state, local_t2p_l1256_db7b8302ba_0, local_t2p_l1257_e4bec27cc2_1, local_t2p_l1258_ee2b8dadb8_2, local_t2p_l1259_a8d27df13c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6"
    if not _by_value:
        local_t2p_l1256_db7b8302ba_0 = local_t2p_l1256_db7b8302ba_0._value if not local_t2p_l1256_db7b8302ba_0._state else local_t2p_l1256_db7b8302ba_0.get()
        local_t2p_l1257_e4bec27cc2_1 = local_t2p_l1257_e4bec27cc2_1._value if not local_t2p_l1257_e4bec27cc2_1._state else local_t2p_l1257_e4bec27cc2_1.get()
        local_t2p_l1259_a8d27df13c_3 = local_t2p_l1259_a8d27df13c_3._value if not local_t2p_l1259_a8d27df13c_3._state else local_t2p_l1259_a8d27df13c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6 = True
    try:
        value_5 = local_t2p_l1257_e4bec27cc2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1259_a8d27df13c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1256_db7b8302ba_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1259_a8d27df13c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9(state, local_t2p_l1282_a3c76ab328_0, local_t2p_l1283_c52587626a_1, local_t2p_l1284_8eb395771a_2, local_t2p_l1285_349f76df3f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9"
    if not _by_value:
        local_t2p_l1283_c52587626a_1 = local_t2p_l1283_c52587626a_1._value if not local_t2p_l1283_c52587626a_1._state else local_t2p_l1283_c52587626a_1.get()
        local_t2p_l1284_8eb395771a_2 = local_t2p_l1284_8eb395771a_2._value if not local_t2p_l1284_8eb395771a_2._state else local_t2p_l1284_8eb395771a_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9 = True
    try:
        value_5 = local_t2p_l1283_c52587626a_1
        local_t2p_l1286_6858a65314_5 = value_5
        value_7 = "_getter"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l1287_6c91ae2312_8 = value_8
        value_10 = local_t2p_l1284_8eb395771a_2
        local_t2p_l1288_bb17b16ab2_10 = value_10
        value_12 = local_t2p_l1286_6858a65314_5
        value_13 = local_t2p_l1287_6c91ae2312_8
        value_14 = local_t2p_l1288_bb17b16ab2_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l1288_bb17b16ab2_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l1283_c52587626a_1
        local_t2p_l1289_4acf7b4858_19 = value_19
        value_21 = "_value"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        local_t2p_l1290_1f4f246d68_22 = value_22
        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l1291_6c83bfb5c3_24 = value_24
        value_26 = local_t2p_l1289_4acf7b4858_19
        value_27 = local_t2p_l1290_1f4f246d68_22
        value_28 = local_t2p_l1291_6c83bfb5c3_24
        value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
        value_30 = local_t2p_l1291_6c83bfb5c3_24
        value_31 = value_30
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8(state, local_t2p_l1375_ec670c2adc_0, local_t2p_l1376_1843ceeb01_1, local_t2p_l1377_36a11e78b3_2, local_t2p_l1378_074fdf6454_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8"
    if not _by_value:
        local_t2p_l1375_ec670c2adc_0 = local_t2p_l1375_ec670c2adc_0._value if not local_t2p_l1375_ec670c2adc_0._state else local_t2p_l1375_ec670c2adc_0.get()
        local_t2p_l1376_1843ceeb01_1 = local_t2p_l1376_1843ceeb01_1._value if not local_t2p_l1376_1843ceeb01_1._state else local_t2p_l1376_1843ceeb01_1.get()
        local_t2p_l1378_074fdf6454_3 = local_t2p_l1378_074fdf6454_3._value if not local_t2p_l1378_074fdf6454_3._state else local_t2p_l1378_074fdf6454_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8, unit_4412a4f85fff, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8 = True
    try:
        value_5 = local_t2p_l1376_1843ceeb01_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1378_074fdf6454_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1375_ec670c2adc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1378_074fdf6454_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1378_074fdf6454_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1378_074fdf6454_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b = False
def fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b(state, local_t2p_l1404_188807efad_0, local_t2p_l1405_b7bec9590d_1, local_t2p_l1406_76b3f97177_2, local_t2p_l1407_8ae3dcc2cb_3, local_t2p_l1408_9f7670c680_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b"
    if not _by_value:
        local_t2p_l1404_188807efad_0 = local_t2p_l1404_188807efad_0._value if not local_t2p_l1404_188807efad_0._state else local_t2p_l1404_188807efad_0.get()
        local_t2p_l1408_9f7670c680_4 = local_t2p_l1408_9f7670c680_4._value if not local_t2p_l1408_9f7670c680_4._state else local_t2p_l1408_9f7670c680_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b, unit_3d0c4d3b503e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b = True
    try:
        value_6 = local_t2p_l1404_188807efad_0
        value_7 = local_t2p_l1408_9f7670c680_4
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d = False
def fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d(state, local_t2p_l1461_aebc4dd60f_0, local_t2p_l1462_2b7c72c32e_1, local_t2p_l1463_1d138152f1_2, local_t2p_l1464_3128207296_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d"
    if not _by_value:
        local_t2p_l1461_aebc4dd60f_0 = local_t2p_l1461_aebc4dd60f_0._value if not local_t2p_l1461_aebc4dd60f_0._state else local_t2p_l1461_aebc4dd60f_0.get()
        local_t2p_l1462_2b7c72c32e_1 = local_t2p_l1462_2b7c72c32e_1._value if not local_t2p_l1462_2b7c72c32e_1._state else local_t2p_l1462_2b7c72c32e_1.get()
        local_t2p_l1464_3128207296_3 = local_t2p_l1464_3128207296_3._value if not local_t2p_l1464_3128207296_3._state else local_t2p_l1464_3128207296_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d, unit_4412a4f85fff, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d = True
    try:
        value_5 = local_t2p_l1462_2b7c72c32e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1464_3128207296_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1461_aebc4dd60f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1464_3128207296_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6(state, local_t2p_l1495_4f1b626b35_0, local_t2p_l1496_8947c97303_1, local_t2p_l1497_9cb091352b_2, local_t2p_l1498_b2674d39a4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6"
    if not _by_value:
        local_t2p_l1495_4f1b626b35_0 = local_t2p_l1495_4f1b626b35_0._value if not local_t2p_l1495_4f1b626b35_0._state else local_t2p_l1495_4f1b626b35_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6 = True
    try:
        value_5 = local_t2p_l1495_4f1b626b35_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d = False
def fn____npm_cache_packages_e149b34141797f1bdf_d21083007d(state, local_t2p_l1552_aea2c7e525_0, local_t2p_l1553_65593a3de1_1, local_t2p_l1554_cf2f9aaa97_2, local_t2p_l1555_c640b6518d_3, local_t2p_l1556_7a531d00b9_4, local_t2p_l1557_d39b357e03_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d21083007d"
    if not _by_value:
        local_t2p_l1552_aea2c7e525_0 = local_t2p_l1552_aea2c7e525_0._value if not local_t2p_l1552_aea2c7e525_0._state else local_t2p_l1552_aea2c7e525_0.get()
        local_t2p_l1553_65593a3de1_1 = local_t2p_l1553_65593a3de1_1._value if not local_t2p_l1553_65593a3de1_1._state else local_t2p_l1553_65593a3de1_1.get()
        local_t2p_l1554_cf2f9aaa97_2 = local_t2p_l1554_cf2f9aaa97_2._value if not local_t2p_l1554_cf2f9aaa97_2._state else local_t2p_l1554_cf2f9aaa97_2.get()
        local_t2p_l1555_c640b6518d_3 = local_t2p_l1555_c640b6518d_3._value if not local_t2p_l1555_c640b6518d_3._state else local_t2p_l1555_c640b6518d_3.get()
        local_t2p_l1556_7a531d00b9_4 = local_t2p_l1556_7a531d00b9_4._value if not local_t2p_l1556_7a531d00b9_4._state else local_t2p_l1556_7a531d00b9_4.get()
        local_t2p_l1557_d39b357e03_5 = local_t2p_l1557_d39b357e03_5._value if not local_t2p_l1557_d39b357e03_5._state else local_t2p_l1557_d39b357e03_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d, unit_51fda80c043a, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d = True
    try:
        value_7 = local_t2p_l1552_aea2c7e525_0
        value_8 = local_t2p_l1553_65593a3de1_1
        value_9 = local_t2p_l1557_d39b357e03_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1554_cf2f9aaa97_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1555_c640b6518d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1556_7a531d00b9_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1557_d39b357e03_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1557_d39b357e03_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = local_t2p_l1557_d39b357e03_5
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = local_t2p_l1557_d39b357e03_5
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 3.0, True)
        value_26 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, value_23, value_25, True)
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa(state, local_t2p_l1558_54aa10e485_0, local_t2p_l1559_4bd30f882e_1, local_t2p_l1560_43509ccb20_2, local_t2p_l1561_edcb7472f4_3, local_t2p_l1562_371ed14b4b_4, local_t2p_l1563_0b31a137e5_5, local_t2p_l1564_e5776ec7dd_6, local_t2p_l1565_1c867710b4_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa"
    if not _by_value:
        local_t2p_l1558_54aa10e485_0 = local_t2p_l1558_54aa10e485_0._value if not local_t2p_l1558_54aa10e485_0._state else local_t2p_l1558_54aa10e485_0.get()
        local_t2p_l1559_4bd30f882e_1 = local_t2p_l1559_4bd30f882e_1._value if not local_t2p_l1559_4bd30f882e_1._state else local_t2p_l1559_4bd30f882e_1.get()
        local_t2p_l1565_1c867710b4_7 = local_t2p_l1565_1c867710b4_7._value if not local_t2p_l1565_1c867710b4_7._state else local_t2p_l1565_1c867710b4_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa = True
    try:
        value_9 = local_t2p_l1559_4bd30f882e_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l1566_95039040d1_10 = value_10
        value_12 = local_t2p_l1566_95039040d1_10
        value_13 = value_12.tag
        value_14 = value_13 == 0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l1566_95039040d1_10
            value_17 = value_16.tag
            value_18 = value_17 == 1
            value_15 = value_18
        if value_15:
            value_20 = local_t2p_l1558_54aa10e485_0
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = _Vector([], 0)
            local_t2p_l1567_78e24b75a8_22 = _Cell(value_22)
            value_24 = local_t2p_l1567_78e24b75a8_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_25, "getter", True, True)
            local_t2p_l1568_1f96886123_26 = value_26
            value_28 = local_t2p_l1559_4bd30f882e_1
            value_29 = local_t2p_l1568_1f96886123_26
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_28, value_29, True)
            value_31 = local_t2p_l1568_1f96886123_26
            value_32 = value_31
            value_33 = value_32
            value_19 = value_33
        else:
            value_34 = local_t2p_l1566_95039040d1_10
            value_19 = value_34
        value_35 = value_19
        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1569_796877d639_36 = value_36
        value_38 = local_t2p_l1569_796877d639_36
        value_39 = "has"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l1570_7c3e50e5c3_41 = value_41
        value_43 = local_t2p_l1569_796877d639_36
        value_44 = local_t2p_l1570_7c3e50e5c3_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l1571_b53a56d587_45 = value_45
        value_47 = local_t2p_l1571_b53a56d587_45
        value_48 = local_t2p_l1569_796877d639_36
        value_49 = local_t2p_l1570_7c3e50e5c3_41
        value_50 = local_t2p_l1559_4bd30f882e_1
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l1565_1c867710b4_7
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_52, value_54], 2)
        local_t2p_l1572_4daf635c62_55 = _Cell(value_55)
        value_57 = local_t2p_l1572_4daf635c62_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_58, True)
        value_60 = value_59
        return value_60
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5(state, local_t2p_l1579_8206e46504_0, local_t2p_l1580_1909955480_1, local_t2p_l1581_2d87df055c_2, local_t2p_l1582_c8f5bd2fef_3, local_t2p_l1583_a645ce4491_4, local_t2p_l1584_dc044e874b_5, local_t2p_l1585_321631bf4c_6, local_t2p_l1586_768e866e13_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5"
    if not _by_value:
        local_t2p_l1579_8206e46504_0 = local_t2p_l1579_8206e46504_0._value if not local_t2p_l1579_8206e46504_0._state else local_t2p_l1579_8206e46504_0.get()
        local_t2p_l1580_1909955480_1 = local_t2p_l1580_1909955480_1._value if not local_t2p_l1580_1909955480_1._state else local_t2p_l1580_1909955480_1.get()
        local_t2p_l1586_768e866e13_7 = local_t2p_l1586_768e866e13_7._value if not local_t2p_l1586_768e866e13_7._state else local_t2p_l1586_768e866e13_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5 = True
    try:
        value_9 = local_t2p_l1580_1909955480_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l1587_003c71ccc2_10 = value_10
        value_12 = local_t2p_l1587_003c71ccc2_10
        value_13 = value_12.tag
        value_14 = value_13 == 0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l1587_003c71ccc2_10
            value_17 = value_16.tag
            value_18 = value_17 == 1
            value_15 = value_18
        if value_15:
            value_20 = local_t2p_l1579_8206e46504_0
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = _Vector([], 0)
            local_t2p_l1588_00f54d98b5_22 = _Cell(value_22)
            value_24 = local_t2p_l1588_00f54d98b5_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_25, "getter", True, True)
            local_t2p_l1589_cb5f17c588_26 = value_26
            value_28 = local_t2p_l1580_1909955480_1
            value_29 = local_t2p_l1589_cb5f17c588_26
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_28, value_29, True)
            value_31 = local_t2p_l1589_cb5f17c588_26
            value_32 = value_31
            value_33 = value_32
            value_19 = value_33
        else:
            value_34 = local_t2p_l1587_003c71ccc2_10
            value_19 = value_34
        value_35 = value_19
        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1590_bf43ab69f7_36 = value_36
        value_38 = local_t2p_l1590_bf43ab69f7_36
        value_39 = "deleteProperty"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l1591_6a01b3a610_41 = value_41
        value_43 = local_t2p_l1590_bf43ab69f7_36
        value_44 = local_t2p_l1591_6a01b3a610_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l1592_e56ce52d78_45 = value_45
        value_47 = local_t2p_l1592_e56ce52d78_45
        value_48 = local_t2p_l1590_bf43ab69f7_36
        value_49 = local_t2p_l1591_6a01b3a610_41
        value_50 = local_t2p_l1580_1909955480_1
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l1586_768e866e13_7
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_52, value_54], 2)
        local_t2p_l1593_28a1848bf9_55 = _Cell(value_55)
        value_57 = local_t2p_l1593_28a1848bf9_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_58, True)
        value_60 = value_59
        return value_60
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, local_t2p_l1687_333aa36c35_0, local_t2p_l1688_0a5879c86c_1, local_t2p_l1689_c3f853fbdd_2, local_t2p_l1690_235914cbbd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd"
    if not _by_value:
        local_t2p_l1687_333aa36c35_0 = local_t2p_l1687_333aa36c35_0._value if not local_t2p_l1687_333aa36c35_0._state else local_t2p_l1687_333aa36c35_0.get()
        local_t2p_l1688_0a5879c86c_1 = local_t2p_l1688_0a5879c86c_1._value if not local_t2p_l1688_0a5879c86c_1._state else local_t2p_l1688_0a5879c86c_1.get()
        local_t2p_l1690_235914cbbd_3 = local_t2p_l1690_235914cbbd_3._value if not local_t2p_l1690_235914cbbd_3._state else local_t2p_l1690_235914cbbd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, unit_51fda80c043a, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd = True
    try:
        value_5 = local_t2p_l1688_0a5879c86c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1690_235914cbbd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1687_333aa36c35_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1690_235914cbbd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1690_235914cbbd_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1690_235914cbbd_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1690_235914cbbd_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c23430f173(state, local_t2p_l1831_e26e602319_0, local_t2p_l1832_71b22adde8_1, local_t2p_l1833_9d67f16946_2, local_t2p_l1834_3aa752bfd6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c23430f173"
    if not _by_value:
        local_t2p_l1831_e26e602319_0 = local_t2p_l1831_e26e602319_0._value if not local_t2p_l1831_e26e602319_0._state else local_t2p_l1831_e26e602319_0.get()
        local_t2p_l1832_71b22adde8_1 = local_t2p_l1832_71b22adde8_1._value if not local_t2p_l1832_71b22adde8_1._state else local_t2p_l1832_71b22adde8_1.get()
        local_t2p_l1834_3aa752bfd6_3 = local_t2p_l1834_3aa752bfd6_3._value if not local_t2p_l1834_3aa752bfd6_3._state else local_t2p_l1834_3aa752bfd6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173, unit_51fda80c043a, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173 = True
    try:
        value_5 = local_t2p_l1832_71b22adde8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1834_3aa752bfd6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1831_e26e602319_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1834_3aa752bfd6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e = False
def fn____npm_cache_packages_e149b34141797f1bdf_38852b367e(state, local_t2p_l1897_b3d2fb176d_0, local_t2p_l1898_567562dcd4_1, local_t2p_l1899_e0223ac5aa_2, local_t2p_l1900_6b9eb2f883_3, local_t2p_l1901_1e9e4abafe_4, local_t2p_l1902_d8903ce474_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38852b367e"
    if not _by_value:
        local_t2p_l1897_b3d2fb176d_0 = local_t2p_l1897_b3d2fb176d_0._value if not local_t2p_l1897_b3d2fb176d_0._state else local_t2p_l1897_b3d2fb176d_0.get()
        local_t2p_l1898_567562dcd4_1 = local_t2p_l1898_567562dcd4_1._value if not local_t2p_l1898_567562dcd4_1._state else local_t2p_l1898_567562dcd4_1.get()
        local_t2p_l1902_d8903ce474_5 = local_t2p_l1902_d8903ce474_5._value if not local_t2p_l1902_d8903ce474_5._state else local_t2p_l1902_d8903ce474_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e, unit_51fda80c043a, unit_72f18560c671, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e = True
    try:
        value_7 = local_t2p_l1902_d8903ce474_5
        value_8 = _Cell(value_7)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_10 = _Cell(value_9)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_8, value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = local_t2p_l1898_567562dcd4_1
            value_15 = value_16
        else:
            def value_17():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_17()
                return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32), (state, ))
            value_18 = value_17()
            value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28206", "own", 3.0, "function own(inst, key, value, enumerable = true) {\n    Object.defineProperty(inst, key, { configurable: true, writable: true, enumerable, value });\n    return value;\n}", True, True, value_18, True)
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = local_t2p_l1902_d8903ce474_5
            value_22 = _Cell(value_21)
            value_23 = local_t2p_l1897_b3d2fb176d_0
            value_24 = _Cell(value_23)
            value_25 = local_t2p_l1898_567562dcd4_1
            local_t2p_l1903_468bfb5cb5_25 = value_25
            value_27 = local_t2p_l1903_468bfb5cb5_25
            value_28 = "bind"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
            local_t2p_l1904_b6d0284e8d_30 = value_30
            value_32 = local_t2p_l1903_468bfb5cb5_25
            value_33 = local_t2p_l1904_b6d0284e8d_30
            value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
            local_t2p_l1905_5545156cf8_34 = value_34
            value_36 = local_t2p_l1905_5545156cf8_34
            value_37 = local_t2p_l1903_468bfb5cb5_25
            value_38 = local_t2p_l1904_b6d0284e8d_30
            value_39 = local_t2p_l1902_d8903ce474_5
            value_40 = _Cell(value_39)
            value_41 = _Vector([value_40], 1)
            local_t2p_l1906_a90da381cf_41 = _Cell(value_41)
            value_43 = local_t2p_l1906_a90da381cf_41
            value_44 = value_43
            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_44, True)
            value_46 = value_45
            value_47 = _Cell(value_46)
            value_48 = _Vector([value_22, value_24, value_47], 3)
            local_t2p_l1907_0528553063_48 = _Cell(value_48)
            value_50 = local_t2p_l1907_0528553063_48
            value_51 = value_50
            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_51, "own", True, True)
            value_15 = value_52
        return value_15
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4(state, local_t2p_l2035_adac0e9c46_0, local_t2p_l2036_27cc9f395a_1, local_t2p_l2037_9cbfb3c1ef_2, local_t2p_l2038_28969877e9_3, local_t2p_l2039_f8881fe749_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4"
    if not _by_value:
        local_t2p_l2035_adac0e9c46_0 = local_t2p_l2035_adac0e9c46_0._value if not local_t2p_l2035_adac0e9c46_0._state else local_t2p_l2035_adac0e9c46_0.get()
        local_t2p_l2036_27cc9f395a_1 = local_t2p_l2036_27cc9f395a_1._value if not local_t2p_l2036_27cc9f395a_1._state else local_t2p_l2036_27cc9f395a_1.get()
        local_t2p_l2037_9cbfb3c1ef_2 = local_t2p_l2037_9cbfb3c1ef_2._value if not local_t2p_l2037_9cbfb3c1ef_2._state else local_t2p_l2037_9cbfb3c1ef_2.get()
        local_t2p_l2039_f8881fe749_4 = local_t2p_l2039_f8881fe749_4._value if not local_t2p_l2039_f8881fe749_4._state else local_t2p_l2039_f8881fe749_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4, unit_377699ecef4b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4 = True
    try:
        value_6 = local_t2p_l2035_adac0e9c46_0
        value_7 = local_t2p_l2039_f8881fe749_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2036_27cc9f395a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2037_9cbfb3c1ef_2
        value_12 = _Cell(value_11)
        value_13 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_9af43a79ba(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71, unit_73e301235121, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:811", "jsonStringifyReplacer", 2.0, "function jsonStringifyReplacer(_, value) {\n    if (typeof value === \"bigint\")\n        return value.toString();\n    return value;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4, unit_178ba6e42234, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_75668cff14(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_75668cff14, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_75668cff14), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:3130", "objectClone", 1.0, "function objectClone(obj) {\n    return Object.create(Object.getPrototypeOf(obj), Object.getOwnPropertyDescriptors(obj));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806, unit_71a4a3d5067f, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_984258139c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_984258139c, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_984258139c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:7704", "slugify", 1.0, "function slugify(input) {\n    return input\n        .toLowerCase()\n        .trim()\n        .replace(/[^\\w\\s-]/g, \"\")\n        .replace(/[\\s_-]+/g, \"-\")\n        .replace(/^-+|-+$/g, \"\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540 = False
def fn____npm_cache_packages_e149b34141797f1bdf_65e3075540(state, local_t2p_l2140_a332380b36_0, local_t2p_l2141_f343ed8047_1, local_t2p_l2142_9ddc4df635_2, local_t2p_l2143_af3c324277_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65e3075540"
    if not _by_value:
        local_t2p_l2140_a332380b36_0 = local_t2p_l2140_a332380b36_0._value if not local_t2p_l2140_a332380b36_0._state else local_t2p_l2140_a332380b36_0.get()
        local_t2p_l2141_f343ed8047_1 = local_t2p_l2141_f343ed8047_1._value if not local_t2p_l2141_f343ed8047_1._state else local_t2p_l2141_f343ed8047_1.get()
        local_t2p_l2143_af3c324277_3 = local_t2p_l2143_af3c324277_3._value if not local_t2p_l2143_af3c324277_3._state else local_t2p_l2143_af3c324277_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540, unit_51fda80c043a, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540 = True
    try:
        value_5 = local_t2p_l2141_f343ed8047_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2143_af3c324277_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2140_a332380b36_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2143_af3c324277_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d = False
def fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d(state, local_t2p_l2160_492c193f66_0, local_t2p_l2161_f4c16a19cc_1, local_t2p_l2162_9f7c4d84a0_2, local_t2p_l2163_6d3055cabd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d"
    if not _by_value:
        local_t2p_l2160_492c193f66_0 = local_t2p_l2160_492c193f66_0._value if not local_t2p_l2160_492c193f66_0._state else local_t2p_l2160_492c193f66_0.get()
        local_t2p_l2161_f4c16a19cc_1 = local_t2p_l2161_f4c16a19cc_1._value if not local_t2p_l2161_f4c16a19cc_1._state else local_t2p_l2161_f4c16a19cc_1.get()
        local_t2p_l2163_6d3055cabd_3 = local_t2p_l2163_6d3055cabd_3._value if not local_t2p_l2163_6d3055cabd_3._state else local_t2p_l2163_6d3055cabd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d, unit_51fda80c043a, unit_62b9d80a1bba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d = True
    try:
        value_5 = local_t2p_l2161_f4c16a19cc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2163_6d3055cabd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2160_492c193f66_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2163_6d3055cabd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2163_6d3055cabd_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_de7859826b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d = False
def fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d, unit_73e301235121, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:18714", "required", 3.0, "function required(Class, schema, mask) {\n    const selected = mask ? new Set(maskedKeys(schema, mask)) : undefined;\n    const newShape = {};\n    mirrorShape(newShape, schema, Reflect.ownKeys(sourceShape(schema)), (value, key) => \n    // overwrite with non-optional\n    selected && !selected.has(key) ? value : new Class({ type: \"nonoptional\", innerType: value }));\n    return clone(schema, mergeDefs(schema._zod.def, { shape: newShape }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f(state, local_t2p_l2216_a79b808d12_0, local_t2p_l2217_917c6f84b1_1, local_t2p_l2218_286f39190c_2, local_t2p_l2219_71a3c29293_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f"
    if not _by_value:
        local_t2p_l2216_a79b808d12_0 = local_t2p_l2216_a79b808d12_0._value if not local_t2p_l2216_a79b808d12_0._state else local_t2p_l2216_a79b808d12_0.get()
        local_t2p_l2217_917c6f84b1_1 = local_t2p_l2217_917c6f84b1_1._value if not local_t2p_l2217_917c6f84b1_1._state else local_t2p_l2217_917c6f84b1_1.get()
        local_t2p_l2219_71a3c29293_3 = local_t2p_l2219_71a3c29293_3._value if not local_t2p_l2219_71a3c29293_3._state else local_t2p_l2219_71a3c29293_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f, unit_51fda80c043a, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f = True
    try:
        value_5 = local_t2p_l2217_917c6f84b1_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2219_71a3c29293_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2216_a79b808d12_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2219_71a3c29293_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
