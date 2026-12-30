# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed, unit_eb8db7198736
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_d as unit_eb8db7198736
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed = True
    try:
        value_4 = local_t2p_l23_70c7383ef8_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l24_80c640f929_1
        value_7 = unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_me_b908c1c24c(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592, unit_22183e80031a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592 = True
    try:
        value_3 = local_t2p_l80_57d75c6e32_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "issues_941", "issues", False, True)
        value_5 = local_t2p_l80_57d75c6e32_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "id_1075", "id", False, True)
        value_7 = local_t2p_l80_57d75c6e32_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "entry_1118", "entry", False, True)
        value_9 = local_t2p_l80_57d75c6e32_1
        value_10 = local_t2p_l79_e582939d8a_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c(state, capture0, _Cell(argument1))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4f86e784e9 = False
def fn_vendor_loader_src_config_group_ts_t2p_fn_4f86e784e9(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3, local_t2p_l118_0f6ac37989_4, local_t2p_l119_ee62bc8e3f_5, local_t2p_l120_83e9545801_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_fn_4f86e784e9"
    if not _by_value:
        local_t2p_l115_7d3eede67d_1 = local_t2p_l115_7d3eede67d_1._value if not local_t2p_l115_7d3eede67d_1._state else local_t2p_l115_7d3eede67d_1.get()
        local_t2p_l116_1b5eaeac14_2 = local_t2p_l116_1b5eaeac14_2._value if not local_t2p_l116_1b5eaeac14_2._state else local_t2p_l116_1b5eaeac14_2.get()
        local_t2p_l120_83e9545801_6 = local_t2p_l120_83e9545801_6._value if not local_t2p_l120_83e9545801_6._state else local_t2p_l120_83e9545801_6.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4f86e784e9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4f86e784e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4f86e784e9 = True
    try:
        value_8 = local_t2p_l115_7d3eede67d_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "tree", True)
        local_t2p_l121_e79894b9e9_9 = value_9
        value_11 = local_t2p_l121_e79894b9e9_9
        value_12 = "getLocation"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l122_6062ad4e09_14 = value_14
        value_16 = local_t2p_l121_e79894b9e9_9
        value_17 = local_t2p_l122_6062ad4e09_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l123_b768544202_18 = value_18
        value_20 = local_t2p_l123_b768544202_18
        value_21 = local_t2p_l121_e79894b9e9_9
        value_22 = local_t2p_l122_6062ad4e09_14
        value_23 = local_t2p_l116_1b5eaeac14_2
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l120_83e9545801_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l124_90f030d837_28 = _Cell(value_28)
        value_30 = local_t2p_l124_90f030d837_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_31, True)
        value_33 = value_32
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_me_4da6cf9bcd = False
def fn_vendor_loader_src_config_group_ts_t2p_me_4da6cf9bcd(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_me_4da6cf9bcd"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l134_a802cd0be7_2 = local_t2p_l134_a802cd0be7_2._value if not local_t2p_l134_a802cd0be7_2._state else local_t2p_l134_a802cd0be7_2.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_me_4da6cf9bcd, unit_22183e80031a, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_me_4da6cf9bcd:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_me_4da6cf9bcd = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        local_t2p_l136_ae846fa7aa_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", False, True)
        local_t2p_l137_81d478ef98_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l138_ca7e7b6362_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "frames", False, True)
        local_t2p_l139_5521bc3a57_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "locate", False, True)
        local_t2p_l140_e536a2cffc_13 = value_13
        value_15 = local_t2p_l136_ae846fa7aa_5
        value_16 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_16, "EntryValidationError", "EntryValidationError", True)
        value_18 = local_t2p_l135_096085a258_3
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l141_870182163f_20 = _Cell(value_20)
        value_22 = local_t2p_l141_870182163f_20
        value_23 = value_22
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_17, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_24, True)
        value_26 = local_t2p_l137_81d478ef98_7
        value_27 = local_t2p_l134_a802cd0be7_2
        local_t2p_l142_7614050236_27 = value_27
        value_29 = local_t2p_l142_7614050236_27
        value_30 = value_29.tag
        value_31 = value_30 == 0
        value_32 = value_31
        if not value_31:
            value_33 = local_t2p_l142_7614050236_27
            value_34 = value_33.tag
            value_35 = value_34 == 1
            value_32 = value_35
        if value_32:
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_36 = value_37
        else:
            value_38 = local_t2p_l142_7614050236_27
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "id", True)
            value_36 = value_39
        value_40 = value_36
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_40, True)
        value_42 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_42, "isNullable", "isNullable", True)
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_45 = local_t2p_l137_81d478ef98_7
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l143_6d81c35155_48 = _Cell(value_48)
        value_50 = local_t2p_l143_6d81c35155_48
        value_51 = value_50
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_51, "isNullable", True, True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
        if value_53:
            value_54 = local_t2p_l136_ae846fa7aa_5
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            return value_55
        else:
            pass
        value_56 = local_t2p_l138_ca7e7b6362_9
        value_57 = local_t2p_l133_93c8fd8dd5_1
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "tree", True)
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "store", True)
        value_60 = local_t2p_l137_81d478ef98_7
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
        value_62 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_59, value_61, True)
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_62, True)
        value_64 = local_t2p_l138_ca7e7b6362_9
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
        if value_66:
            value_67 = local_t2p_l133_93c8fd8dd5_1
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "tree", True)
            value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "store", True)
            value_70 = local_t2p_l137_81d478ef98_7
            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
            value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_69, value_71, True, True)
            value_73 = value_72
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
            value_75 = local_t2p_l138_ca7e7b6362_9
            value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "fiber", True)
            local_t2p_l144_afba9a0f90_77 = value_77
            value_79 = local_t2p_l144_afba9a0f90_77
            value_80 = value_79.tag
            value_81 = value_80 == 0
            value_82 = value_81
            if not value_81:
                value_83 = local_t2p_l144_afba9a0f90_77
                value_84 = value_83.tag
                value_85 = value_84 == 1
                value_82 = value_85
            if value_82:
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_86 = value_87
            else:
                value_88 = local_t2p_l144_afba9a0f90_77
                local_t2p_l145_0cd52f4c23_88 = value_88
                value_90 = local_t2p_l145_0cd52f4c23_88
                value_91 = "dispose"
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_90, value_92, True)
                local_t2p_l146_e0c98ecf34_93 = value_93
                value_95 = local_t2p_l145_0cd52f4c23_88
                value_96 = local_t2p_l146_e0c98ecf34_93
                value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_95, value_96, True)
                local_t2p_l147_f90dc91665_97 = value_97
                value_99 = local_t2p_l147_f90dc91665_97
                value_100 = local_t2p_l145_0cd52f4c23_88
                value_101 = local_t2p_l146_e0c98ecf34_93
                value_102 = _Vector([], 0)
                local_t2p_l148_6d4368a803_102 = _Cell(value_102)
                value_104 = local_t2p_l148_6d4368a803_102
                value_105 = value_104
                value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_99, value_100, value_101, value_105, True)
                value_107 = value_106
                value_86 = value_107
            value_108 = value_86
            value_109 = local_t2p_l133_93c8fd8dd5_1
            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "context", True)
            local_t2p_l149_a3697c3e83_110 = value_110
            value_112 = local_t2p_l149_a3697c3e83_110
            value_113 = "emit"
            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
            value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_112, value_114, True)
            local_t2p_l150_e87f8ce08f_115 = value_115
            value_117 = local_t2p_l149_a3697c3e83_110
            value_118 = local_t2p_l150_e87f8ce08f_115
            value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_117, value_118, True)
            local_t2p_l151_9fc4f6207a_119 = value_119
            value_121 = local_t2p_l151_9fc4f6207a_119
            value_122 = local_t2p_l149_a3697c3e83_110
            value_123 = local_t2p_l150_e87f8ce08f_115
            value_124 = "loader/partial-dispose"
            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
            value_126 = _Cell(value_125)
            value_127 = local_t2p_l138_ca7e7b6362_9
            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
            value_129 = _Cell(value_128)
            value_130 = local_t2p_l138_ca7e7b6362_9
            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
            value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "options", True)
            value_133 = _Cell(value_132)
            value_134 = False
            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
            value_136 = _Cell(value_135)
            value_137 = _Vector([value_126, value_129, value_133, value_136], 4)
            local_t2p_l152_3241db987f_137 = _Cell(value_137)
            value_139 = local_t2p_l152_3241db987f_137
            value_140 = value_139
            value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_122, value_123, value_140, True)
            value_142 = value_141
        else:
            pass
        value_143 = local_t2p_l139_5521bc3a57_11
        value_144 = local_t2p_l133_93c8fd8dd5_1
        local_t2p_l153_32630c5be0_144 = value_144
        value_146 = local_t2p_l153_32630c5be0_144
        value_147 = "getOuterStack"
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
        value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_146, value_148, True)
        local_t2p_l154_d6377fcd0c_149 = value_149
        value_151 = local_t2p_l153_32630c5be0_144
        value_152 = local_t2p_l154_d6377fcd0c_149
        value_153 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_151, value_152, True)
        local_t2p_l155_a896252f35_153 = value_153
        value_155 = local_t2p_l155_a896252f35_153
        value_156 = local_t2p_l153_32630c5be0_144
        value_157 = local_t2p_l154_d6377fcd0c_149
        value_158 = local_t2p_l137_81d478ef98_7
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = _Cell(value_159)
        value_161 = _Vector([value_160], 1)
        local_t2p_l156_cfe87aebb9_161 = _Cell(value_161)
        value_163 = local_t2p_l156_cfe87aebb9_161
        value_164 = value_163
        value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_155, value_156, value_157, value_164, True)
        value_166 = value_165
        value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_166, True)
        value_168 = local_t2p_l139_5521bc3a57_11
        value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168, True)
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, "length", True)
        value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_170, True)
        value_172 = not (value_171)
        value_173 = value_172
        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_173,))
        value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_174, True)
        if value_175:
            value_176 = local_t2p_l136_ae846fa7aa_5
            value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
            return value_177
        else:
            pass
        value_178 = local_t2p_l140_e536a2cffc_13
        value_179 = local_t2p_l132_5f21fb8a24_0
        value_180 = _Cell(value_179)
        value_181 = local_t2p_l133_93c8fd8dd5_1
        value_182 = _Cell(value_181)
        value_183 = local_t2p_l137_81d478ef98_7
        value_184 = _Cell(value_183)
        def value_185(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_186 = capture0._value if not capture0._state else capture0.get()
                value_187 = _Cell(value_186)
                value_188 = capture1._value if not capture1._state else capture1.get()
                value_189 = _storage._copy_e18b50ad06c684(value_188, True)
                value_190 = _Cell(value_189)
                value_191 = capture2._value if not capture2._state else capture2.get()
                value_192 = _Cell(value_191)
                return value_185(value_187, value_190, value_192)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82), (state, capture0, capture1, capture2,))
        value_193 = value_185(value_180, value_182, value_184)
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "locate", 1.0, "", False, True, value_193, True)
        value_195 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_178, value_194, True)
        value_196 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_196 = value_196._value if not value_196._state else value_196.get()
        value_197 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_196, "relocate", "relocate", True)
        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_199 = local_t2p_l136_ae846fa7aa_5
        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199, True)
        value_201 = _Cell(value_200)
        value_202 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_202 = value_202._value if not value_202._state else value_202.get()
        value_203 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_202, "formatIssues", "formatIssues", True)
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_205 = "invalid entry options"
        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
        value_207 = _Cell(value_206)
        value_208 = local_t2p_l135_096085a258_3
        value_209 = _Cell(value_208)
        value_210 = local_t2p_l140_e536a2cffc_13
        value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210, True)
        value_212 = _Cell(value_211)
        value_213 = _Vector([value_207, value_209, value_212], 3)
        local_t2p_l157_50fb04dc1b_213 = _Cell(value_213)
        value_215 = local_t2p_l157_50fb04dc1b_213
        value_216 = value_215
        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_203, value_204, value_216, "formatIssues", True, True)
        value_218 = _Cell(value_217)
        value_219 = local_t2p_l139_5521bc3a57_11
        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
        value_221 = _Cell(value_220)
        value_222 = _Vector([value_201, value_218, value_221], 3)
        local_t2p_l158_d72a5b5a82_222 = _Cell(value_222)
        value_224 = local_t2p_l158_d72a5b5a82_222
        value_225 = value_224
        value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_197, value_198, value_225, "relocate", True, True)
        value_227 = local_t2p_l136_ae846fa7aa_5
        value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227, True)
        return value_228
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_229
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, local_t2p_l273_599ca134c8_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204"
    if not _by_value:
        local_t2p_l270_e75ef8568a_0 = local_t2p_l270_e75ef8568a_0._value if not local_t2p_l270_e75ef8568a_0._state else local_t2p_l270_e75ef8568a_0.get()
        local_t2p_l271_bf8de92c10_1 = local_t2p_l271_bf8de92c10_1._value if not local_t2p_l271_bf8de92c10_1._state else local_t2p_l271_bf8de92c10_1.get()
        local_t2p_l272_de3e04135b_2 = local_t2p_l272_de3e04135b_2._value if not local_t2p_l272_de3e04135b_2._state else local_t2p_l272_de3e04135b_2.get()
        local_t2p_l273_599ca134c8_3 = local_t2p_l273_599ca134c8_3._value if not local_t2p_l273_599ca134c8_3._state else local_t2p_l273_599ca134c8_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204, unit_22183e80031a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204 = True
    try:
        value_5 = local_t2p_l273_599ca134c8_3
        value_6 = local_t2p_l273_599ca134c8_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "id_3659", value_7, True)
        value_9 = local_t2p_l273_599ca134c8_3
        value_10 = local_t2p_l270_e75ef8568a_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l271_bf8de92c10_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l272_de3e04135b_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0"
    if not _by_value:
        local_t2p_l304_f7bf752b09_0 = local_t2p_l304_f7bf752b09_0._value if not local_t2p_l304_f7bf752b09_0._state else local_t2p_l304_f7bf752b09_0.get()
        local_t2p_l305_b60955803d_1 = local_t2p_l305_b60955803d_1._value if not local_t2p_l305_b60955803d_1._state else local_t2p_l305_b60955803d_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0, unit_a08a743a62ea, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0 = True
    try:
        value_3 = local_t2p_l305_b60955803d_1
        value_4 = local_t2p_l305_b60955803d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "newMap_3425", value_5, True)
        value_7 = local_t2p_l305_b60955803d_1
        value_8 = local_t2p_l304_f7bf752b09_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4d982ca864 = False
def fn_vendor_loader_src_config_group_ts_t2p_fn_4d982ca864(state, local_t2p_l416_80449e707c_0, local_t2p_l417_d86c330bbb_1, local_t2p_l418_86f5d81ddc_2, local_t2p_l419_2e543eb58d_3, local_t2p_l420_2323411c5e_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_fn_4d982ca864"
    if not _by_value:
        local_t2p_l417_d86c330bbb_1 = local_t2p_l417_d86c330bbb_1._value if not local_t2p_l417_d86c330bbb_1._state else local_t2p_l417_d86c330bbb_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4d982ca864, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4d982ca864:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_4d982ca864 = True
    try:
        value_6 = local_t2p_l417_d86c330bbb_1
        local_t2p_l421_8683cd7679_6 = value_6
        value_8 = local_t2p_l421_8683cd7679_6
        value_9 = "stop"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l422_e0d8907585_11 = value_11
        value_13 = local_t2p_l421_8683cd7679_6
        value_14 = local_t2p_l422_e0d8907585_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l423_fc274b76e1_15 = value_15
        value_17 = local_t2p_l423_fc274b76e1_15
        value_18 = local_t2p_l421_8683cd7679_6
        value_19 = local_t2p_l422_e0d8907585_11
        value_20 = _Vector([], 0)
        local_t2p_l424_7b20a309d4_20 = _Cell(value_20)
        value_22 = local_t2p_l424_7b20a309d4_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef = False
def fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef, unit_4851991deb95
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_group_ts_Group__5db8eb8afe
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
