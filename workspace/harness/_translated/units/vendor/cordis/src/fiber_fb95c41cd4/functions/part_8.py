# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5 = False
def fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5"
    if not _by_value:
        local_t2p_l21_5df930dc86_3 = local_t2p_l21_5df930dc86_3._value if not local_t2p_l21_5df930dc86_3._state else local_t2p_l21_5df930dc86_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l22_ac72df1520_5 = value_5
        value_7 = local_t2p_l22_ac72df1520_5
        value_8 = local_t2p_l21_5df930dc86_3
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_10 = _Cell(value_10)
        value_12 = local_t2p_l23_70c7383ef8_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_13, "dispose", True, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_14, True)
        value_16 = state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, "effectInertia", True)
        local_t2p_l24_80c640f929_17 = value_17
        value_19 = local_t2p_l24_80c640f929_17
        value_20 = "get"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l25_e68f9c066f_22 = value_22
        value_24 = local_t2p_l24_80c640f929_17
        value_25 = local_t2p_l25_e68f9c066f_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l26_3953cfda15_26 = value_26
        value_28 = local_t2p_l26_3953cfda15_26
        value_29 = local_t2p_l24_80c640f929_17
        value_30 = local_t2p_l25_e68f9c066f_22
        value_31 = local_t2p_l21_5df930dc86_3
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l27_bbe1d21ecf_33 = _Cell(value_33)
        value_35 = local_t2p_l27_bbe1d21ecf_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
        value_38 = value_37
        local_t2p_l28_fa5f01525c_38 = value_38
        value_40 = local_t2p_l28_fa5f01525c_38
        value_41 = value_40.tag
        value_42 = value_41 == 0
        value_43 = value_42
        if not value_42:
            value_44 = local_t2p_l28_fa5f01525c_38
            value_45 = value_44.tag
            value_46 = value_45 == 1
            value_43 = value_46
        if value_43:
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_47 = value_48
        else:
            value_49 = local_t2p_l28_fa5f01525c_38
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_51 = _Vector([], 0)
            local_t2p_l29_4c5d1997b2_51 = _Cell(value_51)
            value_53 = local_t2p_l29_4c5d1997b2_51
            value_54 = value_53
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_54, "", False, True)
            value_47 = value_55
        value_56 = value_47
        local_t2p_l30_f4b3324412_56 = value_56
        value_58 = local_t2p_l30_f4b3324412_56
        value_59 = value_58.tag
        value_60 = value_59 == 0
        value_61 = value_60
        if not value_60:
            value_62 = local_t2p_l30_f4b3324412_56
            value_63 = value_62.tag
            value_64 = value_63 == 1
            value_61 = value_64
        if value_61:
            value_66 = local_t2p_l22_ac72df1520_5
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
            value_65 = value_67
        else:
            value_68 = local_t2p_l30_f4b3324412_56
            value_65 = value_68
        value_69 = value_65
        return value_69
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1(state, local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3, local_t2p_l213_82c75efeee_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1"
    if not _by_value:
        local_t2p_l209_724b6680cc_0 = local_t2p_l209_724b6680cc_0._value if not local_t2p_l209_724b6680cc_0._state else local_t2p_l209_724b6680cc_0.get()
        local_t2p_l210_0f00f135c2_1 = local_t2p_l210_0f00f135c2_1._value if not local_t2p_l210_0f00f135c2_1._state else local_t2p_l210_0f00f135c2_1.get()
        local_t2p_l211_804722c2e7_2 = local_t2p_l211_804722c2e7_2._value if not local_t2p_l211_804722c2e7_2._state else local_t2p_l211_804722c2e7_2.get()
        local_t2p_l213_82c75efeee_4 = local_t2p_l213_82c75efeee_4._value if not local_t2p_l213_82c75efeee_4._state else local_t2p_l213_82c75efeee_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1, unit_51fda80c043a, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1 = True
    try:
        value_6 = local_t2p_l209_724b6680cc_0
        value_7 = local_t2p_l213_82c75efeee_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l210_0f00f135c2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l211_804722c2e7_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l213_82c75efeee_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00(state, local_t2p_l260_14554628c3_0, local_t2p_l261_2cf8e99793_1, local_t2p_l262_1a84a42345_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00"
    if not _by_value:
        local_t2p_l260_14554628c3_0 = local_t2p_l260_14554628c3_0._value if not local_t2p_l260_14554628c3_0._state else local_t2p_l260_14554628c3_0.get()
        local_t2p_l261_2cf8e99793_1 = local_t2p_l261_2cf8e99793_1._value if not local_t2p_l261_2cf8e99793_1._state else local_t2p_l261_2cf8e99793_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00, unit_7d0fb497d195
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00 = True
    try:
        value_4 = local_t2p_l260_14554628c3_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l261_2cf8e99793_1
        value_7 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4(state, local_t2p_l327_e6eb69a503_0, local_t2p_l328_670452ffce_1, local_t2p_l329_66e44cccec_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4"
    if not _by_value:
        local_t2p_l327_e6eb69a503_0 = local_t2p_l327_e6eb69a503_0._value if not local_t2p_l327_e6eb69a503_0._state else local_t2p_l327_e6eb69a503_0.get()
        local_t2p_l328_670452ffce_1 = local_t2p_l328_670452ffce_1._value if not local_t2p_l328_670452ffce_1._state else local_t2p_l328_670452ffce_1.get()
        local_t2p_l329_66e44cccec_2 = local_t2p_l329_66e44cccec_2._value if not local_t2p_l329_66e44cccec_2._state else local_t2p_l329_66e44cccec_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4, unit_232313f05355, unit_3d0c4d3b503e, unit_46d50e75275d, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", False, True)
        local_t2p_l330_a7a556d2e6_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "execution", False, True)
        local_t2p_l331_04a0b96ad3_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "promise", False, True)
        local_t2p_l332_2e8e5cea2c_8 = value_8
        value_10 = local_t2p_l330_a7a556d2e6_4
        value_11 = local_t2p_l328_670452ffce_1
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "ctx", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "fiber", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_13, True)
        value_15 = local_t2p_l330_a7a556d2e6_4
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        local_t2p_l333_c4a0bbdee7_16 = value_16
        value_18 = local_t2p_l333_c4a0bbdee7_16
        value_19 = "assertLive"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l334_b526001ead_21 = value_21
        value_23 = local_t2p_l333_c4a0bbdee7_16
        value_24 = local_t2p_l334_b526001ead_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l335_a902c26e78_25 = value_25
        value_27 = local_t2p_l335_a902c26e78_25
        value_28 = local_t2p_l333_c4a0bbdee7_16
        value_29 = local_t2p_l334_b526001ead_21
        value_30 = _Vector([], 0)
        local_t2p_l336_38fbb941ca_30 = _Cell(value_30)
        value_32 = local_t2p_l336_38fbb941ca_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l331_04a0b96ad3_6
        value_37 = local_t2p_l330_a7a556d2e6_4
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        local_t2p_l337_e2a8cb9c5b_38 = value_38
        value_40 = "_execution"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        local_t2p_l338_73e917c1d2_41 = value_41
        value_43 = local_t2p_l337_e2a8cb9c5b_38
        value_44 = local_t2p_l338_73e917c1d2_41
        value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_43, value_44, True)
        local_t2p_l339_697156627f_45 = value_45
        value_47 = local_t2p_l339_697156627f_45
        value_48 = value_47.tag
        value_49 = value_48 == 0
        value_50 = value_49
        if not value_49:
            value_51 = local_t2p_l339_697156627f_45
            value_52 = value_51.tag
            value_53 = value_52 == 1
            value_50 = value_53
        if value_50:
            value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l340_8671252379_55 = value_55
            value_57 = local_t2p_l340_8671252379_55
            value_58 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_59 = _Vector([], 0)
            local_t2p_l341_e05c5baa67_59 = _Cell(value_59)
            value_61 = local_t2p_l341_e05c5baa67_59
            value_62 = value_61
            value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_58, value_62, True)
            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "tasks", value_63, True)
            value_65 = local_t2p_l340_8671252379_55
            value_66 = value_65
            local_t2p_l342_b343c6b969_66 = value_66
            value_68 = local_t2p_l337_e2a8cb9c5b_38
            value_69 = local_t2p_l338_73e917c1d2_41
            value_70 = local_t2p_l342_b343c6b969_66
            value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_69, value_70, True, True)
            value_72 = local_t2p_l342_b343c6b969_66
            value_73 = value_72
            value_54 = value_73
        else:
            value_74 = local_t2p_l339_697156627f_45
            value_54 = value_74
        value_75 = value_54
        value_76 = value_75
        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_76, True)
        value_78 = local_t2p_l332_2e8e5cea2c_8
        value_79 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l343_a5205c3b57_79 = value_79
        value_81 = local_t2p_l343_a5205c3b57_79
        value_82 = "resolve"
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
        value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_81, value_83, True)
        local_t2p_l344_14dfc5db96_84 = value_84
        value_86 = local_t2p_l343_a5205c3b57_79
        value_87 = local_t2p_l344_14dfc5db96_84
        value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_86, value_87, True)
        local_t2p_l345_3f7dd99a61_88 = value_88
        value_90 = local_t2p_l345_3f7dd99a61_88
        value_91 = local_t2p_l343_a5205c3b57_79
        value_92 = local_t2p_l344_14dfc5db96_84
        value_93 = local_t2p_l329_66e44cccec_2
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_95 = _Vector([], 0)
        local_t2p_l346_6915abd1f2_95 = _Cell(value_95)
        value_97 = local_t2p_l346_6915abd1f2_95
        value_98 = value_97
        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_93, value_94, value_98, "callback", True, True)
        value_100 = _Cell(value_99)
        value_101 = _Vector([value_100], 1)
        local_t2p_l347_8684e3be51_101 = _Cell(value_101)
        value_103 = local_t2p_l347_8684e3be51_101
        value_104 = value_103
        value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_90, value_91, value_92, value_104, True)
        value_106 = value_105
        local_t2p_l348_5ae7dcd2e8_106 = value_106
        value_108 = local_t2p_l348_5ae7dcd2e8_106
        value_109 = "finally"
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
        value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_108, value_110, True)
        local_t2p_l349_5e2d6d5316_111 = value_111
        value_113 = local_t2p_l348_5ae7dcd2e8_106
        value_114 = local_t2p_l349_5e2d6d5316_111
        value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_113, value_114, True)
        local_t2p_l350_8dda48208b_115 = value_115
        value_117 = local_t2p_l350_8dda48208b_115
        value_118 = local_t2p_l348_5ae7dcd2e8_106
        value_119 = local_t2p_l349_5e2d6d5316_111
        value_120 = local_t2p_l327_e6eb69a503_0
        value_121 = _Cell(value_120)
        value_122 = local_t2p_l331_04a0b96ad3_6
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l332_2e8e5cea2c_8
        value_125 = _Cell(value_124)
        def value_126(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_127 = capture0._value if not capture0._state else capture0.get()
                value_128 = _Cell(value_127)
                value_129 = capture1._value if not capture1._state else capture1.get()
                value_130 = _Cell(value_129)
                value_131 = capture2._value if not capture2._state else capture2.get()
                value_132 = _Cell(value_131)
                return value_126(value_128, value_130, value_132)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f), (state, capture0, capture1, capture2,))
        value_133 = value_126(value_121, value_123, value_125)
        value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_133, True)
        value_135 = _Cell(value_134)
        value_136 = _Vector([value_135], 1)
        local_t2p_l351_b2d5fd1391_136 = _Cell(value_136)
        value_138 = local_t2p_l351_b2d5fd1391_136
        value_139 = value_138
        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_117, value_118, value_119, value_139, True)
        value_141 = value_140
        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_141, True)
        value_143 = local_t2p_l331_04a0b96ad3_6
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "tasks", True)
        local_t2p_l352_a99d0414e6_145 = value_145
        value_147 = local_t2p_l352_a99d0414e6_145
        value_148 = "add"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_147, value_149, True)
        local_t2p_l353_e7ab0aad91_150 = value_150
        value_152 = local_t2p_l352_a99d0414e6_145
        value_153 = local_t2p_l353_e7ab0aad91_150
        value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_152, value_153, True)
        local_t2p_l354_3cc7795cc5_154 = value_154
        value_156 = local_t2p_l354_3cc7795cc5_154
        value_157 = local_t2p_l352_a99d0414e6_145
        value_158 = local_t2p_l353_e7ab0aad91_150
        value_159 = local_t2p_l332_2e8e5cea2c_8
        value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
        value_161 = _Cell(value_160)
        value_162 = _Vector([value_161], 1)
        local_t2p_l355_f589554cb5_162 = _Cell(value_162)
        value_164 = local_t2p_l355_f589554cb5_162
        value_165 = value_164
        value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_156, value_157, value_158, value_165, True)
        value_167 = value_166
        value_168 = local_t2p_l332_2e8e5cea2c_8
        value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168, True)
        return value_169
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_170
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4, local_t2p_l389_3da7494dc8_5, local_t2p_l390_a7b6cdc305_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86"
    if not _by_value:
        local_t2p_l384_0b8bfe78f7_0 = local_t2p_l384_0b8bfe78f7_0._value if not local_t2p_l384_0b8bfe78f7_0._state else local_t2p_l384_0b8bfe78f7_0.get()
        local_t2p_l385_56d5c46ce1_1 = local_t2p_l385_56d5c46ce1_1._value if not local_t2p_l385_56d5c46ce1_1._state else local_t2p_l385_56d5c46ce1_1.get()
        local_t2p_l386_24bcf44e94_2 = local_t2p_l386_24bcf44e94_2._value if not local_t2p_l386_24bcf44e94_2._state else local_t2p_l386_24bcf44e94_2.get()
        local_t2p_l387_4172b1a838_3 = local_t2p_l387_4172b1a838_3._value if not local_t2p_l387_4172b1a838_3._state else local_t2p_l387_4172b1a838_3.get()
        local_t2p_l388_6f31287587_4 = local_t2p_l388_6f31287587_4._value if not local_t2p_l388_6f31287587_4._state else local_t2p_l388_6f31287587_4.get()
        local_t2p_l389_3da7494dc8_5 = local_t2p_l389_3da7494dc8_5._value if not local_t2p_l389_3da7494dc8_5._state else local_t2p_l389_3da7494dc8_5.get()
        local_t2p_l390_a7b6cdc305_6 = local_t2p_l390_a7b6cdc305_6._value if not local_t2p_l390_a7b6cdc305_6._state else local_t2p_l390_a7b6cdc305_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86 = True
    try:
        value_8 = local_t2p_l390_a7b6cdc305_6
        value_9 = True
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_10, True)
        value_12 = local_t2p_l390_a7b6cdc305_6
        value_13 = local_t2p_l384_0b8bfe78f7_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l385_56d5c46ce1_1
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l386_24bcf44e94_2
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l387_4172b1a838_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l388_6f31287587_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l389_3da7494dc8_5
        value_24 = _Cell(value_23)
        def value_25(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                value_31 = capture2._value if not capture2._state else capture2.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                value_34 = capture3._value if not capture3._state else capture3.get()
                value_35 = _Cell(value_34)
                value_36 = capture4._value if not capture4._state else capture4.get()
                value_37 = _Cell(value_36)
                value_38 = capture5._value if not capture5._state else capture5.get()
                value_39 = _Cell(value_38)
                return value_25(value_28, value_30, value_33, value_35, value_37, value_39)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_40 = value_25(value_14, value_16, value_18, value_20, value_22, value_24)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0(state, local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1, local_t2p_l414_2e85eb511f_2, local_t2p_l415_301f0c8f2d_3, local_t2p_l416_80449e707c_4, local_t2p_l417_d86c330bbb_5, local_t2p_l418_86f5d81ddc_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0"
    if not _by_value:
        local_t2p_l412_d6f2a82f83_0 = local_t2p_l412_d6f2a82f83_0._value if not local_t2p_l412_d6f2a82f83_0._state else local_t2p_l412_d6f2a82f83_0.get()
        local_t2p_l413_db0194291d_1 = local_t2p_l413_db0194291d_1._value if not local_t2p_l413_db0194291d_1._state else local_t2p_l413_db0194291d_1.get()
        local_t2p_l414_2e85eb511f_2 = local_t2p_l414_2e85eb511f_2._value if not local_t2p_l414_2e85eb511f_2._state else local_t2p_l414_2e85eb511f_2.get()
        local_t2p_l415_301f0c8f2d_3 = local_t2p_l415_301f0c8f2d_3._value if not local_t2p_l415_301f0c8f2d_3._state else local_t2p_l415_301f0c8f2d_3.get()
        local_t2p_l416_80449e707c_4 = local_t2p_l416_80449e707c_4._value if not local_t2p_l416_80449e707c_4._state else local_t2p_l416_80449e707c_4.get()
        local_t2p_l417_d86c330bbb_5 = local_t2p_l417_d86c330bbb_5._value if not local_t2p_l417_d86c330bbb_5._state else local_t2p_l417_d86c330bbb_5.get()
        local_t2p_l418_86f5d81ddc_6 = local_t2p_l418_86f5d81ddc_6._value if not local_t2p_l418_86f5d81ddc_6._state else local_t2p_l418_86f5d81ddc_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0, unit_46d50e75275d, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0 = True
    try:
        value_8 = local_t2p_l415_301f0c8f2d_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l418_86f5d81ddc_6
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "result_16087", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "value", True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l419_2e543eb58d_15 = _Cell(value_15)
        value_17 = local_t2p_l419_2e543eb58d_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_18, "safeCollect", True, True)
        value_20 = local_t2p_l418_86f5d81ddc_6
        value_21 = local_t2p_l412_d6f2a82f83_0
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l413_db0194291d_1
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l414_2e85eb511f_2
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l415_301f0c8f2d_3
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l416_80449e707c_4
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l417_d86c330bbb_5
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                value_37 = capture1._value if not capture1._state else capture1.get()
                value_38 = _Cell(value_37)
                value_39 = capture2._value if not capture2._state else capture2.get()
                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                value_41 = _Cell(value_40)
                value_42 = capture3._value if not capture3._state else capture3.get()
                value_43 = _Cell(value_42)
                value_44 = capture4._value if not capture4._state else capture4.get()
                value_45 = _Cell(value_44)
                value_46 = capture5._value if not capture5._state else capture5.get()
                value_47 = _Cell(value_46)
                return value_33(value_36, value_38, value_41, value_43, value_45, value_47)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_48 = value_33(value_22, value_24, value_26, value_28, value_30, value_32)
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_48, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8(state, local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, local_t2p_l470_0dc2b312c2_4, local_t2p_l471_c83676c4ec_5, local_t2p_l472_0e053d156a_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8"
    if not _by_value:
        local_t2p_l466_b2a921a891_0 = local_t2p_l466_b2a921a891_0._value if not local_t2p_l466_b2a921a891_0._state else local_t2p_l466_b2a921a891_0.get()
        local_t2p_l467_77efe3b9a4_1 = local_t2p_l467_77efe3b9a4_1._value if not local_t2p_l467_77efe3b9a4_1._state else local_t2p_l467_77efe3b9a4_1.get()
        local_t2p_l468_2160f67ed6_2 = local_t2p_l468_2160f67ed6_2._value if not local_t2p_l468_2160f67ed6_2._state else local_t2p_l468_2160f67ed6_2.get()
        local_t2p_l469_aa49a37ac2_3 = local_t2p_l469_aa49a37ac2_3._value if not local_t2p_l469_aa49a37ac2_3._state else local_t2p_l469_aa49a37ac2_3.get()
        local_t2p_l470_0dc2b312c2_4 = local_t2p_l470_0dc2b312c2_4._value if not local_t2p_l470_0dc2b312c2_4._state else local_t2p_l470_0dc2b312c2_4.get()
        local_t2p_l471_c83676c4ec_5 = local_t2p_l471_c83676c4ec_5._value if not local_t2p_l471_c83676c4ec_5._state else local_t2p_l471_c83676c4ec_5.get()
        local_t2p_l472_0e053d156a_6 = local_t2p_l472_0e053d156a_6._value if not local_t2p_l472_0e053d156a_6._state else local_t2p_l472_0e053d156a_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8, unit_5af20307eeeb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8 = True
    try:
        value_8 = local_t2p_l472_0e053d156a_6
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, "result_16087", "result", False, True)
        value_10 = local_t2p_l472_0e053d156a_6
        value_11 = local_t2p_l466_b2a921a891_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l467_77efe3b9a4_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l468_2160f67ed6_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l469_aa49a37ac2_3
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l470_0dc2b312c2_4
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l471_c83676c4ec_5
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _Cell(value_27)
                value_29 = capture2._value if not capture2._state else capture2.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture3._value if not capture3._state else capture3.get()
                value_33 = _Cell(value_32)
                value_34 = capture4._value if not capture4._state else capture4.get()
                value_35 = _Cell(value_34)
                value_36 = capture5._value if not capture5._state else capture5.get()
                value_37 = _Cell(value_36)
                return value_23(value_26, value_28, value_31, value_33, value_35, value_37)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_38 = value_23(value_12, value_14, value_16, value_18, value_20, value_22)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3, local_t2p_l513_e75f8ec5d5_4, local_t2p_l514_a1b60fd3d9_5, local_t2p_l515_5a7553e71f_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad"
    if not _by_value:
        local_t2p_l509_30ff9f5cf5_0 = local_t2p_l509_30ff9f5cf5_0._value if not local_t2p_l509_30ff9f5cf5_0._state else local_t2p_l509_30ff9f5cf5_0.get()
        local_t2p_l510_f728cb540b_1 = local_t2p_l510_f728cb540b_1._value if not local_t2p_l510_f728cb540b_1._state else local_t2p_l510_f728cb540b_1.get()
        local_t2p_l511_fda375da5f_2 = local_t2p_l511_fda375da5f_2._value if not local_t2p_l511_fda375da5f_2._state else local_t2p_l511_fda375da5f_2.get()
        local_t2p_l512_06d1e42187_3 = local_t2p_l512_06d1e42187_3._value if not local_t2p_l512_06d1e42187_3._state else local_t2p_l512_06d1e42187_3.get()
        local_t2p_l513_e75f8ec5d5_4 = local_t2p_l513_e75f8ec5d5_4._value if not local_t2p_l513_e75f8ec5d5_4._state else local_t2p_l513_e75f8ec5d5_4.get()
        local_t2p_l514_a1b60fd3d9_5 = local_t2p_l514_a1b60fd3d9_5._value if not local_t2p_l514_a1b60fd3d9_5._state else local_t2p_l514_a1b60fd3d9_5.get()
        local_t2p_l515_5a7553e71f_6 = local_t2p_l515_5a7553e71f_6._value if not local_t2p_l515_5a7553e71f_6._state else local_t2p_l515_5a7553e71f_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad, unit_5af20307eeeb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad = True
    try:
        value_8 = local_t2p_l515_5a7553e71f_6
        value_9 = local_t2p_l509_30ff9f5cf5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l510_f728cb540b_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l511_fda375da5f_2
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l512_06d1e42187_3
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l513_e75f8ec5d5_4
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l514_a1b60fd3d9_5
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                value_25 = capture1._value if not capture1._state else capture1.get()
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                value_34 = capture5._value if not capture5._state else capture5.get()
                value_35 = _Cell(value_34)
                return value_21(value_24, value_26, value_29, value_31, value_33, value_35)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_36 = value_21(value_10, value_12, value_14, value_16, value_18, value_20)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18701__098ef43127 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18701__098ef43127(state, local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, local_t2p_l689_b1b645e8d3_5, local_t2p_l690_e5fb00f723_6, local_t2p_l691_23161ab220_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18701__098ef43127"
    if not _by_value:
        local_t2p_l685_bed57af6b0_1 = local_t2p_l685_bed57af6b0_1._value if not local_t2p_l685_bed57af6b0_1._state else local_t2p_l685_bed57af6b0_1.get()
        local_t2p_l686_92366ffb5a_2 = local_t2p_l686_92366ffb5a_2._value if not local_t2p_l686_92366ffb5a_2._state else local_t2p_l686_92366ffb5a_2.get()
        local_t2p_l690_e5fb00f723_6 = local_t2p_l690_e5fb00f723_6._value if not local_t2p_l690_e5fb00f723_6._state else local_t2p_l690_e5fb00f723_6.get()
        local_t2p_l691_23161ab220_7 = local_t2p_l691_23161ab220_7._value if not local_t2p_l691_23161ab220_7._state else local_t2p_l691_23161ab220_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18701__098ef43127, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18701__098ef43127:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18701__098ef43127 = True
    try:
        value_9 = local_t2p_l690_e5fb00f723_6
        local_t2p_l692_134db50d7d_9 = value_9
        value_11 = local_t2p_l685_bed57af6b0_1
        value_12 = local_t2p_l692_134db50d7d_9
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_12, True)
        value_14 = local_t2p_l692_134db50d7d_9
        value_15 = value_14
        value_16 = value_15
        value_17 = local_t2p_l691_23161ab220_7
        local_t2p_l693_291882e2f9_17 = value_17
        value_19 = local_t2p_l686_92366ffb5a_2
        value_20 = local_t2p_l693_291882e2f9_17
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_20, True)
        value_22 = local_t2p_l693_291882e2f9_17
        value_23 = value_22
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752(state, local_t2p_l711_e6ca9a797e_0, local_t2p_l712_bf83713cf2_1, local_t2p_l713_5ca124dbfe_2, local_t2p_l714_8cfc59fefb_3, local_t2p_l715_cfe8407563_4, local_t2p_l716_627dc18c6e_5, local_t2p_l717_52e2ccf3b4_6, local_t2p_l718_7619bdef54_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752"
    if not _by_value:
        local_t2p_l711_e6ca9a797e_0 = local_t2p_l711_e6ca9a797e_0._value if not local_t2p_l711_e6ca9a797e_0._state else local_t2p_l711_e6ca9a797e_0.get()
        local_t2p_l712_bf83713cf2_1 = local_t2p_l712_bf83713cf2_1._value if not local_t2p_l712_bf83713cf2_1._state else local_t2p_l712_bf83713cf2_1.get()
        local_t2p_l713_5ca124dbfe_2 = local_t2p_l713_5ca124dbfe_2._value if not local_t2p_l713_5ca124dbfe_2._state else local_t2p_l713_5ca124dbfe_2.get()
        local_t2p_l714_8cfc59fefb_3 = local_t2p_l714_8cfc59fefb_3._value if not local_t2p_l714_8cfc59fefb_3._state else local_t2p_l714_8cfc59fefb_3.get()
        local_t2p_l715_cfe8407563_4 = local_t2p_l715_cfe8407563_4._value if not local_t2p_l715_cfe8407563_4._state else local_t2p_l715_cfe8407563_4.get()
        local_t2p_l716_627dc18c6e_5 = local_t2p_l716_627dc18c6e_5._value if not local_t2p_l716_627dc18c6e_5._state else local_t2p_l716_627dc18c6e_5.get()
        local_t2p_l718_7619bdef54_7 = local_t2p_l718_7619bdef54_7._value if not local_t2p_l718_7619bdef54_7._state else local_t2p_l718_7619bdef54_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752, unit_065c0f55de4e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752 = True
    try:
        value_9 = local_t2p_l711_e6ca9a797e_0
        value_10 = local_t2p_l712_bf83713cf2_1
        value_11 = local_t2p_l713_5ca124dbfe_2
        value_12 = local_t2p_l714_8cfc59fefb_3
        value_13 = local_t2p_l718_7619bdef54_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l715_cfe8407563_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l716_627dc18c6e_5
        value_18 = _Cell(value_17)
        value_19 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb(state, local_t2p_l756_af3588b420_0, local_t2p_l757_7ae637eae5_1, local_t2p_l758_dbb6fcd482_2, local_t2p_l759_cb36c8a1f3_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb"
    if not _by_value:
        local_t2p_l756_af3588b420_0 = local_t2p_l756_af3588b420_0._value if not local_t2p_l756_af3588b420_0._state else local_t2p_l756_af3588b420_0.get()
        local_t2p_l757_7ae637eae5_1 = local_t2p_l757_7ae637eae5_1._value if not local_t2p_l757_7ae637eae5_1._state else local_t2p_l757_7ae637eae5_1.get()
        local_t2p_l758_dbb6fcd482_2 = local_t2p_l758_dbb6fcd482_2._value if not local_t2p_l758_dbb6fcd482_2._state else local_t2p_l758_dbb6fcd482_2.get()
        local_t2p_l759_cb36c8a1f3_3 = local_t2p_l759_cb36c8a1f3_3._value if not local_t2p_l759_cb36c8a1f3_3._state else local_t2p_l759_cb36c8a1f3_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb, unit_46d50e75275d, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb = True
    try:
        value_5 = local_t2p_l758_dbb6fcd482_2
        value_6 = local_t2p_l759_cb36c8a1f3_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l760_affd952862_7 = value_7
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l760_affd952862_7
                value_12 = local_t2p_l759_cb36c8a1f3_3
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_11, "@t2:async:18965:18971:parameterInput", value_13, True)
                value_15 = local_t2p_l760_affd952862_7
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_15, "reason_18965", "reason", True, True)
                value_17 = local_t2p_l760_affd952862_7
                value_18 = local_t2p_l756_af3588b420_0
                value_19 = _Cell(value_18)
                value_20 = local_t2p_l757_7ae637eae5_1
                value_21 = _Cell(value_20)
                def value_22(capture0, capture1):
                    def invoke(argument2):
                        return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_23 = capture0._value if not capture0._state else capture0.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture1._value if not capture1._state else capture1.get()
                        value_26 = _Cell(value_25)
                        return value_22(value_24, value_26)
                    return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161), (state, capture0, capture1,))
                value_27 = value_22(value_19, value_21)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_17, value_27, True)
                raise _Return(value_28)
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l761_f1fa3d661f_28 = _Cell(value_10.value)
                    value_30 = local_t2p_l760_affd952862_7
                    value_31 = local_t2p_l761_f1fa3d661f_28._value if not local_t2p_l761_f1fa3d661f_28._state else local_t2p_l761_f1fa3d661f_28.get()
                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_30, value_31, True)
                    value_33 = local_t2p_l760_affd952862_7
                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_33, True)
                    raise _Return(value_34)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8(state, local_t2p_l896_cb333022e9_0, local_t2p_l897_3dd52b6d85_1, local_t2p_l898_3a443874b5_2, local_t2p_l899_4fde799f57_3, local_t2p_l900_89fe1ccc52_4, local_t2p_l901_5009d65922_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8"
    if not _by_value:
        local_t2p_l897_3dd52b6d85_1 = local_t2p_l897_3dd52b6d85_1._value if not local_t2p_l897_3dd52b6d85_1._state else local_t2p_l897_3dd52b6d85_1.get()
        local_t2p_l901_5009d65922_5 = local_t2p_l901_5009d65922_5._value if not local_t2p_l901_5009d65922_5._state else local_t2p_l901_5009d65922_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8 = True
    try:
        value_7 = local_t2p_l897_3dd52b6d85_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "logger", True)
        local_t2p_l902_a41dcfb6d4_9 = value_9
        value_11 = local_t2p_l902_a41dcfb6d4_9
        value_12 = "error"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l903_d57d2019b6_14 = value_14
        value_16 = local_t2p_l902_a41dcfb6d4_9
        value_17 = local_t2p_l903_d57d2019b6_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l904_e7b9d7ae21_18 = value_18
        value_20 = local_t2p_l904_e7b9d7ae21_18
        value_21 = local_t2p_l902_a41dcfb6d4_9
        value_22 = local_t2p_l903_d57d2019b6_14
        value_23 = local_t2p_l901_5009d65922_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l905_9650a0a178_25 = _Cell(value_25)
        value_27 = local_t2p_l905_9650a0a178_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b(state, local_t2p_l968_65a52202e9_0, local_t2p_l969_1e297a988f_1, local_t2p_l970_28eefd140d_2, local_t2p_l971_7d5ffef7e2_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b"
    if not _by_value:
        local_t2p_l971_7d5ffef7e2_3 = local_t2p_l971_7d5ffef7e2_3._value if not local_t2p_l971_7d5ffef7e2_3._state else local_t2p_l971_7d5ffef7e2_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b = True
    try:
        value_5 = local_t2p_l971_7d5ffef7e2_3
        value_6 = local_t2p_l971_7d5ffef7e2_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32(state, local_t2p_l1359_dba9e304f4_0, local_t2p_l1360_d60e91241d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32"
    if not _by_value:
        local_t2p_l1359_dba9e304f4_0 = local_t2p_l1359_dba9e304f4_0._value if not local_t2p_l1359_dba9e304f4_0._state else local_t2p_l1359_dba9e304f4_0.get()
        local_t2p_l1360_d60e91241d_1 = local_t2p_l1360_d60e91241d_1._value if not local_t2p_l1360_d60e91241d_1._state else local_t2p_l1360_d60e91241d_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32 = True
    try:
        value_3 = local_t2p_l1360_d60e91241d_1
        value_4 = local_t2p_l1359_dba9e304f4_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d"
    if not _by_value:
        local_t2p_l1415_7f79b0c548_0 = local_t2p_l1415_7f79b0c548_0._value if not local_t2p_l1415_7f79b0c548_0._state else local_t2p_l1415_7f79b0c548_0.get()
        local_t2p_l1416_b1b9360b0e_1 = local_t2p_l1416_b1b9360b0e_1._value if not local_t2p_l1416_b1b9360b0e_1._state else local_t2p_l1416_b1b9360b0e_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d = True
    try:
        value_3 = local_t2p_l1416_b1b9360b0e_1
        value_4 = local_t2p_l1416_b1b9360b0e_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "oldEpoch_25798", value_5, True)
        value_7 = local_t2p_l1416_b1b9360b0e_1
        value_8 = local_t2p_l1415_7f79b0c548_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68(state, local_t2p_l1427_6d872f23b1_0, local_t2p_l1428_22cf8ad1d7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68"
    if not _by_value:
        local_t2p_l1427_6d872f23b1_0 = local_t2p_l1427_6d872f23b1_0._value if not local_t2p_l1427_6d872f23b1_0._state else local_t2p_l1427_6d872f23b1_0.get()
        local_t2p_l1428_22cf8ad1d7_1 = local_t2p_l1428_22cf8ad1d7_1._value if not local_t2p_l1428_22cf8ad1d7_1._state else local_t2p_l1428_22cf8ad1d7_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68, unit_5bbac5f8a3a6, unit_a28d0c353178, unit_a3f5c78ce292, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68 = True
    try:
        value_3 = local_t2p_l1428_22cf8ad1d7_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1428_22cf8ad1d7_1
            value_7 = local_t2p_l1427_6d872f23b1_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1428_22cf8ad1d7_1
            value_15 = local_t2p_l1427_6d872f23b1_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557(state, local_t2p_l1435_bc94475ec9_0, local_t2p_l1436_130cf73c22_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557"
    if not _by_value:
        local_t2p_l1435_bc94475ec9_0 = local_t2p_l1435_bc94475ec9_0._value if not local_t2p_l1435_bc94475ec9_0._state else local_t2p_l1435_bc94475ec9_0.get()
        local_t2p_l1436_130cf73c22_1 = local_t2p_l1436_130cf73c22_1._value if not local_t2p_l1436_130cf73c22_1._state else local_t2p_l1436_130cf73c22_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557 = True
    try:
        value_3 = local_t2p_l1436_130cf73c22_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "impl_25665", "impl", False, True)
        value_5 = local_t2p_l1436_130cf73c22_1
        value_6 = local_t2p_l1435_bc94475ec9_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d(state, local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d"
    if not _by_value:
        local_t2p_l1449_bccc8241d6_0 = local_t2p_l1449_bccc8241d6_0._value if not local_t2p_l1449_bccc8241d6_0._state else local_t2p_l1449_bccc8241d6_0.get()
        local_t2p_l1450_b5967a632e_1 = local_t2p_l1450_b5967a632e_1._value if not local_t2p_l1450_b5967a632e_1._state else local_t2p_l1450_b5967a632e_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d, unit_232313f05355, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d = True
    try:
        value_3 = local_t2p_l1450_b5967a632e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l1451_1d76c18c75_4 = value_4
        value_6 = "committed"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1452_e5cf3b933a_7 = value_7
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1453_f235627b99_9 = value_9
        value_11 = local_t2p_l1453_f235627b99_9
        value_12 = local_t2p_l1450_b5967a632e_1
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "_store", True)
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_11, value_14, True)
        value_16 = local_t2p_l1453_f235627b99_9
        value_17 = value_16
        local_t2p_l1454_ea662182fb_17 = value_17
        value_19 = local_t2p_l1451_1d76c18c75_4
        value_20 = local_t2p_l1452_e5cf3b933a_7
        value_21 = local_t2p_l1454_ea662182fb_17
        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_19, value_20, value_21, True, True)
        value_23 = local_t2p_l1454_ea662182fb_17
        value_24 = value_23
        value_25 = value_24
        value_26 = local_t2p_l1450_b5967a632e_1
        value_27 = local_t2p_l1449_bccc8241d6_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1):
                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f(state, capture0, _Cell(argument1))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226(state, local_t2p_l1624_6b6b94acf3_0, local_t2p_l1625_475a7b3033_1, local_t2p_l1626_4b7331ba58_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226"
    if not _by_value:
        local_t2p_l1624_6b6b94acf3_0 = local_t2p_l1624_6b6b94acf3_0._value if not local_t2p_l1624_6b6b94acf3_0._state else local_t2p_l1624_6b6b94acf3_0.get()
        local_t2p_l1625_475a7b3033_1 = local_t2p_l1625_475a7b3033_1._value if not local_t2p_l1625_475a7b3033_1._state else local_t2p_l1625_475a7b3033_1.get()
        local_t2p_l1626_4b7331ba58_2 = local_t2p_l1626_4b7331ba58_2._value if not local_t2p_l1626_4b7331ba58_2._state else local_t2p_l1626_4b7331ba58_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226, unit_11ed6c08da3e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226 = True
    try:
        value_4 = local_t2p_l1626_4b7331ba58_2
        value_5 = local_t2p_l1626_4b7331ba58_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:27480:27487:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l1626_4b7331ba58_2
        value_9 = local_t2p_l1624_6b6b94acf3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1625_475a7b3033_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df(state, local_t2p_l1703_c1481a5fc4_0, local_t2p_l1704_1b585e45bc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df"
    if not _by_value:
        local_t2p_l1703_c1481a5fc4_0 = local_t2p_l1703_c1481a5fc4_0._value if not local_t2p_l1703_c1481a5fc4_0._state else local_t2p_l1703_c1481a5fc4_0.get()
        local_t2p_l1704_1b585e45bc_1 = local_t2p_l1704_1b585e45bc_1._value if not local_t2p_l1704_1b585e45bc_1._state else local_t2p_l1704_1b585e45bc_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df, unit_60fbd6d9aa40, unit_a28d0c353178, unit_a3f5c78ce292, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df = True
    try:
        value_3 = local_t2p_l1704_1b585e45bc_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1704_1b585e45bc_1
            value_7 = local_t2p_l1703_c1481a5fc4_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1704_1b585e45bc_1
            value_15 = local_t2p_l1703_c1481a5fc4_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475(state, local_t2p_l1724_6f8d172757_0, local_t2p_l1725_8f6917fb6b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475"
    if not _by_value:
        local_t2p_l1724_6f8d172757_0 = local_t2p_l1724_6f8d172757_0._value if not local_t2p_l1724_6f8d172757_0._state else local_t2p_l1724_6f8d172757_0.get()
        local_t2p_l1725_8f6917fb6b_1 = local_t2p_l1725_8f6917fb6b_1._value if not local_t2p_l1725_8f6917fb6b_1._state else local_t2p_l1725_8f6917fb6b_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475, unit_a28d0c353178, unit_a3f5c78ce292, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475 = True
    try:
        value_3 = local_t2p_l1725_8f6917fb6b_1
        value_4 = local_t2p_l1725_8f6917fb6b_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_execution", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l1725_8f6917fb6b_1
        value_9 = local_t2p_l1724_6f8d172757_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74(state, local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74"
    if not _by_value:
        local_t2p_l1741_52cb2ec999_0 = local_t2p_l1741_52cb2ec999_0._value if not local_t2p_l1741_52cb2ec999_0._state else local_t2p_l1741_52cb2ec999_0.get()
        local_t2p_l1742_86d2310fff_1 = local_t2p_l1742_86d2310fff_1._value if not local_t2p_l1742_86d2310fff_1._state else local_t2p_l1742_86d2310fff_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74, unit_46d50e75275d, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74 = True
    try:
        value_3 = local_t2p_l1742_86d2310fff_1
        value_4 = local_t2p_l1742_86d2310fff_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_error", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l1742_86d2310fff_1
        value_9 = local_t2p_l1741_52cb2ec999_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf(state, local_t2p_l1753_86c471d44f_0, local_t2p_l1754_c6fa8987d4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf"
    if not _by_value:
        local_t2p_l1753_86c471d44f_0 = local_t2p_l1753_86c471d44f_0._value if not local_t2p_l1753_86c471d44f_0._state else local_t2p_l1753_86c471d44f_0.get()
        local_t2p_l1754_c6fa8987d4_1 = local_t2p_l1754_c6fa8987d4_1._value if not local_t2p_l1754_c6fa8987d4_1._state else local_t2p_l1754_c6fa8987d4_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf = True
    try:
        value_3 = local_t2p_l1754_c6fa8987d4_1
        value_4 = local_t2p_l1753_86c471d44f_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace(state, local_t2p_l1912_3acad03da0_0, local_t2p_l1913_c6d270a1f2_1, local_t2p_l1914_35bf4bfbae_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace"
    if not _by_value:
        local_t2p_l1912_3acad03da0_0 = local_t2p_l1912_3acad03da0_0._value if not local_t2p_l1912_3acad03da0_0._state else local_t2p_l1912_3acad03da0_0.get()
        local_t2p_l1913_c6d270a1f2_1 = local_t2p_l1913_c6d270a1f2_1._value if not local_t2p_l1913_c6d270a1f2_1._state else local_t2p_l1913_c6d270a1f2_1.get()
        local_t2p_l1914_35bf4bfbae_2 = local_t2p_l1914_35bf4bfbae_2._value if not local_t2p_l1914_35bf4bfbae_2._state else local_t2p_l1914_35bf4bfbae_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace, unit_51fda80c043a, unit_a0a667bbea49
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace = True
    try:
        value_4 = local_t2p_l1912_3acad03da0_0
        value_5 = local_t2p_l1913_c6d270a1f2_1
        value_6 = local_t2p_l1914_35bf4bfbae_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l1914_35bf4bfbae_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_method_29_77e55f2642(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173(state, local_t2p_l1966_03eb18d02c_0, local_t2p_l1967_f4d726422e_1, local_t2p_l1968_aa7fe8e065_2, local_t2p_l1969_f58017f353_3, local_t2p_l1970_b71adb3bff_4, local_t2p_l1971_717629dd55_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173"
    if not _by_value:
        local_t2p_l1966_03eb18d02c_0 = local_t2p_l1966_03eb18d02c_0._value if not local_t2p_l1966_03eb18d02c_0._state else local_t2p_l1966_03eb18d02c_0.get()
        local_t2p_l1967_f4d726422e_1 = local_t2p_l1967_f4d726422e_1._value if not local_t2p_l1967_f4d726422e_1._state else local_t2p_l1967_f4d726422e_1.get()
        local_t2p_l1968_aa7fe8e065_2 = local_t2p_l1968_aa7fe8e065_2._value if not local_t2p_l1968_aa7fe8e065_2._state else local_t2p_l1968_aa7fe8e065_2.get()
        local_t2p_l1969_f58017f353_3 = local_t2p_l1969_f58017f353_3._value if not local_t2p_l1969_f58017f353_3._state else local_t2p_l1969_f58017f353_3.get()
        local_t2p_l1970_b71adb3bff_4 = local_t2p_l1970_b71adb3bff_4._value if not local_t2p_l1970_b71adb3bff_4._state else local_t2p_l1970_b71adb3bff_4.get()
        local_t2p_l1971_717629dd55_5 = local_t2p_l1971_717629dd55_5._value if not local_t2p_l1971_717629dd55_5._state else local_t2p_l1971_717629dd55_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173 = True
    try:
        value_7 = local_t2p_l1966_03eb18d02c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1967_f4d726422e_1
        value_10 = local_t2p_l1971_717629dd55_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1968_aa7fe8e065_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1969_f58017f353_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1970_b71adb3bff_4
        value_17 = unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02(state, value_8, value_9, value_11, value_13, value_15, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8(state, local_t2p_l2091_43a546c83e_0, local_t2p_l2092_76ee652a21_1, local_t2p_l2093_ff2a4a20bf_2, local_t2p_l2094_42c33c169c_3, local_t2p_l2095_3d3e3e9249_4, local_t2p_l2096_4af9f99203_5, local_t2p_l2097_bcef4ff140_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8"
    if not _by_value:
        local_t2p_l2091_43a546c83e_0 = local_t2p_l2091_43a546c83e_0._value if not local_t2p_l2091_43a546c83e_0._state else local_t2p_l2091_43a546c83e_0.get()
        local_t2p_l2092_76ee652a21_1 = local_t2p_l2092_76ee652a21_1._value if not local_t2p_l2092_76ee652a21_1._state else local_t2p_l2092_76ee652a21_1.get()
        local_t2p_l2093_ff2a4a20bf_2 = local_t2p_l2093_ff2a4a20bf_2._value if not local_t2p_l2093_ff2a4a20bf_2._state else local_t2p_l2093_ff2a4a20bf_2.get()
        local_t2p_l2094_42c33c169c_3 = local_t2p_l2094_42c33c169c_3._value if not local_t2p_l2094_42c33c169c_3._state else local_t2p_l2094_42c33c169c_3.get()
        local_t2p_l2095_3d3e3e9249_4 = local_t2p_l2095_3d3e3e9249_4._value if not local_t2p_l2095_3d3e3e9249_4._state else local_t2p_l2095_3d3e3e9249_4.get()
        local_t2p_l2097_bcef4ff140_6 = local_t2p_l2097_bcef4ff140_6._value if not local_t2p_l2097_bcef4ff140_6._state else local_t2p_l2097_bcef4ff140_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8, unit_5bbac5f8a3a6
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8 = True
    try:
        value_8 = local_t2p_l2091_43a546c83e_0
        value_9 = local_t2p_l2092_76ee652a21_1
        value_10 = local_t2p_l2093_ff2a4a20bf_2
        value_11 = local_t2p_l2097_bcef4ff140_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2094_42c33c169c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2095_3d3e3e9249_4
        value_16 = _Cell(value_15)
        value_17 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c(state, local_t2p_l2114_3c49b0c4ba_0, local_t2p_l2115_20f3613a15_1, local_t2p_l2116_a66c5806b9_2, local_t2p_l2117_42f2b061dc_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_ValidationErr_21269c1f69 = False
def fn_vendor_cordis_src_fiber_ts_ValidationErr_21269c1f69(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_ValidationErr_21269c1f69"
    global _linked_fn_vendor_cordis_src_fiber_ts_ValidationErr_21269c1f69, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_ValidationErr_21269c1f69:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_ValidationErr_21269c1f69 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ValidationError", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
