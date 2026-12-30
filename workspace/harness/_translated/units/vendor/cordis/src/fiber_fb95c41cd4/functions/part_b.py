# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4 = False
def fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4"
    if not _by_value:
        local_t2p_l72_8a8b358134_3 = local_t2p_l72_8a8b358134_3._value if not local_t2p_l72_8a8b358134_3._state else local_t2p_l72_8a8b358134_3.get()
        local_t2p_l73_0c46b7f83c_4 = local_t2p_l73_0c46b7f83c_4._value if not local_t2p_l73_0c46b7f83c_4._state else local_t2p_l73_0c46b7f83c_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f12dc68dab1e, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l74_dfd2936577_6 = value_6
        value_8 = local_t2p_l74_dfd2936577_6
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l75_8904cfc5f1_9 = value_9
        value_11 = local_t2p_l75_8904cfc5f1_9
        value_12 = "for"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l76_7abea40ec6_14 = value_14
        value_16 = local_t2p_l75_8904cfc5f1_9
        value_17 = local_t2p_l76_7abea40ec6_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l77_93acd82ba8_18 = value_18
        value_20 = local_t2p_l77_93acd82ba8_18
        value_21 = local_t2p_l75_8904cfc5f1_9
        value_22 = local_t2p_l76_7abea40ec6_14
        value_23 = local_t2p_l73_0c46b7f83c_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l78_74f2c69a00_25 = _Cell(value_25)
        value_27 = local_t2p_l78_74f2c69a00_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_30, True)
        value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l79_e582939d8a_32 = value_32
        value_34 = local_t2p_l79_e582939d8a_32
        value_35 = "defineProperties"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l80_57d75c6e32_37 = value_37
        value_39 = local_t2p_l79_e582939d8a_32
        value_40 = local_t2p_l80_57d75c6e32_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l81_ac80d6242e_41 = value_41
        value_43 = local_t2p_l81_ac80d6242e_41
        value_44 = local_t2p_l79_e582939d8a_32
        value_45 = local_t2p_l80_57d75c6e32_37
        value_46 = local_t2p_l72_8a8b358134_3
        value_47 = _Cell(value_46)
        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l82_620cd159b2_48 = value_48
        value_50 = local_t2p_l82_620cd159b2_48
        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l83_8862fa430a_51 = value_51
        value_53 = local_t2p_l83_8862fa430a_51
        value_54 = local_t2p_l73_0c46b7f83c_4
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "value", value_54, True)
        value_56 = local_t2p_l83_8862fa430a_51
        value_57 = True
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_56, "writable", value_58, True)
        value_60 = local_t2p_l83_8862fa430a_51
        value_61 = True
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_60, "configurable", value_62, True)
        value_64 = local_t2p_l83_8862fa430a_51
        value_65 = value_64
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "name", value_65, True)
        value_67 = local_t2p_l82_620cd159b2_48
        value_68 = local_t2p_l74_dfd2936577_6
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_69, True)
        value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l84_b80febd6a6_71 = value_71
        value_73 = local_t2p_l84_b80febd6a6_71
        value_74 = True
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "value", value_75, True)
        value_77 = local_t2p_l84_b80febd6a6_71
        value_78 = value_77
        value_79 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_67, value_70, value_78, True)
        value_80 = local_t2p_l82_620cd159b2_48
        value_81 = value_80
        value_82 = _Cell(value_81)
        value_83 = _Vector([value_47, value_82], 2)
        local_t2p_l85_d19e62c43f_83 = _Cell(value_83)
        value_85 = local_t2p_l85_d19e62c43f_83
        value_86 = value_85
        value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_86, True)
        value_88 = value_87
        value_89 = local_t2p_l74_dfd2936577_6
        value_90 = _Cell(value_89)
        def value_91(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_92 = capture0._value if not capture0._state else capture0.get()
                value_93 = _Cell(value_92)
                return value_91(value_93)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75), (state, capture0,))
        value_94 = value_91(value_90)
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_94, True)
        return value_95
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_96
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, local_t2p_l199_7c77063e68_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8"
    if not _by_value:
        local_t2p_l195_c327a541d6_0 = local_t2p_l195_c327a541d6_0._value if not local_t2p_l195_c327a541d6_0._state else local_t2p_l195_c327a541d6_0.get()
        local_t2p_l196_c7afb23433_1 = local_t2p_l196_c7afb23433_1._value if not local_t2p_l196_c7afb23433_1._state else local_t2p_l196_c7afb23433_1.get()
        local_t2p_l197_205f8a75d2_2 = local_t2p_l197_205f8a75d2_2._value if not local_t2p_l197_205f8a75d2_2._state else local_t2p_l197_205f8a75d2_2.get()
        local_t2p_l198_da5bf2b888_3 = local_t2p_l198_da5bf2b888_3._value if not local_t2p_l198_da5bf2b888_3._state else local_t2p_l198_da5bf2b888_3.get()
        local_t2p_l199_7c77063e68_4 = local_t2p_l199_7c77063e68_4._value if not local_t2p_l199_7c77063e68_4._state else local_t2p_l199_7c77063e68_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8, unit_51fda80c043a, unit_7d0fb497d195, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8 = True
    try:
        value_6 = local_t2p_l195_c327a541d6_0
        value_7 = local_t2p_l197_205f8a75d2_2
        value_8 = local_t2p_l196_c7afb23433_1
        value_9 = local_t2p_l198_da5bf2b888_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        value_11 = local_t2p_l199_7c77063e68_4
        value_12 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0(state, value_6, value_7, value_8, value_10, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0(state, local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3, local_t2p_l395_a63f6b0a08_4, local_t2p_l396_9ca710b6bd_5, local_t2p_l397_42544d1d8d_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0"
    if not _by_value:
        local_t2p_l397_42544d1d8d_6 = local_t2p_l397_42544d1d8d_6._value if not local_t2p_l397_42544d1d8d_6._state else local_t2p_l397_42544d1d8d_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0 = True
    try:
        value_8 = local_t2p_l397_42544d1d8d_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d"
    if not _by_value:
        local_t2p_l750_a99328a5cb_0 = local_t2p_l750_a99328a5cb_0._value if not local_t2p_l750_a99328a5cb_0._state else local_t2p_l750_a99328a5cb_0.get()
        local_t2p_l751_0ff01b33b6_1 = local_t2p_l751_0ff01b33b6_1._value if not local_t2p_l751_0ff01b33b6_1._state else local_t2p_l751_0ff01b33b6_1.get()
        local_t2p_l752_f592c34038_2 = local_t2p_l752_f592c34038_2._value if not local_t2p_l752_f592c34038_2._state else local_t2p_l752_f592c34038_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d = True
    try:
        value_4 = local_t2p_l752_f592c34038_2
        value_5 = local_t2p_l752_f592c34038_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "reason_18965", value_6, True)
        value_8 = local_t2p_l752_f592c34038_2
        value_9 = local_t2p_l750_a99328a5cb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l751_0ff01b33b6_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe(state, local_t2p_l890_81eec5714b_0, local_t2p_l891_d1382abcb2_1, local_t2p_l892_9fa616feda_2, local_t2p_l893_e4f1de5e53_3, local_t2p_l894_2801a66eb1_4, local_t2p_l895_a5e669fba9_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe"
    if not _by_value:
        local_t2p_l890_81eec5714b_0 = local_t2p_l890_81eec5714b_0._value if not local_t2p_l890_81eec5714b_0._state else local_t2p_l890_81eec5714b_0.get()
        local_t2p_l891_d1382abcb2_1 = local_t2p_l891_d1382abcb2_1._value if not local_t2p_l891_d1382abcb2_1._state else local_t2p_l891_d1382abcb2_1.get()
        local_t2p_l892_9fa616feda_2 = local_t2p_l892_9fa616feda_2._value if not local_t2p_l892_9fa616feda_2._state else local_t2p_l892_9fa616feda_2.get()
        local_t2p_l893_e4f1de5e53_3 = local_t2p_l893_e4f1de5e53_3._value if not local_t2p_l893_e4f1de5e53_3._state else local_t2p_l893_e4f1de5e53_3.get()
        local_t2p_l895_a5e669fba9_5 = local_t2p_l895_a5e669fba9_5._value if not local_t2p_l895_a5e669fba9_5._state else local_t2p_l895_a5e669fba9_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe = True
    try:
        value_7 = local_t2p_l890_81eec5714b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l891_d1382abcb2_1
        value_10 = local_t2p_l895_a5e669fba9_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l892_9fa616feda_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l893_e4f1de5e53_3
        value_15 = _Cell(value_14)
        value_16 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d(state, local_t2p_l1116_2736728410_0, local_t2p_l1117_af23be2dfd_1, local_t2p_l1118_aebb9bd0d5_2, local_t2p_l1119_a7f4635d43_3, local_t2p_l1120_c39107b961_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d"
    if not _by_value:
        local_t2p_l1120_c39107b961_4 = local_t2p_l1120_c39107b961_4._value if not local_t2p_l1120_c39107b961_4._state else local_t2p_l1120_c39107b961_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d = True
    try:
        value_6 = local_t2p_l1120_c39107b961_4
        value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, "symbols", "symbols", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "effect", True)
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec"
    if not _by_value:
        local_t2p_l1289_4acf7b4858_1 = local_t2p_l1289_4acf7b4858_1._value if not local_t2p_l1289_4acf7b4858_1._state else local_t2p_l1289_4acf7b4858_1.get()
        local_t2p_l1290_1f4f246d68_2 = local_t2p_l1290_1f4f246d68_2._value if not local_t2p_l1290_1f4f246d68_2._state else local_t2p_l1290_1f4f246d68_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec = True
    try:
        value_4 = local_t2p_l1289_4acf7b4858_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "ctx", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fiber", True)
        local_t2p_l1291_6c83bfb5c3_6 = value_6
        value_8 = "config"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l1292_b7f473c893_9 = value_9
        value_11 = local_t2p_l1290_1f4f246d68_2
        local_t2p_l1293_d1227a5353_11 = value_11
        value_13 = local_t2p_l1291_6c83bfb5c3_6
        value_14 = local_t2p_l1292_b7f473c893_9
        value_15 = local_t2p_l1293_d1227a5353_11
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_13, value_14, value_15, True, True)
        value_17 = local_t2p_l1293_d1227a5353_11
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l1289_4acf7b4858_1
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "ctx", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "fiber", True)
        local_t2p_l1294_54ab7f0ac5_22 = value_22
        value_24 = "_configRevision"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        local_t2p_l1295_bfe53dcffb_25 = value_25
        value_27 = local_t2p_l1294_54ab7f0ac5_22
        value_28 = local_t2p_l1295_bfe53dcffb_25
        value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_27, value_28, True)
        value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_29, True)
        local_t2p_l1296_9c730cf0af_30 = value_30
        value_32 = local_t2p_l1296_9c730cf0af_30
        value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_32, 1.0, True)
        local_t2p_l1297_92a6578337_33 = value_33
        value_35 = local_t2p_l1294_54ab7f0ac5_22
        value_36 = local_t2p_l1295_bfe53dcffb_25
        value_37 = local_t2p_l1297_92a6578337_33
        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_35, value_36, value_37, True, True)
        value_39 = local_t2p_l1296_9c730cf0af_30
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40(state, local_t2p_l1529_2cdfe32e2a_0, local_t2p_l1530_bff00b1b89_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40"
    if not _by_value:
        local_t2p_l1529_2cdfe32e2a_0 = local_t2p_l1529_2cdfe32e2a_0._value if not local_t2p_l1529_2cdfe32e2a_0._state else local_t2p_l1529_2cdfe32e2a_0.get()
        local_t2p_l1530_bff00b1b89_1 = local_t2p_l1530_bff00b1b89_1._value if not local_t2p_l1530_bff00b1b89_1._state else local_t2p_l1530_bff00b1b89_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40, unit_232313f05355, unit_4d00454b338b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40 = True
    try:
        value_3 = local_t2p_l1530_bff00b1b89_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1531_b5bcb4915c_4 = value_4
        value_6 = local_t2p_l1531_b5bcb4915c_4
        value_7 = "values"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1532_3de3f6f628_9 = value_9
        value_11 = local_t2p_l1531_b5bcb4915c_4
        value_12 = local_t2p_l1532_3de3f6f628_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1533_4e7cc570f9_13 = value_13
        value_15 = local_t2p_l1533_4e7cc570f9_13
        value_16 = local_t2p_l1531_b5bcb4915c_4
        value_17 = local_t2p_l1532_3de3f6f628_9
        value_18 = local_t2p_l1530_bff00b1b89_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "committed", True)
        local_t2p_l1534_2f0126af09_20 = value_20
        value_22 = local_t2p_l1534_2f0126af09_20
        value_23 = value_22.tag
        value_24 = value_23 == 0
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l1534_2f0126af09_20
            value_27 = value_26.tag
            value_28 = value_27 == 1
            value_25 = value_28
        if value_25:
            value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1535_5856fc5108_30 = value_30
            value_32 = local_t2p_l1535_5856fc5108_30
            value_33 = value_32
            value_29 = value_33
        else:
            value_34 = local_t2p_l1534_2f0126af09_20
            value_29 = value_34
        value_35 = value_29
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l1536_d8bb7059b9_37 = _Cell(value_37)
        value_39 = local_t2p_l1536_d8bb7059b9_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_40, True)
        value_42 = value_41
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_42, True)
        value_44 = local_t2p_l1530_bff00b1b89_1
        value_45 = local_t2p_l1529_2cdfe32e2a_0
        value_46 = _Cell(value_45)
        def value_47(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee(state, capture0, _Cell(argument1))
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _Cell(value_48)
                return value_47(value_49)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee), (state, capture0,))
        value_50 = value_47(value_46)
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_50, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a(state, local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a"
    if not _by_value:
        local_t2p_l1537_806582c30e_0 = local_t2p_l1537_806582c30e_0._value if not local_t2p_l1537_806582c30e_0._state else local_t2p_l1537_806582c30e_0.get()
        local_t2p_l1538_ad9b9c5e2f_1 = local_t2p_l1538_ad9b9c5e2f_1._value if not local_t2p_l1538_ad9b9c5e2f_1._state else local_t2p_l1538_ad9b9c5e2f_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a = True
    try:
        value_3 = local_t2p_l1538_ad9b9c5e2f_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "impl_27854", "impl", False, True)
        value_5 = local_t2p_l1538_ad9b9c5e2f_1
        value_6 = local_t2p_l1537_806582c30e_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9(state, local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9"
    if not _by_value:
        local_t2p_l1539_13f4ece946_0 = local_t2p_l1539_13f4ece946_0._value if not local_t2p_l1539_13f4ece946_0._state else local_t2p_l1539_13f4ece946_0.get()
        local_t2p_l1540_6320537a83_1 = local_t2p_l1540_6320537a83_1._value if not local_t2p_l1540_6320537a83_1._state else local_t2p_l1540_6320537a83_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9 = True
    try:
        value_3 = local_t2p_l1540_6320537a83_1
        value_4 = local_t2p_l1540_6320537a83_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1539_13f4ece946_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a(state, local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1, local_t2p_l1543_5841177602_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a"
    if not _by_value:
        local_t2p_l1543_5841177602_2 = local_t2p_l1543_5841177602_2._value if not local_t2p_l1543_5841177602_2._state else local_t2p_l1543_5841177602_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a = True
    try:
        value_4 = local_t2p_l1543_5841177602_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e(state, local_t2p_l1621_5eca5aa561_0, local_t2p_l1622_fa4d1e5576_1, local_t2p_l1623_8aa01d5e3c_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e"
    if not _by_value:
        local_t2p_l1621_5eca5aa561_0 = local_t2p_l1621_5eca5aa561_0._value if not local_t2p_l1621_5eca5aa561_0._state else local_t2p_l1621_5eca5aa561_0.get()
        local_t2p_l1622_fa4d1e5576_1 = local_t2p_l1622_fa4d1e5576_1._value if not local_t2p_l1622_fa4d1e5576_1._state else local_t2p_l1622_fa4d1e5576_1.get()
        local_t2p_l1623_8aa01d5e3c_2 = local_t2p_l1623_8aa01d5e3c_2._value if not local_t2p_l1623_8aa01d5e3c_2._state else local_t2p_l1623_8aa01d5e3c_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e = True
    try:
        value_4 = local_t2p_l1623_8aa01d5e3c_2
        value_5 = local_t2p_l1623_8aa01d5e3c_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "dispose_27480", value_6, True)
        value_8 = local_t2p_l1623_8aa01d5e3c_2
        value_9 = local_t2p_l1621_5eca5aa561_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1622_fa4d1e5576_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714(state, local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1, local_t2p_l1685_791d5f4095_2, local_t2p_l1686_fc54688f4c_3, local_t2p_l1687_333aa36c35_4, local_t2p_l1688_0a5879c86c_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714"
    if not _by_value:
        local_t2p_l1684_164d789558_1 = local_t2p_l1684_164d789558_1._value if not local_t2p_l1684_164d789558_1._state else local_t2p_l1684_164d789558_1.get()
        local_t2p_l1688_0a5879c86c_5 = local_t2p_l1688_0a5879c86c_5._value if not local_t2p_l1688_0a5879c86c_5._state else local_t2p_l1688_0a5879c86c_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714 = True
    try:
        value_7 = local_t2p_l1684_164d789558_1
        local_t2p_l1689_c3f853fbdd_7 = value_7
        value_9 = "_release"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l1690_235914cbbd_10 = value_10
        value_12 = local_t2p_l1688_0a5879c86c_5
        local_t2p_l1691_5103abea50_12 = value_12
        value_14 = local_t2p_l1689_c3f853fbdd_7
        value_15 = local_t2p_l1690_235914cbbd_10
        value_16 = local_t2p_l1691_5103abea50_12
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_14, value_15, value_16, True, True)
        value_18 = local_t2p_l1691_5103abea50_12
        value_19 = value_18
        value_20 = value_19
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d(state, local_t2p_l1692_eda90cdc6e_0, local_t2p_l1693_155f42afa1_1, local_t2p_l1694_652d4f0a7a_2, local_t2p_l1695_0aae7a2891_3, local_t2p_l1696_7c082f9cd6_4, local_t2p_l1697_c311290fba_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d"
    if not _by_value:
        local_t2p_l1692_eda90cdc6e_0 = local_t2p_l1692_eda90cdc6e_0._value if not local_t2p_l1692_eda90cdc6e_0._state else local_t2p_l1692_eda90cdc6e_0.get()
        local_t2p_l1693_155f42afa1_1 = local_t2p_l1693_155f42afa1_1._value if not local_t2p_l1693_155f42afa1_1._state else local_t2p_l1693_155f42afa1_1.get()
        local_t2p_l1694_652d4f0a7a_2 = local_t2p_l1694_652d4f0a7a_2._value if not local_t2p_l1694_652d4f0a7a_2._state else local_t2p_l1694_652d4f0a7a_2.get()
        local_t2p_l1695_0aae7a2891_3 = local_t2p_l1695_0aae7a2891_3._value if not local_t2p_l1695_0aae7a2891_3._state else local_t2p_l1695_0aae7a2891_3.get()
        local_t2p_l1697_c311290fba_5 = local_t2p_l1697_c311290fba_5._value if not local_t2p_l1697_c311290fba_5._state else local_t2p_l1697_c311290fba_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d = True
    try:
        value_7 = local_t2p_l1692_eda90cdc6e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1693_155f42afa1_1
        value_10 = local_t2p_l1697_c311290fba_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1694_652d4f0a7a_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1695_0aae7a2891_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1697_c311290fba_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386(state, local_t2p_l1698_874b103f2b_0, local_t2p_l1699_9ba02651eb_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386"
    if not _by_value:
        local_t2p_l1698_874b103f2b_0 = local_t2p_l1698_874b103f2b_0._value if not local_t2p_l1698_874b103f2b_0._state else local_t2p_l1698_874b103f2b_0.get()
        local_t2p_l1699_9ba02651eb_1 = local_t2p_l1699_9ba02651eb_1._value if not local_t2p_l1699_9ba02651eb_1._state else local_t2p_l1699_9ba02651eb_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386 = True
    try:
        value_3 = local_t2p_l1699_9ba02651eb_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_5 = local_t2p_l1698_874b103f2b_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1699_9ba02651eb_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7, True)
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                return value_10(value_12, value_15)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d), (state, capture0, capture1,))
        value_16 = value_10(value_6, value_9)
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l1700_2c73da1af7_19 = _Cell(value_19)
        value_21 = local_t2p_l1700_2c73da1af7_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_4, value_22, True)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_23, True)
        value_25 = local_t2p_l1699_9ba02651eb_1
        value_26 = local_t2p_l1698_874b103f2b_0
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke(argument1):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c(state, capture0, _Cell(argument1))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                return value_28(value_30)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c), (state, capture0,))
        value_31 = value_28(value_27)
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495(state, local_t2p_l2250_bc78649bad_0, local_t2p_l2251_949fac3eb5_1, local_t2p_l2252_a76c7c5586_2, local_t2p_l2253_3096a5c0b8_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495"
    if not _by_value:
        local_t2p_l2250_bc78649bad_0 = local_t2p_l2250_bc78649bad_0._value if not local_t2p_l2250_bc78649bad_0._state else local_t2p_l2250_bc78649bad_0.get()
        local_t2p_l2251_949fac3eb5_1 = local_t2p_l2251_949fac3eb5_1._value if not local_t2p_l2251_949fac3eb5_1._state else local_t2p_l2251_949fac3eb5_1.get()
        local_t2p_l2253_3096a5c0b8_3 = local_t2p_l2253_3096a5c0b8_3._value if not local_t2p_l2253_3096a5c0b8_3._state else local_t2p_l2253_3096a5c0b8_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495, unit_4d00454b338b, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495 = True
    try:
        value_5 = local_t2p_l2251_949fac3eb5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2253_3096a5c0b8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2250_bc78649bad_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2253_3096a5c0b8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2253_3096a5c0b8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77 = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
