# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e"
    if not _by_value:
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
        local_t2p_l114_c1b047f1d0_2 = local_t2p_l114_c1b047f1d0_2._value if not local_t2p_l114_c1b047f1d0_2._state else local_t2p_l114_c1b047f1d0_2.get()
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e = True
    try:
        value_5 = local_t2p_l115_7d3eede67d_3
        local_t2p_l116_1b5eaeac14_5 = value_5
        value_7 = local_t2p_l116_1b5eaeac14_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = False
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
            value_10 = value_12
        else:
            value_13 = local_t2p_l116_1b5eaeac14_5
            value_10 = value_13
        value_14 = value_10
        local_t2p_l117_eddef7ff3e_14 = value_14
        value_16 = local_t2p_l117_eddef7ff3e_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = local_t2p_l113_2af19f2002_1
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "store", True)
            local_t2p_l118_0f6ac37989_19 = value_19
            value_21 = local_t2p_l114_c1b047f1d0_2
            local_t2p_l119_ee62bc8e3f_21 = value_21
            value_23 = local_t2p_l118_0f6ac37989_19
            value_24 = local_t2p_l119_ee62bc8e3f_21
            value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_23, value_24, True)
            local_t2p_l120_83e9545801_25 = value_25
            value_27 = local_t2p_l120_83e9545801_25
            value_28 = value_27.tag
            value_29 = value_28 == 0
            value_30 = value_29
            if not value_29:
                value_31 = local_t2p_l120_83e9545801_25
                value_32 = value_31.tag
                value_33 = value_32 == 1
                value_30 = value_33
            if value_30:
                value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_37 = ""
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                value_39 = local_t2p_l114_c1b047f1d0_2
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_39, True)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_38, value_40, True)
                value_42 = ""
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                value_44 = local_t2p_l113_2af19f2002_1
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "suffix", True)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_45, True)
                value_47 = ""
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_48, True)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_43, value_49, True)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_41, value_50, True)
                value_52 = _Cell(value_51)
                value_53 = _Vector([value_52], 1)
                local_t2p_l121_e79894b9e9_53 = _Cell(value_53)
                value_55 = local_t2p_l121_e79894b9e9_53
                value_56 = value_55
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_35, value_36, value_56, "Symbol", True, True)
                local_t2p_l122_6062ad4e09_57 = value_57
                value_59 = local_t2p_l118_0f6ac37989_19
                value_60 = local_t2p_l119_ee62bc8e3f_21
                value_61 = local_t2p_l122_6062ad4e09_57
                value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_59, value_60, value_61, True, True)
                value_63 = local_t2p_l122_6062ad4e09_57
                value_64 = value_63
                value_34 = value_64
            else:
                value_65 = local_t2p_l120_83e9545801_25
                value_34 = value_65
            value_66 = value_34
            value_67 = value_66
            return value_67
        else:
            value_68 = local_t2p_l113_2af19f2002_1
            value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "store", True)
            value_70 = local_t2p_l114_c1b047f1d0_2
            value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_69, value_70, True)
            local_t2p_l123_b768544202_71 = value_71
            value_73 = local_t2p_l123_b768544202_71
            value_74 = value_73.tag
            value_75 = value_74 == 0
            value_76 = value_75
            if not value_75:
                value_77 = local_t2p_l123_b768544202_71
                value_78 = value_77.tag
                value_79 = value_78 == 1
                value_76 = value_79
            if value_76:
                value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_83 = ""
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                value_85 = local_t2p_l114_c1b047f1d0_2
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_85, True)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_84, value_86, True)
                value_88 = ""
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                value_90 = local_t2p_l113_2af19f2002_1
                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "suffix", True)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_91, True)
                value_93 = ""
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_92, value_94, True)
                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_89, value_95, True)
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_87, value_96, True)
                value_98 = _Cell(value_97)
                value_99 = _Vector([value_98], 1)
                local_t2p_l124_90f030d837_99 = _Cell(value_99)
                value_101 = local_t2p_l124_90f030d837_99
                value_102 = value_101
                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_81, value_82, value_102, "Symbol", True, True)
                value_80 = value_103
            else:
                value_104 = local_t2p_l123_b768544202_71
                value_80 = value_104
            value_105 = value_80
            return value_105
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_106
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__32800b449e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__32800b449e(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__32800b449e"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
        local_t2p_l199_7c77063e68_5 = local_t2p_l199_7c77063e68_5._value if not local_t2p_l199_7c77063e68_5._state else local_t2p_l199_7c77063e68_5.get()
        local_t2p_l200_41909c15b8_6 = local_t2p_l200_41909c15b8_6._value if not local_t2p_l200_41909c15b8_6._state else local_t2p_l200_41909c15b8_6.get()
        local_t2p_l201_6cec617665_7 = local_t2p_l201_6cec617665_7._value if not local_t2p_l201_6cec617665_7._state else local_t2p_l201_6cec617665_7.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__32800b449e, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_6cd9b1975144, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b9779561961f, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__32800b449e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__32800b449e = True
    try:
        value_9 = local_t2p_l201_6cec617665_7
        local_t2p_l202_29620d5fd4_9 = value_9
        value_11 = local_t2p_l202_29620d5fd4_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = False
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_14 = value_16
        else:
            value_17 = local_t2p_l202_29620d5fd4_9
            value_14 = value_17
        value_18 = value_14
        local_t2p_l203_4e0e49947a_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "realm", True, True)
        local_t2p_l204_5d2babe075_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "label", False, True)
        local_t2p_l205_1523613f66_22 = value_22
        value_24 = local_t2p_l204_5d2babe075_20
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_25, True)
        value_27 = local_t2p_l205_1523613f66_22
        def value_28():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_28()
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
        value_29 = value_28()
        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:343", "normalizeRecord", 1.0, "", True, True, value_29, True)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_32 = local_t2p_l199_7c77063e68_5
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "options", True)
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "isolate", True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l206_5d7f623191_36 = _Cell(value_36)
        value_38 = local_t2p_l206_5d7f623191_36
        value_39 = value_38
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_30, value_31, value_39, "normalizeRecord", True, True)
        local_t2p_l207_f203ca8f52_40 = value_40
        value_42 = local_t2p_l207_f203ca8f52_40
        value_43 = value_42.tag
        value_44 = value_43 == 0
        value_45 = value_44
        if not value_44:
            value_46 = local_t2p_l207_f203ca8f52_40
            value_47 = value_46.tag
            value_48 = value_47 == 1
            value_45 = value_48
        if value_45:
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_49 = value_50
        else:
            value_51 = local_t2p_l207_f203ca8f52_40
            value_52 = local_t2p_l200_41909c15b8_6
            value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_51, value_52, True)
            value_49 = value_53
        value_54 = value_49
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_54, True)
        value_56 = local_t2p_l205_1523613f66_22
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
        value_59 = not (value_58)
        value_60 = value_59
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
        if value_62:
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_63
        else:
            pass
        value_64 = local_t2p_l205_1523613f66_22
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = True
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_65, value_67, True)
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        if value_71:
            value_72 = local_t2p_l199_7c77063e68_5
            local_t2p_l208_22c452a454_72 = value_72
            value_74 = "realm"
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
            local_t2p_l209_724b6680cc_75 = value_75
            value_77 = local_t2p_l208_22c452a454_72
            value_78 = local_t2p_l209_724b6680cc_75
            value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_77, value_78, True)
            local_t2p_l210_0f00f135c2_79 = value_79
            value_81 = local_t2p_l210_0f00f135c2_79
            value_82 = value_81.tag
            value_83 = value_82 == 0
            value_84 = value_83
            if not value_83:
                value_85 = local_t2p_l210_0f00f135c2_79
                value_86 = value_85.tag
                value_87 = value_86 == 1
                value_84 = value_87
            if value_84:
                value_89 = state.global_vendor_loader_src_config_isolate_ts_Loca_8b43938347
                value_89 = value_89._value if not value_89._state else value_89.get()
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_89, "LocalRealm", True)
                value_91 = local_t2p_l199_7c77063e68_5
                value_92 = _Cell(value_91)
                value_93 = _Vector([value_92], 1)
                local_t2p_l211_804722c2e7_93 = _Cell(value_93)
                value_95 = local_t2p_l211_804722c2e7_93
                value_96 = value_95
                value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_90, value_96, True)
                local_t2p_l212_c44a312e45_97 = value_97
                value_99 = local_t2p_l208_22c452a454_72
                value_100 = local_t2p_l209_724b6680cc_75
                value_101 = local_t2p_l212_c44a312e45_97
                value_102 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_99, value_100, value_101, True, True)
                value_103 = local_t2p_l212_c44a312e45_97
                value_104 = value_103
                value_88 = value_104
            else:
                value_105 = local_t2p_l210_0f00f135c2_79
                value_88 = value_105
            value_106 = value_88
            value_107 = value_106
            local_t2p_l213_82c75efeee_107 = value_107
            value_109 = local_t2p_l204_5d2babe075_20
            value_110 = local_t2p_l213_82c75efeee_107
            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_109, value_110, True)
            value_112 = local_t2p_l213_82c75efeee_107
            value_113 = value_112
            value_114 = value_113
        else:
            value_115 = local_t2p_l203_4e0e49947a_18
            value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_115, True)
            if value_116:
                value_117 = local_t2p_l194_cfeac37c04_0
                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
                local_t2p_l214_0cab2ba1c0_118 = value_118
                value_120 = local_t2p_l205_1523613f66_22
                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
                local_t2p_l215_d22d0faa12_121 = value_121
                value_123 = local_t2p_l214_0cab2ba1c0_118
                value_124 = local_t2p_l215_d22d0faa12_121
                value_125 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_123, value_124, True)
                local_t2p_l216_8c17a7d239_125 = value_125
                value_127 = local_t2p_l216_8c17a7d239_125
                value_128 = value_127.tag
                value_129 = value_128 == 0
                value_130 = value_129
                if not value_129:
                    value_131 = local_t2p_l216_8c17a7d239_125
                    value_132 = value_131.tag
                    value_133 = value_132 == 1
                    value_130 = value_133
                if value_130:
                    value_135 = state.global_vendor_loader_src_config_isolate_ts_Glob_449e5b0809
                    value_135 = value_135._value if not value_135._state else value_135.get()
                    value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_135, "GlobalRealm", True)
                    def value_137():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        value_138 = local_t2p_l205_1523613f66_22
                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
                        value_140 = _Cell(value_139)
                        value_141 = _Vector([value_140], 1)
                        local_t2p_l217_b4ca42f6f8_141 = _Cell(value_141)
                        value_143 = local_t2p_l217_b4ca42f6f8_141
                        value_144 = value_143
                        return value_144
                    value_145 = value_137()
                    value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_136, value_145, True)
                    local_t2p_l218_d0778f7314_146 = value_146
                    value_148 = local_t2p_l214_0cab2ba1c0_118
                    value_149 = local_t2p_l215_d22d0faa12_121
                    value_150 = local_t2p_l218_d0778f7314_146
                    value_151 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_148, value_149, value_150, True, True)
                    value_152 = local_t2p_l218_d0778f7314_146
                    value_153 = value_152
                    value_134 = value_153
                else:
                    value_154 = local_t2p_l216_8c17a7d239_125
                    value_134 = value_154
                value_155 = value_134
                value_156 = value_155
                local_t2p_l219_02df5149c4_156 = value_156
                value_158 = local_t2p_l204_5d2babe075_20
                value_159 = local_t2p_l219_02df5149c4_156
                value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_158, value_159, True)
                value_161 = local_t2p_l219_02df5149c4_156
                value_162 = value_161
                value_163 = value_162
            else:
                value_164 = local_t2p_l194_cfeac37c04_0
                value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
                value_166 = local_t2p_l205_1523613f66_22
                value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166, True)
                value_168 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_165, value_167, True)
                local_t2p_l220_e44eb8cb0e_168 = value_168
                value_170 = local_t2p_l204_5d2babe075_20
                value_171 = local_t2p_l220_e44eb8cb0e_168
                value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_170, value_171, True)
                value_173 = local_t2p_l220_e44eb8cb0e_168
                value_174 = value_173
                value_175 = value_174
        value_176 = local_t2p_l204_5d2babe075_20
        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
        local_t2p_l221_d6c300ab65_177 = value_177
        value_179 = local_t2p_l221_d6c300ab65_177
        value_180 = value_179.tag
        value_181 = value_180 == 0
        value_182 = value_181
        if not value_181:
            value_183 = local_t2p_l221_d6c300ab65_177
            value_184 = value_183.tag
            value_185 = value_184 == 1
            value_182 = value_185
        if value_182:
            value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_186 = value_187
        else:
            value_188 = local_t2p_l221_d6c300ab65_177
            local_t2p_l222_6f0d581dde_188 = value_188
            value_190 = local_t2p_l222_6f0d581dde_188
            value_191 = "access"
            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
            value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_190, value_192, True)
            local_t2p_l223_5ab93ccfa9_193 = value_193
            value_195 = local_t2p_l222_6f0d581dde_188
            value_196 = local_t2p_l223_5ab93ccfa9_193
            value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_195, value_196, True)
            local_t2p_l224_cf6aece5de_197 = value_197
            value_199 = local_t2p_l224_cf6aece5de_197
            value_200 = local_t2p_l222_6f0d581dde_188
            value_201 = local_t2p_l223_5ab93ccfa9_193
            value_202 = local_t2p_l200_41909c15b8_6
            value_203 = _Cell(value_202)
            value_204 = local_t2p_l203_4e0e49947a_18
            value_205 = _Cell(value_204)
            value_206 = _Vector([value_203, value_205], 2)
            local_t2p_l225_a8efe57cb0_206 = _Cell(value_206)
            value_208 = local_t2p_l225_a8efe57cb0_206
            value_209 = value_208
            value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_199, value_200, value_201, value_209, True)
            value_211 = value_210
            value_186 = value_211
        value_212 = value_186
        return value_212
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_213
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4(state, local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2, local_t2p_l272_de3e04135b_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4"
    if not _by_value:
        local_t2p_l269_2fffba3d24_0 = local_t2p_l269_2fffba3d24_0._value if not local_t2p_l269_2fffba3d24_0._state else local_t2p_l269_2fffba3d24_0.get()
        local_t2p_l270_e75ef8568a_1 = local_t2p_l270_e75ef8568a_1._value if not local_t2p_l270_e75ef8568a_1._state else local_t2p_l270_e75ef8568a_1.get()
        local_t2p_l271_bf8de92c10_2 = local_t2p_l271_bf8de92c10_2._value if not local_t2p_l271_bf8de92c10_2._state else local_t2p_l271_bf8de92c10_2.get()
        local_t2p_l272_de3e04135b_3 = local_t2p_l272_de3e04135b_3._value if not local_t2p_l272_de3e04135b_3._state else local_t2p_l272_de3e04135b_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4, unit_0855831083a6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4 = True
    try:
        value_5 = local_t2p_l272_de3e04135b_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l273_599ca134c8_6 = value_6
        value_8 = local_t2p_l273_599ca134c8_6
        value_9 = "ownKeys"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l274_814c01004e_11 = value_11
        value_13 = local_t2p_l273_599ca134c8_6
        value_14 = local_t2p_l274_814c01004e_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l275_13f950b6f8_15 = value_15
        value_17 = local_t2p_l275_13f950b6f8_15
        value_18 = local_t2p_l273_599ca134c8_6
        value_19 = local_t2p_l274_814c01004e_11
        value_20 = local_t2p_l272_de3e04135b_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "newMap_2985", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l276_55f02fefb6_23 = _Cell(value_23)
        value_25 = local_t2p_l276_55f02fefb6_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        local_t2p_l277_0aa4415d08_28 = value_28
        value_30 = local_t2p_l277_0aa4415d08_28
        value_31 = "includes"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l278_ed361bf816_33 = value_33
        value_35 = local_t2p_l277_0aa4415d08_28
        value_36 = local_t2p_l278_ed361bf816_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l279_6d31a1df08_37 = value_37
        value_39 = local_t2p_l279_6d31a1df08_37
        value_40 = local_t2p_l277_0aa4415d08_28
        value_41 = local_t2p_l278_ed361bf816_33
        value_42 = local_t2p_l272_de3e04135b_3
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_42, "name_5236", True)
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l280_ccb2842d97_46 = _Cell(value_46)
        value_48 = local_t2p_l280_ccb2842d97_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_49, True)
        value_51 = value_50
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        value_53 = not (value_52)
        value_54 = value_53
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_55, True)
        value_57 = local_t2p_l272_de3e04135b_3
        value_58 = local_t2p_l269_2fffba3d24_0
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l270_e75ef8568a_1
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l271_bf8de92c10_2
        value_63 = _Cell(value_62)
        def value_64(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                value_67 = _Cell(value_66)
                value_68 = capture1._value if not capture1._state else capture1.get()
                value_69 = _Cell(value_68)
                value_70 = capture2._value if not capture2._state else capture2.get()
                value_71 = _Cell(value_70)
                return value_64(value_67, value_69, value_71)
            return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd), (state, capture0, capture1, capture2,))
        value_72 = value_64(value_59, value_61, value_63)
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_72, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187(state, local_t2p_l426_7af04a8f4d_0, local_t2p_l427_7597dba74e_1, local_t2p_l428_bb839307d8_2, local_t2p_l429_566fb868c4_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187"
    if not _by_value:
        local_t2p_l426_7af04a8f4d_0 = local_t2p_l426_7af04a8f4d_0._value if not local_t2p_l426_7af04a8f4d_0._state else local_t2p_l426_7af04a8f4d_0.get()
        local_t2p_l427_7597dba74e_1 = local_t2p_l427_7597dba74e_1._value if not local_t2p_l427_7597dba74e_1._state else local_t2p_l427_7597dba74e_1.get()
        local_t2p_l428_bb839307d8_2 = local_t2p_l428_bb839307d8_2._value if not local_t2p_l428_bb839307d8_2._state else local_t2p_l428_bb839307d8_2.get()
        local_t2p_l429_566fb868c4_3 = local_t2p_l429_566fb868c4_3._value if not local_t2p_l429_566fb868c4_3._state else local_t2p_l429_566fb868c4_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187, unit_1ff4e8910549, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187 = True
    try:
        value_5 = local_t2p_l429_566fb868c4_3
        value_6 = local_t2p_l429_566fb868c4_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:4516:4548:arrayPattern", True)
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_7, 1.0, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l429_566fb868c4_3
        value_11 = local_t2p_l426_7af04a8f4d_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l427_7597dba74e_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l428_bb839307d8_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436(state, local_t2p_l571_1d9b267f7c_0, local_t2p_l572_9c6a68fa26_1, local_t2p_l573_faea95a5e7_2, local_t2p_l574_0796ad2be3_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436"
    if not _by_value:
        local_t2p_l571_1d9b267f7c_0 = local_t2p_l571_1d9b267f7c_0._value if not local_t2p_l571_1d9b267f7c_0._state else local_t2p_l571_1d9b267f7c_0.get()
        local_t2p_l572_9c6a68fa26_1 = local_t2p_l572_9c6a68fa26_1._value if not local_t2p_l572_9c6a68fa26_1._state else local_t2p_l572_9c6a68fa26_1.get()
        local_t2p_l573_faea95a5e7_2 = local_t2p_l573_faea95a5e7_2._value if not local_t2p_l573_faea95a5e7_2._state else local_t2p_l573_faea95a5e7_2.get()
        local_t2p_l574_0796ad2be3_3 = local_t2p_l574_0796ad2be3_3._value if not local_t2p_l574_0796ad2be3_3._state else local_t2p_l574_0796ad2be3_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436, unit_4e9905632483, unit_5e7fb6711d90, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436 = True
    try:
        value_5 = local_t2p_l574_0796ad2be3_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l574_0796ad2be3_3
            value_9 = local_t2p_l571_1d9b267f7c_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l572_9c6a68fa26_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l573_faea95a5e7_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l574_0796ad2be3_3
            value_26 = local_t2p_l571_1d9b267f7c_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l572_9c6a68fa26_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l573_faea95a5e7_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc"
    if not _by_value:
        local_t2p_l575_47f4bb310b_0 = local_t2p_l575_47f4bb310b_0._value if not local_t2p_l575_47f4bb310b_0._state else local_t2p_l575_47f4bb310b_0.get()
        local_t2p_l576_40d0b7954d_1 = local_t2p_l576_40d0b7954d_1._value if not local_t2p_l576_40d0b7954d_1._state else local_t2p_l576_40d0b7954d_1.get()
        local_t2p_l577_ad277bd12b_2 = local_t2p_l577_ad277bd12b_2._value if not local_t2p_l577_ad277bd12b_2._state else local_t2p_l577_ad277bd12b_2.get()
        local_t2p_l578_3cf192e1e4_3 = local_t2p_l578_3cf192e1e4_3._value if not local_t2p_l578_3cf192e1e4_3._state else local_t2p_l578_3cf192e1e4_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc = True
    try:
        value_5 = local_t2p_l578_3cf192e1e4_3
        value_6 = local_t2p_l578_3cf192e1e4_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "impl_3645", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_11, True)
        value_13 = local_t2p_l578_3cf192e1e4_3
        value_14 = local_t2p_l575_47f4bb310b_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l576_40d0b7954d_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l577_ad277bd12b_2
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                return value_20(value_23, value_25, value_27)
            return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__4d2d57e436), (state, capture0, capture1, capture2,))
        value_28 = value_20(value_15, value_17, value_19)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3(state, local_t2p_l723_b1605f31d7_0, local_t2p_l724_f6c3da6884_1, local_t2p_l725_4c74794d5e_2, local_t2p_l726_e7c44aaf9c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3"
    if not _by_value:
        local_t2p_l723_b1605f31d7_0 = local_t2p_l723_b1605f31d7_0._value if not local_t2p_l723_b1605f31d7_0._state else local_t2p_l723_b1605f31d7_0.get()
        local_t2p_l724_f6c3da6884_1 = local_t2p_l724_f6c3da6884_1._value if not local_t2p_l724_f6c3da6884_1._state else local_t2p_l724_f6c3da6884_1.get()
        local_t2p_l725_4c74794d5e_2 = local_t2p_l725_4c74794d5e_2._value if not local_t2p_l725_4c74794d5e_2._state else local_t2p_l725_4c74794d5e_2.get()
        local_t2p_l726_e7c44aaf9c_3 = local_t2p_l726_e7c44aaf9c_3._value if not local_t2p_l726_e7c44aaf9c_3._state else local_t2p_l726_e7c44aaf9c_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3, unit_22d61b347086, unit_a28d0c353178, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3 = True
    try:
        value_5 = local_t2p_l726_e7c44aaf9c_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l726_e7c44aaf9c_3
            value_8 = local_t2p_l723_b1605f31d7_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l724_f6c3da6884_1
            value_11 = _Cell(value_10)
            value_12 = local_t2p_l725_4c74794d5e_2
            value_13 = _Cell(value_12)
            def value_14(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_15 = capture0._value if not capture0._state else capture0.get()
                    value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _Cell(value_18)
                    value_20 = capture2._value if not capture2._state else capture2.get()
                    value_21 = _Cell(value_20)
                    return value_14(value_17, value_19, value_21)
                return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9), (state, capture0, capture1, capture2,))
            value_22 = value_14(value_9, value_11, value_13)
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        else:
            value_24 = local_t2p_l726_e7c44aaf9c_3
            value_25 = local_t2p_l723_b1605f31d7_0
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l724_f6c3da6884_1
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l725_4c74794d5e_2
            value_30 = _Cell(value_29)
            def value_31(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_32 = capture0._value if not capture0._state else capture0.get()
                    value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                    value_34 = _Cell(value_33)
                    value_35 = capture1._value if not capture1._state else capture1.get()
                    value_36 = _Cell(value_35)
                    value_37 = capture2._value if not capture2._state else capture2.get()
                    value_38 = _Cell(value_37)
                    return value_31(value_34, value_36, value_38)
                return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3), (state, capture0, capture1, capture2,))
            value_39 = value_31(value_26, value_28, value_30)
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a = False
def fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a(state) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a"
    global _linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a, unit_1fbbf905b949, unit_22d61b347086, unit_5f1acd6a945c, unit_6cd9b1975144, unit_acda9812ac6f, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a = True
    try:
        value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a(state)
            def clone():
                return value_2()
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c(state)
            def clone():
                return value_4()
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f(state)
            def clone():
                return value_8()
            return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74(state)
            def clone():
                return value_10()
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/config/isolate.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38 = True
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
