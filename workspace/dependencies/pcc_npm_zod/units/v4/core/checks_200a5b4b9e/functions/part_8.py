# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_3 = local_t2p_l114_c1b047f1d0_3._value if not local_t2p_l114_c1b047f1d0_3._state else local_t2p_l114_c1b047f1d0_3.get()
        local_t2p_l115_7d3eede67d_4 = local_t2p_l115_7d3eede67d_4._value if not local_t2p_l115_7d3eede67d_4._state else local_t2p_l115_7d3eede67d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l116_1b5eaeac14_6 = value_6
        value_8 = local_t2p_l116_1b5eaeac14_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = local_t2p_l114_c1b047f1d0_3
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "_zod", True)
        local_t2p_l117_eddef7ff3e_12 = value_12
        value_14 = local_t2p_l117_eddef7ff3e_12
        value_15 = value_14.tag
        value_16 = value_15 == 0
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l117_eddef7ff3e_12
            value_19 = value_18.tag
            value_20 = value_19 == 1
            value_17 = value_20
        if value_17:
            value_22 = local_t2p_l114_c1b047f1d0_3
            local_t2p_l118_0f6ac37989_22 = value_22
            value_24 = "_zod"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            local_t2p_l119_ee62bc8e3f_25 = value_25
            value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l120_83e9545801_27 = value_27
            value_29 = local_t2p_l120_83e9545801_27
            value_30 = value_29
            local_t2p_l121_e79894b9e9_30 = value_30
            value_32 = local_t2p_l118_0f6ac37989_22
            value_33 = local_t2p_l119_ee62bc8e3f_25
            value_34 = local_t2p_l121_e79894b9e9_30
            value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_32, value_33, value_34, True, True)
            value_36 = local_t2p_l121_e79894b9e9_30
            value_37 = value_36
            value_38 = value_37
            value_21 = value_38
        else:
            value_39 = local_t2p_l117_eddef7ff3e_12
            value_21 = value_39
        value_40 = value_21
        value_41 = local_t2p_l114_c1b047f1d0_3
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "_zod", True)
        local_t2p_l122_6062ad4e09_42 = value_42
        value_44 = "def"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        local_t2p_l123_b768544202_45 = value_45
        value_47 = local_t2p_l115_7d3eede67d_4
        local_t2p_l124_90f030d837_47 = value_47
        value_49 = local_t2p_l122_6062ad4e09_42
        value_50 = local_t2p_l123_b768544202_45
        value_51 = local_t2p_l124_90f030d837_47
        value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_49, value_50, value_51, True, True)
        value_53 = local_t2p_l124_90f030d837_47
        value_54 = value_53
        value_55 = value_54
        value_56 = local_t2p_l114_c1b047f1d0_3
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "_zod", True)
        local_t2p_l125_dfc203f750_57 = value_57
        value_59 = local_t2p_l116_1b5eaeac14_6
        value_60 = local_t2p_l125_dfc203f750_57
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_59, value_60, True)
        value_62 = local_t2p_l125_dfc203f750_57
        value_63 = value_62
        value_64 = value_63
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "onattach", True)
        local_t2p_l126_a538c967b7_65 = value_65
        value_67 = local_t2p_l126_a538c967b7_65
        value_68 = value_67.tag
        value_69 = value_68 == 0
        value_70 = value_69
        if not value_69:
            value_71 = local_t2p_l126_a538c967b7_65
            value_72 = value_71.tag
            value_73 = value_72 == 1
            value_70 = value_73
        if value_70:
            value_75 = local_t2p_l116_1b5eaeac14_6
            value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
            local_t2p_l127_ca7e0756c7_76 = value_76
            value_78 = "onattach"
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
            local_t2p_l128_3a025aedb1_79 = value_79
            value_81 = _Vector([], 0)
            local_t2p_l129_56603719a4_81 = _Cell(value_81)
            value_83 = local_t2p_l129_56603719a4_81
            value_84 = value_83
            value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_84, True)
            local_t2p_l130_57da4bd172_85 = value_85
            value_87 = local_t2p_l127_ca7e0756c7_76
            value_88 = local_t2p_l128_3a025aedb1_79
            value_89 = local_t2p_l130_57da4bd172_85
            value_90 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_87, value_88, value_89, True, True)
            value_91 = local_t2p_l130_57da4bd172_85
            value_92 = value_91
            value_93 = value_92
            value_74 = value_93
        else:
            value_94 = local_t2p_l126_a538c967b7_65
            value_74 = value_94
        value_95 = value_74
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_96
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb(state, local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1, local_t2p_l480_3616a0eccc_2, local_t2p_l481_b96326ab50_3, local_t2p_l482_951451dd01_4, local_t2p_l483_22f2ebc3d5_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb"
    if not _by_value:
        local_t2p_l478_ae37251f97_0 = local_t2p_l478_ae37251f97_0._value if not local_t2p_l478_ae37251f97_0._state else local_t2p_l478_ae37251f97_0.get()
        local_t2p_l479_05409d6a8c_1 = local_t2p_l479_05409d6a8c_1._value if not local_t2p_l479_05409d6a8c_1._state else local_t2p_l479_05409d6a8c_1.get()
        local_t2p_l483_22f2ebc3d5_5 = local_t2p_l483_22f2ebc3d5_5._value if not local_t2p_l483_22f2ebc3d5_5._state else local_t2p_l483_22f2ebc3d5_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "input", False, True)
        local_t2p_l484_6f79ce13b2_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "size", False, True)
        local_t2p_l485_5c45851d91_9 = value_9
        value_11 = local_t2p_l484_6f79ce13b2_7
        value_12 = local_t2p_l483_22f2ebc3d5_5
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "value", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13, True)
        value_15 = local_t2p_l485_5c45851d91_9
        value_16 = local_t2p_l484_6f79ce13b2_7
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "size", True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_18, True)
        value_20 = local_t2p_l485_5c45851d91_9
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = local_t2p_l479_05409d6a8c_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "minimum", True)
        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_21, value_23, "Ge", True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_28
        else:
            pass
        value_29 = local_t2p_l483_22f2ebc3d5_5
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "issues", True)
        local_t2p_l486_cac44bebe9_30 = value_30
        value_32 = local_t2p_l486_cac44bebe9_30
        value_33 = "push"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l487_b0a398fc1c_35 = value_35
        value_37 = local_t2p_l486_cac44bebe9_30
        value_38 = local_t2p_l487_b0a398fc1c_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l488_78b76163f2_39 = value_39
        value_41 = local_t2p_l488_78b76163f2_39
        value_42 = local_t2p_l486_cac44bebe9_30
        value_43 = local_t2p_l487_b0a398fc1c_35
        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l489_42336b02b8_44 = value_44
        value_46 = local_t2p_l489_42336b02b8_44
        value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_47, True)
        local_t2p_l490_58e23165ad_48 = value_48
        value_50 = local_t2p_l490_58e23165ad_48
        value_51 = "getSizableOrigin"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l491_126243e8fb_53 = value_53
        value_55 = local_t2p_l490_58e23165ad_48
        value_56 = local_t2p_l491_126243e8fb_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l492_e3178678e3_57 = value_57
        value_59 = local_t2p_l492_e3178678e3_57
        value_60 = local_t2p_l490_58e23165ad_48
        value_61 = local_t2p_l491_126243e8fb_53
        value_62 = local_t2p_l484_6f79ce13b2_7
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l493_fa8f39ed4f_65 = _Cell(value_65)
        value_67 = local_t2p_l493_fa8f39ed4f_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_68, True)
        value_70 = value_69
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "origin", value_70, True)
        value_72 = local_t2p_l489_42336b02b8_44
        value_73 = "too_small"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "code", value_74, True)
        value_76 = local_t2p_l489_42336b02b8_44
        value_77 = local_t2p_l479_05409d6a8c_1
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "minimum", True)
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "minimum", value_78, True)
        value_80 = local_t2p_l489_42336b02b8_44
        value_81 = True
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_80, "inclusive", value_82, True)
        value_84 = local_t2p_l489_42336b02b8_44
        value_85 = local_t2p_l484_6f79ce13b2_7
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_84, "input", value_86, True)
        value_88 = local_t2p_l489_42336b02b8_44
        value_89 = local_t2p_l478_ae37251f97_0
        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "inst", value_89, True)
        value_91 = local_t2p_l489_42336b02b8_44
        value_92 = local_t2p_l479_05409d6a8c_1
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, "abort", True)
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
        value_95 = not (value_94)
        value_96 = value_95
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
        value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_91, "continue", value_97, True)
        value_99 = local_t2p_l489_42336b02b8_44
        value_100 = value_99
        value_101 = _Cell(value_100)
        value_102 = _Vector([value_101], 1)
        local_t2p_l494_ab787e6efb_102 = _Cell(value_102)
        value_104 = local_t2p_l494_ab787e6efb_102
        value_105 = value_104
        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_105, True)
        value_107 = value_106
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_108
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c = False
def fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c(state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2, local_t2p_l920_69fd72e8f7_3, local_t2p_l921_7b8cf40a5a_4, local_t2p_l922_ec6882db8b_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c"
    if not _by_value:
        local_t2p_l917_2f1829726b_0 = local_t2p_l917_2f1829726b_0._value if not local_t2p_l917_2f1829726b_0._state else local_t2p_l917_2f1829726b_0.get()
        local_t2p_l918_0317907e44_1 = local_t2p_l918_0317907e44_1._value if not local_t2p_l918_0317907e44_1._state else local_t2p_l918_0317907e44_1.get()
        local_t2p_l922_ec6882db8b_5 = local_t2p_l922_ec6882db8b_5._value if not local_t2p_l922_ec6882db8b_5._state else local_t2p_l922_ec6882db8b_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c = True
    try:
        value_7 = local_t2p_l922_ec6882db8b_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "value", True)
        local_t2p_l923_8eaca52f49_8 = value_8
        value_10 = local_t2p_l923_8eaca52f49_8
        value_11 = "startsWith"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l924_90476d8159_13 = value_13
        value_15 = local_t2p_l923_8eaca52f49_8
        value_16 = local_t2p_l924_90476d8159_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l925_62f5dd8f2e_17 = value_17
        value_19 = local_t2p_l925_62f5dd8f2e_17
        value_20 = local_t2p_l923_8eaca52f49_8
        value_21 = local_t2p_l924_90476d8159_13
        value_22 = local_t2p_l918_0317907e44_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "prefix", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l926_b296909323_25 = _Cell(value_25)
        value_27 = local_t2p_l926_b296909323_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l922_ec6882db8b_5
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "issues", True)
        local_t2p_l927_7bd715d3ff_34 = value_34
        value_36 = local_t2p_l927_7bd715d3ff_34
        value_37 = "push"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l928_9ea648a8e3_39 = value_39
        value_41 = local_t2p_l927_7bd715d3ff_34
        value_42 = local_t2p_l928_9ea648a8e3_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l929_04d031ed53_43 = value_43
        value_45 = local_t2p_l929_04d031ed53_43
        value_46 = local_t2p_l927_7bd715d3ff_34
        value_47 = local_t2p_l928_9ea648a8e3_39
        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l930_8fc8a77fd2_48 = value_48
        value_50 = local_t2p_l930_8fc8a77fd2_48
        value_51 = "string"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "origin", value_52, True)
        value_54 = local_t2p_l930_8fc8a77fd2_48
        value_55 = "invalid_format"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, "code", value_56, True)
        value_58 = local_t2p_l930_8fc8a77fd2_48
        value_59 = "starts_with"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, "format", value_60, True)
        value_62 = local_t2p_l930_8fc8a77fd2_48
        value_63 = local_t2p_l918_0317907e44_1
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "prefix", True)
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_62, "prefix", value_64, True)
        value_66 = local_t2p_l930_8fc8a77fd2_48
        value_67 = local_t2p_l922_ec6882db8b_5
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "value", True)
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_66, "input", value_68, True)
        value_70 = local_t2p_l930_8fc8a77fd2_48
        value_71 = local_t2p_l917_2f1829726b_0
        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, "inst", value_71, True)
        value_73 = local_t2p_l930_8fc8a77fd2_48
        value_74 = local_t2p_l918_0317907e44_1
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "abort", True)
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
        value_77 = not (value_76)
        value_78 = value_77
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "continue", value_79, True)
        value_81 = local_t2p_l930_8fc8a77fd2_48
        value_82 = value_81
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_83], 1)
        local_t2p_l931_ee078de018_84 = _Cell(value_84)
        value_86 = local_t2p_l931_ee078de018_84
        value_87 = value_86
        value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_87, True)
        value_89 = value_88
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_90
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "numericOriginMap", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckProperty", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
