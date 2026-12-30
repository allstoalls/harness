# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_chunk_react_virtual_mjs_t2p_top_35917____7a3084a9ce(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs_t2p_top_35917____7a3084a9ce"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64 = False
def fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, local_t2p_l194_cfeac37c04_4, local_t2p_l195_c327a541d6_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l191_cb775d94fb_1 = local_t2p_l191_cb775d94fb_1._value if not local_t2p_l191_cb775d94fb_1._state else local_t2p_l191_cb775d94fb_1.get()
        local_t2p_l192_b4c235048b_2 = local_t2p_l192_b4c235048b_2._value if not local_t2p_l192_b4c235048b_2._state else local_t2p_l192_b4c235048b_2.get()
        local_t2p_l193_447a231ebb_3 = local_t2p_l193_447a231ebb_3._value if not local_t2p_l193_447a231ebb_3._state else local_t2p_l193_447a231ebb_3.get()
        local_t2p_l195_c327a541d6_5 = local_t2p_l195_c327a541d6_5._value if not local_t2p_l195_c327a541d6_5._state else local_t2p_l195_c327a541d6_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64, unit_51fda80c043a, unit_9e9201baafa1
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        _linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64 = True
    try:
        value_7 = local_t2p_l190_f685e4f0ec_0
        value_8 = local_t2p_l191_cb775d94fb_1
        value_9 = local_t2p_l195_c327a541d6_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l192_b4c235048b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l193_447a231ebb_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l195_c327a541d6_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d = False
def fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d(state, local_t2p_l399_3667e9a70a_0, local_t2p_l400_502dc902b0_1, local_t2p_l401_708029a851_2, local_t2p_l402_f15f260e94_3, local_t2p_l403_6b35d8057f_4, local_t2p_l404_5f22ac6c13_5, local_t2p_l405_1e5446f27f_6, local_t2p_l406_d8306e591d_7, local_t2p_l407_abe4c55afc_8, local_t2p_l408_0278637f05_9, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d"
    if not _by_value:
        local_t2p_l399_3667e9a70a_0 = local_t2p_l399_3667e9a70a_0._value if not local_t2p_l399_3667e9a70a_0._state else local_t2p_l399_3667e9a70a_0.get()
        local_t2p_l400_502dc902b0_1 = local_t2p_l400_502dc902b0_1._value if not local_t2p_l400_502dc902b0_1._state else local_t2p_l400_502dc902b0_1.get()
        local_t2p_l401_708029a851_2 = local_t2p_l401_708029a851_2._value if not local_t2p_l401_708029a851_2._state else local_t2p_l401_708029a851_2.get()
        local_t2p_l402_f15f260e94_3 = local_t2p_l402_f15f260e94_3._value if not local_t2p_l402_f15f260e94_3._state else local_t2p_l402_f15f260e94_3.get()
        local_t2p_l403_6b35d8057f_4 = local_t2p_l403_6b35d8057f_4._value if not local_t2p_l403_6b35d8057f_4._state else local_t2p_l403_6b35d8057f_4.get()
        local_t2p_l404_5f22ac6c13_5 = local_t2p_l404_5f22ac6c13_5._value if not local_t2p_l404_5f22ac6c13_5._state else local_t2p_l404_5f22ac6c13_5.get()
        local_t2p_l405_1e5446f27f_6 = local_t2p_l405_1e5446f27f_6._value if not local_t2p_l405_1e5446f27f_6._state else local_t2p_l405_1e5446f27f_6.get()
        local_t2p_l406_d8306e591d_7 = local_t2p_l406_d8306e591d_7._value if not local_t2p_l406_d8306e591d_7._state else local_t2p_l406_d8306e591d_7.get()
        local_t2p_l408_0278637f05_9 = local_t2p_l408_0278637f05_9._value if not local_t2p_l408_0278637f05_9._state else local_t2p_l408_0278637f05_9.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d, unit_010ddc700f9b, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d = True
    try:
        value_11 = local_t2p_l399_3667e9a70a_0
        value_12 = local_t2p_l400_502dc902b0_1
        value_13 = local_t2p_l401_708029a851_2
        value_14 = local_t2p_l402_f15f260e94_3
        value_15 = local_t2p_l403_6b35d8057f_4
        value_16 = local_t2p_l404_5f22ac6c13_5
        value_17 = local_t2p_l408_0278637f05_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l405_1e5446f27f_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l406_d8306e591d_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l408_0278637f05_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = local_t2p_l408_0278637f05_9
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 1.0, True)
        value_27 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff = False
def fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff(state, local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, local_t2p_l571_1d9b267f7c_3, local_t2p_l572_9c6a68fa26_4, local_t2p_l573_faea95a5e7_5, local_t2p_l574_0796ad2be3_6, local_t2p_l575_47f4bb310b_7, local_t2p_l576_40d0b7954d_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff"
    if not _by_value:
        local_t2p_l568_4d938ee070_0 = local_t2p_l568_4d938ee070_0._value if not local_t2p_l568_4d938ee070_0._state else local_t2p_l568_4d938ee070_0.get()
        local_t2p_l569_e4066fede4_1 = local_t2p_l569_e4066fede4_1._value if not local_t2p_l569_e4066fede4_1._state else local_t2p_l569_e4066fede4_1.get()
        local_t2p_l570_031a6232cd_2 = local_t2p_l570_031a6232cd_2._value if not local_t2p_l570_031a6232cd_2._state else local_t2p_l570_031a6232cd_2.get()
        local_t2p_l571_1d9b267f7c_3 = local_t2p_l571_1d9b267f7c_3._value if not local_t2p_l571_1d9b267f7c_3._state else local_t2p_l571_1d9b267f7c_3.get()
        local_t2p_l576_40d0b7954d_8 = local_t2p_l576_40d0b7954d_8._value if not local_t2p_l576_40d0b7954d_8._state else local_t2p_l576_40d0b7954d_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff = True
    try:
        value_10 = local_t2p_l571_1d9b267f7c_3
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l577_ad277bd12b_13 = value_13
        value_15 = local_t2p_l577_ad277bd12b_13
        value_16 = local_t2p_l568_4d938ee070_0
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "observeElementRect", value_17, True)
        value_19 = local_t2p_l577_ad277bd12b_13
        value_20 = local_t2p_l569_e4066fede4_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "observeElementOffset", value_21, True)
        value_23 = local_t2p_l577_ad277bd12b_13
        value_24 = local_t2p_l570_031a6232cd_2
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "scrollToFn", value_25, True)
        value_27 = local_t2p_l577_ad277bd12b_13
        value_28 = local_t2p_l576_40d0b7954d_8
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_27, value_28, True)
        value_30 = local_t2p_l577_ad277bd12b_13
        value_31 = value_30
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l578_3cf192e1e4_33 = _Cell(value_33)
        value_35 = local_t2p_l578_3cf192e1e4_33
        value_36 = value_35
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_36, "useVirtualizerBase", True, True)
        return value_37
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f = False
def fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f(state, local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3, local_t2p_l583_86a49d153c_4, local_t2p_l584_57f02854f9_5, local_t2p_l585_ac66cdd81c_6, local_t2p_l586_d888c7611e_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f"
    if not _by_value:
        local_t2p_l579_5663c96628_0 = local_t2p_l579_5663c96628_0._value if not local_t2p_l579_5663c96628_0._state else local_t2p_l579_5663c96628_0.get()
        local_t2p_l580_2e3b90f1e5_1 = local_t2p_l580_2e3b90f1e5_1._value if not local_t2p_l580_2e3b90f1e5_1._state else local_t2p_l580_2e3b90f1e5_1.get()
        local_t2p_l581_a21ccbd132_2 = local_t2p_l581_a21ccbd132_2._value if not local_t2p_l581_a21ccbd132_2._state else local_t2p_l581_a21ccbd132_2.get()
        local_t2p_l582_9d7e92cd4c_3 = local_t2p_l582_9d7e92cd4c_3._value if not local_t2p_l582_9d7e92cd4c_3._state else local_t2p_l582_9d7e92cd4c_3.get()
        local_t2p_l583_86a49d153c_4 = local_t2p_l583_86a49d153c_4._value if not local_t2p_l583_86a49d153c_4._state else local_t2p_l583_86a49d153c_4.get()
        local_t2p_l584_57f02854f9_5 = local_t2p_l584_57f02854f9_5._value if not local_t2p_l584_57f02854f9_5._state else local_t2p_l584_57f02854f9_5.get()
        local_t2p_l585_ac66cdd81c_6 = local_t2p_l585_ac66cdd81c_6._value if not local_t2p_l585_ac66cdd81c_6._state else local_t2p_l585_ac66cdd81c_6.get()
        local_t2p_l586_d888c7611e_7 = local_t2p_l586_d888c7611e_7._value if not local_t2p_l586_d888c7611e_7._state else local_t2p_l586_d888c7611e_7.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f = True
    try:
        value_9 = local_t2p_l579_5663c96628_0
        value_10 = local_t2p_l580_2e3b90f1e5_1
        value_11 = local_t2p_l581_a21ccbd132_2
        value_12 = local_t2p_l582_9d7e92cd4c_3
        value_13 = local_t2p_l586_d888c7611e_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l583_86a49d153c_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l584_57f02854f9_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l585_ac66cdd81c_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l586_d888c7611e_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b = False
def fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b(state, local_t2p_l587_ef53ba7415_0, local_t2p_l588_bc059e6636_1, local_t2p_l589_4a5b73129b_2):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "document", True, True)
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = "undefined"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
            value_14 = value_15
        else:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_14 = value_16
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3(state, local_t2p_l620_e3a4465859_0, local_t2p_l621_978a7447ec_1, local_t2p_l622_45ac3b43a3_2, local_t2p_l623_9ee99d117b_3, local_t2p_l624_a8286437f2_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3"
    if not _by_value:
        local_t2p_l623_9ee99d117b_3 = local_t2p_l623_9ee99d117b_3._value if not local_t2p_l623_9ee99d117b_3._state else local_t2p_l623_9ee99d117b_3.get()
        local_t2p_l624_a8286437f2_4 = local_t2p_l624_a8286437f2_4._value if not local_t2p_l624_a8286437f2_4._state else local_t2p_l624_a8286437f2_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l625_0c37b66775_6 = value_6
        value_8 = local_t2p_l625_0c37b66775_6
        value_9 = "abs"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l626_61cc1c48af_11 = value_11
        value_13 = local_t2p_l625_0c37b66775_6
        value_14 = local_t2p_l626_61cc1c48af_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l627_ec02110cf1_15 = value_15
        value_17 = local_t2p_l627_ec02110cf1_15
        value_18 = local_t2p_l625_0c37b66775_6
        value_19 = local_t2p_l626_61cc1c48af_11
        value_20 = local_t2p_l623_9ee99d117b_3
        value_21 = local_t2p_l624_a8286437f2_4
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_20, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l628_7e537a3793_24 = _Cell(value_24)
        value_26 = local_t2p_l628_7e537a3793_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_27, True)
        value_29 = value_28
        value_30 = 1.01
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_29, value_31, "Lt", True)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061"
    if not _by_value:
        local_t2p_l707_808941561b_0 = local_t2p_l707_808941561b_0._value if not local_t2p_l707_808941561b_0._state else local_t2p_l707_808941561b_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mtp", False, True)
        local_t2p_l711_e6ca9a797e_5 = value_5
        value_7 = local_t2p_l707_808941561b_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = 0.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = value_11
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = local_t2p_l707_808941561b_0
            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "navigator", True, True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = "undefined"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_22, value_24, True)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = False
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
            local_t2p_l712_bf83713cf2_30 = value_30
            value_32 = local_t2p_l707_808941561b_0
            value_33 = local_t2p_l712_bf83713cf2_30
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_32, value_33, True)
            value_35 = local_t2p_l712_bf83713cf2_30
            value_36 = value_35
            value_37 = value_36
            return value_37
        else:
            pass
        value_38 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/iP(hone|od|ad)/", True)
        local_t2p_l713_5ca124dbfe_38 = value_38
        value_40 = local_t2p_l713_5ca124dbfe_38
        value_41 = "test"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l714_8cfc59fefb_43 = value_43
        value_45 = local_t2p_l713_5ca124dbfe_38
        value_46 = local_t2p_l714_8cfc59fefb_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l715_cfe8407563_47 = value_47
        value_49 = local_t2p_l715_cfe8407563_47
        value_50 = local_t2p_l713_5ca124dbfe_38
        value_51 = local_t2p_l714_8cfc59fefb_43
        value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "navigator", True, True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "userAgent", True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l716_627dc18c6e_55 = _Cell(value_55)
        value_57 = local_t2p_l716_627dc18c6e_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_58, True)
        value_60 = value_59
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
        if value_61:
            value_62 = True
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
            local_t2p_l717_52e2ccf3b4_63 = value_63
            value_65 = local_t2p_l707_808941561b_0
            value_66 = local_t2p_l717_52e2ccf3b4_63
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_65, value_66, True)
            value_68 = local_t2p_l717_52e2ccf3b4_63
            value_69 = value_68
            value_70 = value_69
            return value_70
        else:
            pass
        value_71 = local_t2p_l711_e6ca9a797e_5
        value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "navigator", True, True)
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "maxTouchPoints", True)
        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_73, True)
        value_75 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "navigator", True, True)
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "platform", True)
        value_77 = "MacIntel"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_76, value_78, True)
        value_80 = value_79
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
        local_t2p_l718_7619bdef54_81 = _Cell(value_81)
        while True:
            value_83 = True
            if not value_83:
                break
            try:
                value_84 = local_t2p_l718_7619bdef54_81._value if not local_t2p_l718_7619bdef54_81._state else local_t2p_l718_7619bdef54_81.get()
                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
                if value_85:
                    value_86 = local_t2p_l711_e6ca9a797e_5
                    value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
                    value_88 = 0.0
                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_91 = value_90
                    value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_87, value_91, True)
                    value_93 = not (value_92)
                    value_94 = value_93
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                    local_t2p_l718_7619bdef54_81._value = value_95
                    local_t2p_l718_7619bdef54_81._state = 0
                else:
                    raise _Break()
                value_96 = local_t2p_l718_7619bdef54_81._value if not local_t2p_l718_7619bdef54_81._state else local_t2p_l718_7619bdef54_81.get()
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_96, True)
                if value_97:
                    value_98 = local_t2p_l711_e6ca9a797e_5
                    value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
                    value_100 = 0.0
                    value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                    value_102 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_99, value_101, "Gt", True)
                    value_103 = value_102
                    value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                    local_t2p_l718_7619bdef54_81._value = value_104
                    local_t2p_l718_7619bdef54_81._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_105 = local_t2p_l718_7619bdef54_81._value if not local_t2p_l718_7619bdef54_81._state else local_t2p_l718_7619bdef54_81.get()
        value_106 = value_105
        local_t2p_l719_923b901014_106 = value_106
        value_108 = local_t2p_l707_808941561b_0
        value_109 = local_t2p_l719_923b901014_106
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_108, value_109, True)
        value_111 = local_t2p_l719_923b901014_106
        value_112 = value_111
        value_113 = value_112
        return value_113
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_114
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4(state, local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, local_t2p_l783_2669cbf378_2, local_t2p_l784_c1f4f6aa18_3, local_t2p_l785_e1d90031cb_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4"
    if not _by_value:
        local_t2p_l781_c47e86511d_0 = local_t2p_l781_c47e86511d_0._value if not local_t2p_l781_c47e86511d_0._state else local_t2p_l781_c47e86511d_0.get()
        local_t2p_l785_e1d90031cb_4 = local_t2p_l785_e1d90031cb_4._value if not local_t2p_l785_e1d90031cb_4._state else local_t2p_l785_e1d90031cb_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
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
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "width", False, True)
        local_t2p_l786_6ad99cade3_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "height", False, True)
        local_t2p_l787_046bc2e8f1_8 = value_8
        value_10 = local_t2p_l785_e1d90031cb_4
        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_10, True)
        local_t2p_l788_cc7389185a_11 = value_11
        value_13 = local_t2p_l786_6ad99cade3_6
        value_14 = local_t2p_l788_cc7389185a_11
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "width", True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15, True)
        value_17 = local_t2p_l787_046bc2e8f1_8
        value_18 = local_t2p_l788_cc7389185a_11
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "height", True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_19, True)
        value_21 = local_t2p_l781_c47e86511d_0
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l789_b9b5eeef75_23 = value_23
        value_25 = local_t2p_l789_b9b5eeef75_23
        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l790_c854a6275b_26 = value_26
        value_28 = local_t2p_l790_c854a6275b_26
        value_29 = "round"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l791_77a3dcc44d_31 = value_31
        value_33 = local_t2p_l790_c854a6275b_26
        value_34 = local_t2p_l791_77a3dcc44d_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l792_e80decd9ae_35 = value_35
        value_37 = local_t2p_l792_e80decd9ae_35
        value_38 = local_t2p_l790_c854a6275b_26
        value_39 = local_t2p_l791_77a3dcc44d_31
        value_40 = local_t2p_l786_6ad99cade3_6
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l793_344a959441_43 = _Cell(value_43)
        value_45 = local_t2p_l793_344a959441_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_46, True)
        value_48 = value_47
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "width", value_48, True)
        value_50 = local_t2p_l789_b9b5eeef75_23
        value_51 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l794_27b0d47a26_51 = value_51
        value_53 = local_t2p_l794_27b0d47a26_51
        value_54 = "round"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
        local_t2p_l795_04ea3e215e_56 = value_56
        value_58 = local_t2p_l794_27b0d47a26_51
        value_59 = local_t2p_l795_04ea3e215e_56
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
        local_t2p_l796_5bc983b448_60 = value_60
        value_62 = local_t2p_l796_5bc983b448_60
        value_63 = local_t2p_l794_27b0d47a26_51
        value_64 = local_t2p_l795_04ea3e215e_56
        value_65 = local_t2p_l787_046bc2e8f1_8
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l797_4bfa0013d6_68 = _Cell(value_68)
        value_70 = local_t2p_l797_4bfa0013d6_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_71, True)
        value_73 = value_72
        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "height", value_73, True)
        value_75 = local_t2p_l789_b9b5eeef75_23
        value_76 = value_75
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_77], 1)
        local_t2p_l798_4cfe301086_78 = _Cell(value_78)
        value_80 = local_t2p_l798_4cfe301086_78
        value_81 = value_80
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_81, "cb", True, True)
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_83
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708 = False
def fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708(state, local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1, local_t2p_l801_04995216b3_2, local_t2p_l802_ff0ab0d4d6_3, local_t2p_l803_d977491218_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708"
    if not _by_value:
        local_t2p_l799_63244c57b8_0 = local_t2p_l799_63244c57b8_0._value if not local_t2p_l799_63244c57b8_0._state else local_t2p_l799_63244c57b8_0.get()
        local_t2p_l800_01416cdfca_1 = local_t2p_l800_01416cdfca_1._value if not local_t2p_l800_01416cdfca_1._state else local_t2p_l800_01416cdfca_1.get()
        local_t2p_l801_04995216b3_2 = local_t2p_l801_04995216b3_2._value if not local_t2p_l801_04995216b3_2._state else local_t2p_l801_04995216b3_2.get()
        local_t2p_l803_d977491218_4 = local_t2p_l803_d977491218_4._value if not local_t2p_l803_d977491218_4._state else local_t2p_l803_d977491218_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708 = True
    try:
        value_6 = local_t2p_l799_63244c57b8_0
        value_7 = local_t2p_l803_d977491218_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l800_01416cdfca_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l801_04995216b3_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l803_d977491218_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c = False
def fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c(state, local_t2p_l1065_b6437e2bdf_0, local_t2p_l1066_a9cef2f0ee_1, local_t2p_l1067_c3e4b71e2a_2, local_t2p_l1068_9c6f4a6a20_3, local_t2p_l1069_35e641afb9_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c"
    if not _by_value:
        local_t2p_l1065_b6437e2bdf_0 = local_t2p_l1065_b6437e2bdf_0._value if not local_t2p_l1065_b6437e2bdf_0._state else local_t2p_l1065_b6437e2bdf_0.get()
        local_t2p_l1066_a9cef2f0ee_1 = local_t2p_l1066_a9cef2f0ee_1._value if not local_t2p_l1066_a9cef2f0ee_1._state else local_t2p_l1066_a9cef2f0ee_1.get()
        local_t2p_l1067_c3e4b71e2a_2 = local_t2p_l1067_c3e4b71e2a_2._value if not local_t2p_l1067_c3e4b71e2a_2._state else local_t2p_l1067_c3e4b71e2a_2.get()
        local_t2p_l1069_35e641afb9_4 = local_t2p_l1069_35e641afb9_4._value if not local_t2p_l1069_35e641afb9_4._state else local_t2p_l1069_35e641afb9_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c, unit_51fda80c043a, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c = True
    try:
        value_6 = local_t2p_l1065_b6437e2bdf_0
        value_7 = local_t2p_l1069_35e641afb9_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1066_a9cef2f0ee_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1067_c3e4b71e2a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1069_35e641afb9_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2 = False
def fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2(state, local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1, local_t2p_l1378_074fdf6454_2, local_t2p_l1379_4a04cc4616_3, local_t2p_l1380_0cf11bbdad_4, local_t2p_l1381_01a430b33d_5, local_t2p_l1382_39d7107cdb_6, local_t2p_l1383_af411e62a2_7, local_t2p_l1384_fdd4fd397e_8, local_t2p_l1385_7ba36f6e3a_9, local_t2p_l1386_3afbee3b07_10, local_t2p_l1387_105cce1737_11, local_t2p_l1388_4c3a0f93fa_12, local_t2p_l1389_9c7da1fcaa_13, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2"
    if not _by_value:
        local_t2p_l1376_1843ceeb01_0 = local_t2p_l1376_1843ceeb01_0._value if not local_t2p_l1376_1843ceeb01_0._state else local_t2p_l1376_1843ceeb01_0.get()
        local_t2p_l1377_36a11e78b3_1 = local_t2p_l1377_36a11e78b3_1._value if not local_t2p_l1377_36a11e78b3_1._state else local_t2p_l1377_36a11e78b3_1.get()
        local_t2p_l1378_074fdf6454_2 = local_t2p_l1378_074fdf6454_2._value if not local_t2p_l1378_074fdf6454_2._state else local_t2p_l1378_074fdf6454_2.get()
        local_t2p_l1379_4a04cc4616_3 = local_t2p_l1379_4a04cc4616_3._value if not local_t2p_l1379_4a04cc4616_3._state else local_t2p_l1379_4a04cc4616_3.get()
        local_t2p_l1380_0cf11bbdad_4 = local_t2p_l1380_0cf11bbdad_4._value if not local_t2p_l1380_0cf11bbdad_4._state else local_t2p_l1380_0cf11bbdad_4.get()
        local_t2p_l1381_01a430b33d_5 = local_t2p_l1381_01a430b33d_5._value if not local_t2p_l1381_01a430b33d_5._state else local_t2p_l1381_01a430b33d_5.get()
        local_t2p_l1382_39d7107cdb_6 = local_t2p_l1382_39d7107cdb_6._value if not local_t2p_l1382_39d7107cdb_6._state else local_t2p_l1382_39d7107cdb_6.get()
        local_t2p_l1383_af411e62a2_7 = local_t2p_l1383_af411e62a2_7._value if not local_t2p_l1383_af411e62a2_7._state else local_t2p_l1383_af411e62a2_7.get()
        local_t2p_l1384_fdd4fd397e_8 = local_t2p_l1384_fdd4fd397e_8._value if not local_t2p_l1384_fdd4fd397e_8._state else local_t2p_l1384_fdd4fd397e_8.get()
        local_t2p_l1385_7ba36f6e3a_9 = local_t2p_l1385_7ba36f6e3a_9._value if not local_t2p_l1385_7ba36f6e3a_9._state else local_t2p_l1385_7ba36f6e3a_9.get()
        local_t2p_l1386_3afbee3b07_10 = local_t2p_l1386_3afbee3b07_10._value if not local_t2p_l1386_3afbee3b07_10._state else local_t2p_l1386_3afbee3b07_10.get()
        local_t2p_l1387_105cce1737_11 = local_t2p_l1387_105cce1737_11._value if not local_t2p_l1387_105cce1737_11._state else local_t2p_l1387_105cce1737_11.get()
        local_t2p_l1388_4c3a0f93fa_12 = local_t2p_l1388_4c3a0f93fa_12._value if not local_t2p_l1388_4c3a0f93fa_12._state else local_t2p_l1388_4c3a0f93fa_12.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2, unit_4029e073410b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2 = True
    try:
        value_15 = local_t2p_l1376_1843ceeb01_0
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1377_36a11e78b3_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1378_074fdf6454_2
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1379_4a04cc4616_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1380_0cf11bbdad_4
        value_24 = local_t2p_l1381_01a430b33d_5
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1382_39d7107cdb_6
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l1383_af411e62a2_7
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l1384_fdd4fd397e_8
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l1385_7ba36f6e3a_9
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l1386_3afbee3b07_10
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l1387_105cce1737_11
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l1388_4c3a0f93fa_12
        value_39 = unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2(state, value_16, value_18, value_20, value_22, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_38, True)
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522 = False
def fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522(state, local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2, local_t2p_l1585_321631bf4c_3, local_t2p_l1586_768e866e13_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522"
    if not _by_value:
        local_t2p_l1582_c8f5bd2fef_0 = local_t2p_l1582_c8f5bd2fef_0._value if not local_t2p_l1582_c8f5bd2fef_0._state else local_t2p_l1582_c8f5bd2fef_0.get()
        local_t2p_l1583_a645ce4491_1 = local_t2p_l1583_a645ce4491_1._value if not local_t2p_l1583_a645ce4491_1._state else local_t2p_l1583_a645ce4491_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522, unit_010ddc700f9b, unit_232313f05355, unit_408a44ecdc23, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e42c445a551a, unit_e68ed830658d, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_ro", True, True)
        local_t2p_l1587_003c71ccc2_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "get", False, True)
        local_t2p_l1588_00f54d98b5_8 = value_8
        value_10 = local_t2p_l1587_003c71ccc2_6
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_11, True)
        value_13 = local_t2p_l1588_00f54d98b5_8
        value_14 = local_t2p_l1582_c8f5bd2fef_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1583_a645ce4491_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1587_003c71ccc2_6
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                return value_20(value_22, value_25, value_27)
            return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063), (state, capture0, capture1, capture2,))
        value_28 = value_20(value_15, value_17, value_19)
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "()=>{if(_ro)return _ro;if(!this.targetWindow||!this.targetWindow.ResizeObserver)return null;return _ro=new this.targetWindow.ResizeObserver(entries=>{entries.forEach(entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()})})}", False, True, value_28, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_29, True)
        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1589_cb5f17c588_31 = value_31
        value_33 = local_t2p_l1589_cb5f17c588_31
        value_34 = local_t2p_l1582_c8f5bd2fef_0
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l1587_003c71ccc2_6
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l1588_00f54d98b5_8
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                value_43 = capture1._value if not capture1._state else capture1.get()
                value_44 = _Cell(value_43)
                value_45 = capture2._value if not capture2._state else capture2.get()
                value_46 = _Cell(value_45)
                return value_40(value_42, value_44, value_46)
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd), (state, capture0, capture1, capture2,))
        value_47 = value_40(value_35, value_37, value_39)
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "disconnect", 0.0, "()=>{var _a;(_a=get())==null||_a.disconnect();_ro=null}", False, True, value_47, True)
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, "disconnect", value_48, True)
        value_50 = local_t2p_l1589_cb5f17c588_31
        value_51 = local_t2p_l1582_c8f5bd2fef_0
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l1588_00f54d98b5_8
        value_54 = _Cell(value_53)
        def value_55(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7621____c321fa75ca(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _Cell(value_56)
                value_58 = capture1._value if not capture1._state else capture1.get()
                value_59 = _Cell(value_58)
                return value_55(value_57, value_59)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7621____c321fa75ca, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7621____c321fa75ca), (state, capture0, capture1,))
        value_60 = value_55(value_52, value_54)
        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observe", 1.0, "target=>{var _a;return(_a=get())==null?void 0:_a.observe(target,{box:`border-box`})}", False, True, value_60, True)
        value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "observe", value_61, True)
        value_63 = local_t2p_l1589_cb5f17c588_31
        value_64 = local_t2p_l1582_c8f5bd2fef_0
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l1588_00f54d98b5_8
        value_67 = _Cell(value_66)
        def value_68(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_69 = capture0._value if not capture0._state else capture0.get()
                value_70 = _Cell(value_69)
                value_71 = capture1._value if not capture1._state else capture1.get()
                value_72 = _Cell(value_71)
                return value_68(value_70, value_72)
            return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b), (state, capture0, capture1,))
        value_73 = value_68(value_65, value_67)
        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "unobserve", 1.0, "target=>{var _a;return(_a=get())==null?void 0:_a.unobserve(target)}", False, True, value_73, True)
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_63, "unobserve", value_74, True)
        value_76 = local_t2p_l1589_cb5f17c588_31
        value_77 = value_76
        return value_77
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_78
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409 = False
def fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409(state, local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1610_c5bb484954_5, local_t2p_l1611_a7bad2e2da_6, local_t2p_l1612_1332455529_7, local_t2p_l1613_74a1aac59d_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409"
    if not _by_value:
        local_t2p_l1605_60750d9a57_0 = local_t2p_l1605_60750d9a57_0._value if not local_t2p_l1605_60750d9a57_0._state else local_t2p_l1605_60750d9a57_0.get()
        local_t2p_l1606_9baef8b129_1 = local_t2p_l1606_9baef8b129_1._value if not local_t2p_l1606_9baef8b129_1._state else local_t2p_l1606_9baef8b129_1.get()
        local_t2p_l1607_c66fa577de_2 = local_t2p_l1607_c66fa577de_2._value if not local_t2p_l1607_c66fa577de_2._state else local_t2p_l1607_c66fa577de_2.get()
        local_t2p_l1608_e83a8139ff_3 = local_t2p_l1608_e83a8139ff_3._value if not local_t2p_l1608_e83a8139ff_3._state else local_t2p_l1608_e83a8139ff_3.get()
        local_t2p_l1609_1393d963e2_4 = local_t2p_l1609_1393d963e2_4._value if not local_t2p_l1609_1393d963e2_4._state else local_t2p_l1609_1393d963e2_4.get()
        local_t2p_l1613_74a1aac59d_8 = local_t2p_l1613_74a1aac59d_8._value if not local_t2p_l1613_74a1aac59d_8._state else local_t2p_l1613_74a1aac59d_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e4a160effbf3, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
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
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l1614_dc3e676bc8_10 = value_10
        value_12 = local_t2p_l1614_dc3e676bc8_10
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_b", True, True)
        local_t2p_l1615_5019fb7d16_15 = value_15
        value_17 = local_t2p_l1615_5019fb7d16_15
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "merged", False, True)
        local_t2p_l1616_53e1bde191_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevOptions", False, True)
        local_t2p_l1617_f1611a09e7_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "anchor", True, True)
        local_t2p_l1618_0b7ee226e5_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "followOnAppend", True, True)
        local_t2p_l1619_815cffc3c1_26 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "edgeKeysChanged", True, True)
        local_t2p_l1620_77574b5ffb_28 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "anchorResolved", True, True)
        local_t2p_l1621_5eca5aa561_30 = value_30
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "anchorDelta", True, True)
        local_t2p_l1622_fa4d1e5576_32 = value_32
        value_34 = local_t2p_l1616_53e1bde191_20
        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1623_8aa01d5e3c_35 = value_35
        value_37 = local_t2p_l1623_8aa01d5e3c_35
        value_38 = False
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, "debug", value_39, True)
        value_41 = local_t2p_l1623_8aa01d5e3c_35
        value_42 = 0.0
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "initialOffset", value_43, True)
        value_45 = local_t2p_l1623_8aa01d5e3c_35
        value_46 = 1.0
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_45, "overscan", value_47, True)
        value_49 = local_t2p_l1623_8aa01d5e3c_35
        value_50 = 0.0
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "paddingStart", value_51, True)
        value_53 = local_t2p_l1623_8aa01d5e3c_35
        value_54 = 0.0
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "paddingEnd", value_55, True)
        value_57 = local_t2p_l1623_8aa01d5e3c_35
        value_58 = 0.0
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "scrollPaddingStart", value_59, True)
        value_61 = local_t2p_l1623_8aa01d5e3c_35
        value_62 = 0.0
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_61, "scrollPaddingEnd", value_63, True)
        value_65 = local_t2p_l1623_8aa01d5e3c_35
        value_66 = False
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_65, "horizontal", value_67, True)
        value_69 = local_t2p_l1623_8aa01d5e3c_35
        value_70 = local_t2p_l1607_c66fa577de_2
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "getItemKey", value_71, True)
        value_73 = local_t2p_l1623_8aa01d5e3c_35
        value_74 = local_t2p_l1608_e83a8139ff_3
        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "rangeExtractor", value_75, True)
        value_77 = local_t2p_l1623_8aa01d5e3c_35
        value_78 = local_t2p_l1605_60750d9a57_0
        value_79 = _Cell(value_78)
        def value_80(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_81 = capture0._value if not capture0._state else capture0.get()
                value_82 = _Cell(value_81)
                return value_80(value_82)
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be), (state, capture0,))
        value_83 = value_80(value_79)
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onChange", 0.0, "()=>{}", False, True, value_83, True)
        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, "onChange", value_84, True)
        value_86 = local_t2p_l1623_8aa01d5e3c_35
        value_87 = local_t2p_l1609_1393d963e2_4
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "measureElement", value_88, True)
        value_90 = local_t2p_l1623_8aa01d5e3c_35
        value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1624_6b6b94acf3_91 = value_91
        value_93 = local_t2p_l1624_6b6b94acf3_91
        value_94 = 0.0
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_94,))
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_93, "width", value_95, True)
        value_97 = local_t2p_l1624_6b6b94acf3_91
        value_98 = 0.0
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_98,))
        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_97, "height", value_99, True)
        value_101 = local_t2p_l1624_6b6b94acf3_91
        value_102 = value_101
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_90, "initialRect", value_102, True)
        value_104 = local_t2p_l1623_8aa01d5e3c_35
        value_105 = 0.0
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_105,))
        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_104, "scrollMargin", value_106, True)
        value_108 = local_t2p_l1623_8aa01d5e3c_35
        value_109 = 0.0
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_109,))
        value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_108, "gap", value_110, True)
        value_112 = local_t2p_l1623_8aa01d5e3c_35
        value_113 = "data-index"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "indexAttribute", value_114, True)
        value_116 = local_t2p_l1623_8aa01d5e3c_35
        value_117 = _Vector([], 0)
        local_t2p_l1625_475a7b3033_117 = _Cell(value_117)
        value_119 = local_t2p_l1625_475a7b3033_117
        value_120 = value_119
        value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_120, True)
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_116, "initialMeasurementsCache", value_121, True)
        value_123 = local_t2p_l1623_8aa01d5e3c_35
        value_124 = 1.0
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
        value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_123, "lanes", value_125, True)
        value_127 = local_t2p_l1623_8aa01d5e3c_35
        value_128 = "start"
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_127, "anchorTo", value_129, True)
        value_131 = local_t2p_l1623_8aa01d5e3c_35
        value_132 = False
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "followOnAppend", value_133, True)
        value_135 = local_t2p_l1623_8aa01d5e3c_35
        value_136 = 1.0
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_136,))
        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_135, "scrollEndThreshold", value_137, True)
        value_139 = local_t2p_l1623_8aa01d5e3c_35
        value_140 = 150.0
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_140,))
        value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_139, "isScrollingResetDelay", value_141, True)
        value_143 = local_t2p_l1623_8aa01d5e3c_35
        value_144 = True
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
        value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, "enabled", value_145, True)
        value_147 = local_t2p_l1623_8aa01d5e3c_35
        value_148 = False
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_147, "isRtl", value_149, True)
        value_151 = local_t2p_l1623_8aa01d5e3c_35
        value_152 = False
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
        value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "useScrollendEvent", value_153, True)
        value_155 = local_t2p_l1623_8aa01d5e3c_35
        value_156 = False
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "useAnimationFrameWithResizeObserver", value_157, True)
        value_159 = local_t2p_l1623_8aa01d5e3c_35
        value_160 = "estimate"
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
        value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "laneAssignmentMode", value_161, True)
        value_163 = local_t2p_l1623_8aa01d5e3c_35
        value_164 = False
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_164,))
        value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_163, "useCachedMeasurements", value_165, True)
        value_167 = local_t2p_l1623_8aa01d5e3c_35
        value_168 = value_167
        value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_168, True)
        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l1626_4b7331ba58_170 = value_170
        value_172 = local_t2p_l1613_74a1aac59d_8
        value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_172, True)
        local_t2p_l1627_840b758a66_173 = value_173
        while True:
            value_175 = local_t2p_l1627_840b758a66_173
            value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_175, True)
            value_177 = value_176
            if not value_177:
                break
            try:
                value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l1628_92e2eb1007_178 = value_178
                value_180 = local_t2p_l1628_92e2eb1007_178
                value_181 = local_t2p_l1627_840b758a66_173
                value_182 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_181, True)
                value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_180, value_182, True)
                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "v", False, True)
                local_t2p_l1629_225115dc4e_184 = value_184
                value_186 = local_t2p_l1629_225115dc4e_184
                value_187 = local_t2p_l1613_74a1aac59d_8
                value_188 = local_t2p_l1628_92e2eb1007_178
                value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
                value_190 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_187, value_189, True)
                value_191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_190, True)
                value_192 = local_t2p_l1629_225115dc4e_184
                value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192, True)
                def value_194():
                    nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                    value_195 = 0.0
                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_195,))
                    value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_198 = value_197
                    return value_198
                value_199 = value_194()
                value_200 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_193, value_199, True)
                value_201 = not (value_200)
                value_202 = value_201
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_202,))
                value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_203, True)
                if value_204:
                    def value_205():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_206 = local_t2p_l1616_53e1bde191_20
                        value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206, True)
                        local_t2p_l1630_53c0918757_207 = value_207
                        value_209 = local_t2p_l1628_92e2eb1007_178
                        value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209, True)
                        local_t2p_l1631_2c12d76c13_210 = value_210
                        value_212 = local_t2p_l1629_225115dc4e_184
                        value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
                        local_t2p_l1632_02766829db_213 = value_213
                        value_215 = local_t2p_l1630_53c0918757_207
                        value_216 = local_t2p_l1631_2c12d76c13_210
                        value_217 = local_t2p_l1632_02766829db_213
                        value_218 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_215, value_216, value_217, True, True)
                        value_219 = local_t2p_l1632_02766829db_213
                        value_220 = value_219
                        value_221 = value_220
                    value_205()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_222 = local_t2p_l1617_f1611a09e7_22
        value_223 = local_t2p_l1606_9baef8b129_1
        value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_223, "options", True)
        value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_222, value_224, True)
        value_226 = local_t2p_l1618_0b7ee226e5_24
        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_227, True)
        value_229 = local_t2p_l1619_815cffc3c1_26
        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_231 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_229, value_230, True)
        value_232 = local_t2p_l1620_77574b5ffb_28
        value_233 = False
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_233,))
        value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_232, value_234, True)
        value_236 = local_t2p_l1617_f1611a09e7_22
        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
        value_238 = 0.0
        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_238,))
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_241 = value_240
        value_242 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_237, value_241, True)
        value_243 = not (value_242)
        value_244 = value_243
        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_244,))
        local_t2p_l1633_6d1d37446e_245 = _Cell(value_245)
        while True:
            value_247 = True
            if not value_247:
                break
            try:
                value_248 = local_t2p_l1633_6d1d37446e_245._value if not local_t2p_l1633_6d1d37446e_245._state else local_t2p_l1633_6d1d37446e_245.get()
                value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_248, True)
                if value_249:
                    def value_250():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_251 = local_t2p_l1617_f1611a09e7_22
                        value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251, True)
                        value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_252, "enabled", True)
                        local_t2p_l1633_6d1d37446e_245._value = value_253
                        local_t2p_l1633_6d1d37446e_245._state = 0
                    value_250()
                else:
                    def value_254():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        raise _Break()
                    value_254()
                value_255 = local_t2p_l1633_6d1d37446e_245._value if not local_t2p_l1633_6d1d37446e_245._state else local_t2p_l1633_6d1d37446e_245.get()
                value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_255, True)
                if value_256:
                    def value_257():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_258 = local_t2p_l1616_53e1bde191_20
                        value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258, True)
                        value_260 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_259, "enabled", True)
                        local_t2p_l1633_6d1d37446e_245._value = value_260
                        local_t2p_l1633_6d1d37446e_245._state = 0
                    value_257()
                else:
                    def value_261():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        raise _Break()
                    value_261()
                value_262 = local_t2p_l1633_6d1d37446e_245._value if not local_t2p_l1633_6d1d37446e_245._state else local_t2p_l1633_6d1d37446e_245.get()
                value_263 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_262, True)
                if value_263:
                    def value_264():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_265 = local_t2p_l1616_53e1bde191_20
                        value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265, True)
                        value_267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_266, "anchorTo", True)
                        value_268 = "end"
                        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                        value_270 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_267, value_269, True)
                        value_271 = value_270
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_271,))
                        local_t2p_l1633_6d1d37446e_245._value = value_272
                        local_t2p_l1633_6d1d37446e_245._state = 0
                    value_264()
                else:
                    def value_273():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        raise _Break()
                    value_273()
                value_274 = local_t2p_l1633_6d1d37446e_245._value if not local_t2p_l1633_6d1d37446e_245._state else local_t2p_l1633_6d1d37446e_245.get()
                value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_274, True)
                if value_275:
                    def value_276():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_277 = local_t2p_l1606_9baef8b129_1
                        value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_277, "scrollElement", True)
                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_280 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_278, value_279, True)
                        value_281 = not (value_280)
                        value_282 = value_281
                        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_282,))
                        local_t2p_l1633_6d1d37446e_245._value = value_283
                        local_t2p_l1633_6d1d37446e_245._state = 0
                    value_276()
                else:
                    def value_284():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        raise _Break()
                    value_284()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_285 = local_t2p_l1633_6d1d37446e_245._value if not local_t2p_l1633_6d1d37446e_245._state else local_t2p_l1633_6d1d37446e_245.get()
        value_286 = value_285
        value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_286, True)
        if value_287:
            value_288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevCount", False, True)
            local_t2p_l1634_7cf79ce4ca_288 = value_288
            value_290 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nextCount", False, True)
            local_t2p_l1635_2082b84d04_290 = value_290
            value_292 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "measurements", False, True)
            local_t2p_l1636_4c9d6a5726_292 = value_292
            value_294 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevFirstKey", False, True)
            local_t2p_l1637_e0c92e45a2_294 = value_294
            value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevLastKey", False, True)
            local_t2p_l1638_d4f7f28a68_296 = value_296
            value_298 = local_t2p_l1634_7cf79ce4ca_288
            value_299 = local_t2p_l1617_f1611a09e7_22
            value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299, True)
            value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_300, "count", True)
            value_302 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_298, value_301, True)
            value_303 = local_t2p_l1635_2082b84d04_290
            value_304 = local_t2p_l1616_53e1bde191_20
            value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304, True)
            value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_305, "count", True)
            value_307 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_303, value_306, True)
            value_308 = local_t2p_l1636_4c9d6a5726_292
            value_309 = local_t2p_l1606_9baef8b129_1
            local_t2p_l1639_87f990c5d2_309 = value_309
            value_311 = local_t2p_l1639_87f990c5d2_309
            value_312 = "getMeasurements"
            value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
            value_314 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_311, value_313, True)
            local_t2p_l1640_8725a5edfe_314 = value_314
            value_316 = local_t2p_l1639_87f990c5d2_309
            value_317 = local_t2p_l1640_8725a5edfe_314
            value_318 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_316, value_317, True)
            local_t2p_l1641_809b853bb8_318 = value_318
            value_320 = local_t2p_l1641_809b853bb8_318
            value_321 = local_t2p_l1639_87f990c5d2_309
            value_322 = local_t2p_l1640_8725a5edfe_314
            value_323 = _Vector([], 0)
            local_t2p_l1642_fac0e2f49c_323 = _Cell(value_323)
            value_325 = local_t2p_l1642_fac0e2f49c_323
            value_326 = value_325
            value_327 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_320, value_321, value_322, value_326, True)
            value_328 = value_327
            value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_308, value_328, True)
            value_330 = local_t2p_l1637_e0c92e45a2_294
            value_331 = local_t2p_l1634_7cf79ce4ca_288
            value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331, True)
            value_333 = 0.0
            value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_333,))
            value_335 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_332, value_334, "Gt", True)
            value_336 = value_335
            value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_336,))
            value_338 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_337, True)
            if value_338:
                def value_340():
                    nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                    value_341 = local_t2p_l1636_4c9d6a5726_292
                    value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341, True)
                    value_343 = 0.0
                    value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_343,))
                    value_345 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_342, value_344, True)
                    local_t2p_l1643_d4ad2a95d2_345 = value_345
                    value_347 = local_t2p_l1614_dc3e676bc8_10
                    value_348 = local_t2p_l1643_d4ad2a95d2_345
                    value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_347, value_348, True)
                    value_350 = local_t2p_l1643_d4ad2a95d2_345
                    value_351 = value_350
                    value_352 = value_351
                    return value_352
                value_353 = value_340()
                value_354 = _Cell(value_353)
                value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_356 = _Cell(value_355)
                value_357 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_354, value_356)
                value_358 = value_357
                value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_358,))
                value_360 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_359, True)
                if value_360:
                    def value_362():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_363 = 0.0
                        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_363,))
                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_366 = value_365
                        return value_366
                    value_367 = value_362()
                    value_361 = value_367
                else:
                    value_368 = local_t2p_l1614_dc3e676bc8_10
                    value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368, True)
                    value_370 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_369, "key", True)
                    value_361 = value_370
                local_t2p_l1644_911c238d9f_370 = value_361
                value_372 = local_t2p_l1644_911c238d9f_370
                value_373 = value_372.tag
                value_374 = value_373 == 0
                value_375 = value_374
                if not value_374:
                    value_376 = local_t2p_l1644_911c238d9f_370
                    value_377 = value_376.tag
                    value_378 = value_377 == 1
                    value_375 = value_378
                if value_375:
                    def value_380():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_381 = local_t2p_l1617_f1611a09e7_22
                        value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381, True)
                        local_t2p_l1645_351ce8d156_382 = value_382
                        value_384 = local_t2p_l1645_351ce8d156_382
                        value_385 = "getItemKey"
                        value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                        value_387 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_384, value_386, True)
                        local_t2p_l1646_078e8ba391_387 = value_387
                        value_389 = local_t2p_l1645_351ce8d156_382
                        value_390 = local_t2p_l1646_078e8ba391_387
                        value_391 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_389, value_390, True)
                        local_t2p_l1647_caa9f391ae_391 = value_391
                        value_393 = local_t2p_l1647_caa9f391ae_391
                        value_394 = local_t2p_l1645_351ce8d156_382
                        value_395 = local_t2p_l1646_078e8ba391_387
                        value_396 = 0.0
                        value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_396,))
                        value_398 = _Cell(value_397)
                        value_399 = _Vector([value_398], 1)
                        local_t2p_l1648_8c5590b543_399 = _Cell(value_399)
                        value_401 = local_t2p_l1648_8c5590b543_399
                        value_402 = value_401
                        value_403 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_393, value_394, value_395, value_402, True)
                        value_404 = value_403
                        return value_404
                    value_405 = value_380()
                    value_379 = value_405
                else:
                    value_406 = local_t2p_l1644_911c238d9f_370
                    value_379 = value_406
                value_407 = value_379
                value_339 = value_407
            else:
                value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_339 = value_408
            value_409 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_330, value_339, True)
            value_410 = local_t2p_l1638_d4f7f28a68_296
            value_411 = local_t2p_l1634_7cf79ce4ca_288
            value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411, True)
            value_413 = 0.0
            value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_413,))
            value_415 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_412, value_414, "Gt", True)
            value_416 = value_415
            value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_416,))
            value_418 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_417, True)
            if value_418:
                def value_420():
                    nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                    value_421 = local_t2p_l1636_4c9d6a5726_292
                    value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421, True)
                    value_423 = local_t2p_l1634_7cf79ce4ca_288
                    value_424 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_423, True)
                    value_425 = 1.0
                    value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_425,))
                    value_427 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_424, value_426, True)
                    value_428 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_422, value_427, True)
                    local_t2p_l1649_35b3f8847f_428 = value_428
                    value_430 = local_t2p_l1615_5019fb7d16_15
                    value_431 = local_t2p_l1649_35b3f8847f_428
                    value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_430, value_431, True)
                    value_433 = local_t2p_l1649_35b3f8847f_428
                    value_434 = value_433
                    value_435 = value_434
                    return value_435
                value_436 = value_420()
                value_437 = _Cell(value_436)
                value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_439 = _Cell(value_438)
                value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_437, value_439)
                value_441 = value_440
                value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_441,))
                value_443 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_442, True)
                if value_443:
                    def value_445():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_446 = 0.0
                        value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_446,))
                        value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_449 = value_448
                        return value_449
                    value_450 = value_445()
                    value_444 = value_450
                else:
                    value_451 = local_t2p_l1615_5019fb7d16_15
                    value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_451, True)
                    value_453 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_452, "key", True)
                    value_444 = value_453
                local_t2p_l1650_2056037574_453 = value_444
                value_455 = local_t2p_l1650_2056037574_453
                value_456 = value_455.tag
                value_457 = value_456 == 0
                value_458 = value_457
                if not value_457:
                    value_459 = local_t2p_l1650_2056037574_453
                    value_460 = value_459.tag
                    value_461 = value_460 == 1
                    value_458 = value_461
                if value_458:
                    def value_463():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_464 = local_t2p_l1617_f1611a09e7_22
                        value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464, True)
                        local_t2p_l1651_c6cff4643a_465 = value_465
                        value_467 = local_t2p_l1651_c6cff4643a_465
                        value_468 = "getItemKey"
                        value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_468,))
                        value_470 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_467, value_469, True)
                        local_t2p_l1652_9702237bc9_470 = value_470
                        value_472 = local_t2p_l1651_c6cff4643a_465
                        value_473 = local_t2p_l1652_9702237bc9_470
                        value_474 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_472, value_473, True)
                        local_t2p_l1653_8a65f493a7_474 = value_474
                        value_476 = local_t2p_l1653_8a65f493a7_474
                        value_477 = local_t2p_l1651_c6cff4643a_465
                        value_478 = local_t2p_l1652_9702237bc9_470
                        value_479 = local_t2p_l1634_7cf79ce4ca_288
                        value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479, True)
                        value_481 = 1.0
                        value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_481,))
                        value_483 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_480, value_482, True)
                        value_484 = _Cell(value_483)
                        value_485 = _Vector([value_484], 1)
                        local_t2p_l1654_2f434f69d8_485 = _Cell(value_485)
                        value_487 = local_t2p_l1654_2f434f69d8_485
                        value_488 = value_487
                        value_489 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_476, value_477, value_478, value_488, True)
                        value_490 = value_489
                        return value_490
                    value_491 = value_463()
                    value_462 = value_491
                else:
                    value_492 = local_t2p_l1650_2056037574_453
                    value_462 = value_492
                value_493 = value_462
                value_419 = value_493
            else:
                value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_419 = value_494
            value_495 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_410, value_419, True)
            value_496 = local_t2p_l1635_2082b84d04_290
            value_497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_496, True)
            value_498 = local_t2p_l1634_7cf79ce4ca_288
            value_499 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_498, True)
            value_500 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_497, value_499, True)
            value_501 = not (value_500)
            value_502 = value_501
            value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_502,))
            local_t2p_l1655_2e621b3027_503 = value_503
            value_505 = local_t2p_l1655_2e621b3027_503
            value_506 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_505, True)
            if value_506:
                value_508 = local_t2p_l1655_2e621b3027_503
                value_507 = value_508
            else:
                value_509 = local_t2p_l1634_7cf79ce4ca_288
                value_510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_509, True)
                value_511 = 0.0
                value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_511,))
                value_513 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_510, value_512, "Gt", True)
                value_514 = value_513
                value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_514,))
                local_t2p_l1656_22616d5f26_515 = _Cell(value_515)
                while True:
                    value_517 = True
                    if not value_517:
                        break
                    try:
                        def value_518():
                            nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                            value_519 = local_t2p_l1656_22616d5f26_515._value if not local_t2p_l1656_22616d5f26_515._state else local_t2p_l1656_22616d5f26_515.get()
                            value_520 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_519, True)
                            if value_520:
                                value_521 = local_t2p_l1635_2082b84d04_290
                                value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521, True)
                                value_523 = 0.0
                                value_524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_523,))
                                value_525 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_522, value_524, "Gt", True)
                                value_526 = value_525
                                value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_526,))
                                local_t2p_l1656_22616d5f26_515._value = value_527
                                local_t2p_l1656_22616d5f26_515._state = 0
                            else:
                                raise _Break()
                            value_528 = local_t2p_l1656_22616d5f26_515._value if not local_t2p_l1656_22616d5f26_515._state else local_t2p_l1656_22616d5f26_515.get()
                            value_529 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_528, True)
                            if value_529:
                                value_530 = local_t2p_l1616_53e1bde191_20
                                value_531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_530, True)
                                local_t2p_l1657_176301b59b_531 = value_531
                                value_533 = local_t2p_l1657_176301b59b_531
                                value_534 = "getItemKey"
                                value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_534,))
                                value_536 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_533, value_535, True)
                                local_t2p_l1658_8720df9d88_536 = value_536
                                value_538 = local_t2p_l1657_176301b59b_531
                                value_539 = local_t2p_l1658_8720df9d88_536
                                value_540 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_538, value_539, True)
                                local_t2p_l1659_bbf23fe095_540 = value_540
                                value_542 = local_t2p_l1659_bbf23fe095_540
                                value_543 = local_t2p_l1657_176301b59b_531
                                value_544 = local_t2p_l1658_8720df9d88_536
                                value_545 = 0.0
                                value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_545,))
                                value_547 = _Cell(value_546)
                                value_548 = _Vector([value_547], 1)
                                local_t2p_l1660_fd26f1426b_548 = _Cell(value_548)
                                value_550 = local_t2p_l1660_fd26f1426b_548
                                value_551 = value_550
                                value_552 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_542, value_543, value_544, value_551, True)
                                value_553 = value_552
                                value_554 = local_t2p_l1637_e0c92e45a2_294
                                value_555 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_554, True)
                                value_556 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_553, value_555, True)
                                value_557 = not (value_556)
                                value_558 = value_557
                                value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_558,))
                                local_t2p_l1661_52dbb4c987_559 = value_559
                                value_561 = local_t2p_l1661_52dbb4c987_559
                                value_562 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_561, True)
                                if value_562:
                                    value_564 = local_t2p_l1661_52dbb4c987_559
                                    value_563 = value_564
                                else:
                                    value_565 = local_t2p_l1616_53e1bde191_20
                                    value_566 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_565, True)
                                    local_t2p_l1662_2eeae88397_566 = value_566
                                    value_568 = local_t2p_l1662_2eeae88397_566
                                    value_569 = "getItemKey"
                                    value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
                                    value_571 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_568, value_570, True)
                                    local_t2p_l1663_6fcafa651f_571 = value_571
                                    value_573 = local_t2p_l1662_2eeae88397_566
                                    value_574 = local_t2p_l1663_6fcafa651f_571
                                    value_575 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_573, value_574, True)
                                    local_t2p_l1664_c9faccc141_575 = value_575
                                    value_577 = local_t2p_l1664_c9faccc141_575
                                    value_578 = local_t2p_l1662_2eeae88397_566
                                    value_579 = local_t2p_l1663_6fcafa651f_571
                                    value_580 = local_t2p_l1635_2082b84d04_290
                                    value_581 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_580, True)
                                    value_582 = 1.0
                                    value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_582,))
                                    value_584 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_581, value_583, True)
                                    value_585 = _Cell(value_584)
                                    value_586 = _Vector([value_585], 1)
                                    local_t2p_l1665_b144d6a97b_586 = _Cell(value_586)
                                    value_588 = local_t2p_l1665_b144d6a97b_586
                                    value_589 = value_588
                                    value_590 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_577, value_578, value_579, value_589, True)
                                    value_591 = value_590
                                    value_592 = local_t2p_l1638_d4f7f28a68_296
                                    value_593 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_592, True)
                                    value_594 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_591, value_593, True)
                                    value_595 = not (value_594)
                                    value_596 = value_595
                                    value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_596,))
                                    value_563 = value_597
                                value_598 = value_563
                                local_t2p_l1656_22616d5f26_515._value = value_598
                                local_t2p_l1656_22616d5f26_515._state = 0
                            else:
                                raise _Break()
                            raise _Break()
                        value_518()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_599 = local_t2p_l1656_22616d5f26_515._value if not local_t2p_l1656_22616d5f26_515._state else local_t2p_l1656_22616d5f26_515.get()
                value_600 = value_599
                value_507 = value_600
            value_601 = value_507
            value_602 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_601, True)
            if value_602:
                value_603 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "item", False, True)
                local_t2p_l1666_30135c028e_603 = value_603
                value_605 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "behavior", False, True)
                local_t2p_l1667_c06ade3d60_605 = value_605
                def value_607():
                    nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                    value_608 = True
                    value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_608,))
                    local_t2p_l1668_37c393edcf_609 = value_609
                    value_611 = local_t2p_l1620_77574b5ffb_28
                    value_612 = local_t2p_l1668_37c393edcf_609
                    value_613 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_611, value_612, True)
                    value_614 = local_t2p_l1668_37c393edcf_609
                    value_615 = value_614
                    value_616 = value_615
                    return value_616
                value_617 = value_607()
                value_618 = local_t2p_l1666_30135c028e_603
                value_619 = local_t2p_l1634_7cf79ce4ca_288
                value_620 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_619, True)
                value_621 = 0.0
                value_622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_621,))
                value_623 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_620, value_622, "Gt", True)
                value_624 = value_623
                value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_624,))
                value_626 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_625, True)
                if value_626:
                    def value_628():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_629 = local_t2p_l1606_9baef8b129_1
                        local_t2p_l1669_9d7e7266e5_629 = value_629
                        value_631 = local_t2p_l1669_9d7e7266e5_629
                        value_632 = "getVirtualItemForOffset"
                        value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_632,))
                        value_634 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_631, value_633, True)
                        local_t2p_l1670_d1f716a6cc_634 = value_634
                        value_636 = local_t2p_l1669_9d7e7266e5_629
                        value_637 = local_t2p_l1670_d1f716a6cc_634
                        value_638 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_636, value_637, True)
                        local_t2p_l1671_6371ac42f6_638 = value_638
                        value_640 = local_t2p_l1671_6371ac42f6_638
                        value_641 = local_t2p_l1669_9d7e7266e5_629
                        value_642 = local_t2p_l1670_d1f716a6cc_634
                        value_643 = local_t2p_l1606_9baef8b129_1
                        local_t2p_l1672_81284dc594_643 = value_643
                        value_645 = local_t2p_l1672_81284dc594_643
                        value_646 = "getScrollOffset"
                        value_647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_646,))
                        value_648 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_645, value_647, True)
                        local_t2p_l1673_422f307572_648 = value_648
                        value_650 = local_t2p_l1672_81284dc594_643
                        value_651 = local_t2p_l1673_422f307572_648
                        value_652 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_650, value_651, True)
                        local_t2p_l1674_9f13339adc_652 = value_652
                        value_654 = local_t2p_l1674_9f13339adc_652
                        value_655 = local_t2p_l1672_81284dc594_643
                        value_656 = local_t2p_l1673_422f307572_648
                        value_657 = _Vector([], 0)
                        local_t2p_l1675_fb8b5f4f14_657 = _Cell(value_657)
                        value_659 = local_t2p_l1675_fb8b5f4f14_657
                        value_660 = value_659
                        value_661 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_654, value_655, value_656, value_660, True)
                        value_662 = value_661
                        value_663 = _Cell(value_662)
                        value_664 = _Vector([value_663], 1)
                        local_t2p_l1676_cd24b91367_664 = _Cell(value_664)
                        value_666 = local_t2p_l1676_cd24b91367_664
                        value_667 = value_666
                        value_668 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_640, value_641, value_642, value_667, True)
                        value_669 = value_668
                        local_t2p_l1677_ab66f141b7_669 = value_669
                        value_671 = local_t2p_l1677_ab66f141b7_669
                        value_672 = value_671.tag
                        value_673 = value_672 == 0
                        value_674 = value_673
                        if not value_673:
                            value_675 = local_t2p_l1677_ab66f141b7_669
                            value_676 = value_675.tag
                            value_677 = value_676 == 1
                            value_674 = value_677
                        if value_674:
                            value_679 = local_t2p_l1636_4c9d6a5726_292
                            value_680 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_679, True)
                            value_681 = 0.0
                            value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_681,))
                            value_683 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_680, value_682, True)
                            value_678 = value_683
                        else:
                            value_684 = local_t2p_l1677_ab66f141b7_669
                            value_678 = value_684
                        value_685 = value_678
                        return value_685
                    value_686 = value_628()
                    value_627 = value_686
                else:
                    value_687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_627 = value_687
                value_688 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_618, value_627, True)
                value_689 = local_t2p_l1666_30135c028e_603
                value_690 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_689, True)
                value_691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_690, True)
                if value_691:
                    def value_692():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_693 = local_t2p_l1666_30135c028e_603
                        value_694 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_693, True)
                        value_695 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_694, "key", True)
                        value_696 = _Cell(value_695)
                        value_697 = local_t2p_l1606_9baef8b129_1
                        local_t2p_l1678_c6eacc41ab_697 = value_697
                        value_699 = local_t2p_l1678_c6eacc41ab_697
                        value_700 = "getScrollOffset"
                        value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_700,))
                        value_702 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_699, value_701, True)
                        local_t2p_l1679_46fe852cfd_702 = value_702
                        value_704 = local_t2p_l1678_c6eacc41ab_697
                        value_705 = local_t2p_l1679_46fe852cfd_702
                        value_706 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_704, value_705, True)
                        local_t2p_l1680_abe991f14e_706 = value_706
                        value_708 = local_t2p_l1680_abe991f14e_706
                        value_709 = local_t2p_l1678_c6eacc41ab_697
                        value_710 = local_t2p_l1679_46fe852cfd_702
                        value_711 = _Vector([], 0)
                        local_t2p_l1681_d4ba3146b3_711 = _Cell(value_711)
                        value_713 = local_t2p_l1681_d4ba3146b3_711
                        value_714 = value_713
                        value_715 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_708, value_709, value_710, value_714, True)
                        value_716 = value_715
                        value_717 = local_t2p_l1666_30135c028e_603
                        value_718 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_717, True)
                        value_719 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_718, "start", True)
                        value_720 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_716, value_719, True)
                        value_721 = _Cell(value_720)
                        value_722 = _Vector([value_696, value_721], 2)
                        local_t2p_l1682_9317f877b3_722 = _Cell(value_722)
                        value_724 = local_t2p_l1682_9317f877b3_722
                        value_725 = value_724
                        value_726 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_725, True)
                        local_t2p_l1683_417405a233_726 = value_726
                        value_728 = local_t2p_l1618_0b7ee226e5_24
                        value_729 = local_t2p_l1683_417405a233_726
                        value_730 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_728, value_729, True)
                        value_731 = local_t2p_l1683_417405a233_726
                        value_732 = value_731
                        value_733 = value_732
                    value_692()
                else:
                    pass
                value_734 = local_t2p_l1667_c06ade3d60_605
                value_735 = local_t2p_l1616_53e1bde191_20
                value_736 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_735, True)
                value_737 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_736, "followOnAppend", True)
                value_738 = True
                value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_738,))
                value_740 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_737, value_739, True)
                value_741 = value_740
                value_742 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_741,))
                value_743 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_742, True)
                if value_743:
                    value_745 = "auto"
                    value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_745,))
                    value_744 = value_746
                else:
                    def value_747():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_748 = local_t2p_l1616_53e1bde191_20
                        value_749 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_748, True)
                        value_750 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_749, "followOnAppend", True)
                        local_t2p_l1684_164d789558_750 = value_750
                        value_752 = local_t2p_l1684_164d789558_750
                        value_753 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_752, True)
                        if value_753:
                            value_755 = local_t2p_l1684_164d789558_750
                            value_754 = value_755
                        else:
                            value_756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_754 = value_756
                        value_757 = value_754
                        return value_757
                    value_758 = value_747()
                    value_744 = value_758
                value_759 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_734, value_744, True)
                def value_760():
                    nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                    value_761 = local_t2p_l1667_c06ade3d60_605
                    value_762 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_761, True)
                    local_t2p_l1685_791d5f4095_762 = _Cell(value_762)
                    while True:
                        value_764 = True
                        if not value_764:
                            break
                        try:
                            value_765 = local_t2p_l1685_791d5f4095_762._value if not local_t2p_l1685_791d5f4095_762._state else local_t2p_l1685_791d5f4095_762.get()
                            value_766 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_765, True)
                            if value_766:
                                value_767 = local_t2p_l1635_2082b84d04_290
                                value_768 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_767, True)
                                value_769 = local_t2p_l1634_7cf79ce4ca_288
                                value_770 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_769, True)
                                value_771 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_768, value_770, "Gt", True)
                                value_772 = value_771
                                value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_772,))
                                local_t2p_l1685_791d5f4095_762._value = value_773
                                local_t2p_l1685_791d5f4095_762._state = 0
                            else:
                                raise _Break()
                            value_774 = local_t2p_l1685_791d5f4095_762._value if not local_t2p_l1685_791d5f4095_762._state else local_t2p_l1685_791d5f4095_762.get()
                            value_775 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_774, True)
                            if value_775:
                                value_776 = local_t2p_l1606_9baef8b129_1
                                local_t2p_l1686_fc54688f4c_776 = value_776
                                value_778 = local_t2p_l1686_fc54688f4c_776
                                value_779 = "isAtEnd"
                                value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_779,))
                                value_781 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_778, value_780, True)
                                local_t2p_l1687_333aa36c35_781 = value_781
                                value_783 = local_t2p_l1686_fc54688f4c_776
                                value_784 = local_t2p_l1687_333aa36c35_781
                                value_785 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_783, value_784, True)
                                local_t2p_l1688_0a5879c86c_785 = value_785
                                value_787 = local_t2p_l1688_0a5879c86c_785
                                value_788 = local_t2p_l1686_fc54688f4c_776
                                value_789 = local_t2p_l1687_333aa36c35_781
                                value_790 = local_t2p_l1617_f1611a09e7_22
                                value_791 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_790, True)
                                value_792 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_791, "scrollEndThreshold", True)
                                value_793 = _Cell(value_792)
                                value_794 = _Vector([value_793], 1)
                                local_t2p_l1689_c3f853fbdd_794 = _Cell(value_794)
                                value_796 = local_t2p_l1689_c3f853fbdd_794
                                value_797 = value_796
                                value_798 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_787, value_788, value_789, value_797, True)
                                value_799 = value_798
                                local_t2p_l1685_791d5f4095_762._value = value_799
                                local_t2p_l1685_791d5f4095_762._state = 0
                            else:
                                raise _Break()
                            value_800 = local_t2p_l1685_791d5f4095_762._value if not local_t2p_l1685_791d5f4095_762._state else local_t2p_l1685_791d5f4095_762.get()
                            value_801 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_800, True)
                            if value_801:
                                value_802 = local_t2p_l1634_7cf79ce4ca_288
                                value_803 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_802, True)
                                value_804 = 0.0
                                value_805 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_804,))
                                value_806 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_803, value_805, True)
                                value_807 = value_806
                                value_808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_807,))
                                local_t2p_l1690_235914cbbd_808 = value_808
                                value_810 = local_t2p_l1690_235914cbbd_808
                                value_811 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_810, True)
                                if value_811:
                                    value_813 = local_t2p_l1690_235914cbbd_808
                                    value_812 = value_813
                                else:
                                    value_814 = local_t2p_l1616_53e1bde191_20
                                    value_815 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_814, True)
                                    local_t2p_l1691_5103abea50_815 = value_815
                                    value_817 = local_t2p_l1691_5103abea50_815
                                    value_818 = "getItemKey"
                                    value_819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_818,))
                                    value_820 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_817, value_819, True)
                                    local_t2p_l1692_eda90cdc6e_820 = value_820
                                    value_822 = local_t2p_l1691_5103abea50_815
                                    value_823 = local_t2p_l1692_eda90cdc6e_820
                                    value_824 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_822, value_823, True)
                                    local_t2p_l1693_155f42afa1_824 = value_824
                                    value_826 = local_t2p_l1693_155f42afa1_824
                                    value_827 = local_t2p_l1691_5103abea50_815
                                    value_828 = local_t2p_l1692_eda90cdc6e_820
                                    def value_829():
                                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                                        value_830 = local_t2p_l1635_2082b84d04_290
                                        value_831 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_830, True)
                                        value_832 = 1.0
                                        value_833 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_832,))
                                        value_834 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_831, value_833, True)
                                        value_835 = _Cell(value_834)
                                        value_836 = _Vector([value_835], 1)
                                        local_t2p_l1694_652d4f0a7a_836 = _Cell(value_836)
                                        value_838 = local_t2p_l1694_652d4f0a7a_836
                                        value_839 = value_838
                                        return value_839
                                    value_840 = value_829()
                                    value_841 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_826, value_827, value_828, value_840, True)
                                    value_842 = value_841
                                    value_843 = local_t2p_l1638_d4f7f28a68_296
                                    value_844 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_843, True)
                                    value_845 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_842, value_844, True)
                                    value_846 = not (value_845)
                                    value_847 = value_846
                                    value_848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_847,))
                                    value_812 = value_848
                                value_849 = value_812
                                local_t2p_l1685_791d5f4095_762._value = value_849
                                local_t2p_l1685_791d5f4095_762._state = 0
                            else:
                                raise _Break()
                            raise _Break()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            pass
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_850 = local_t2p_l1685_791d5f4095_762._value if not local_t2p_l1685_791d5f4095_762._state else local_t2p_l1685_791d5f4095_762.get()
                    value_851 = value_850
                    return value_851
                value_852 = value_760()
                value_853 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_852, True)
                if value_853:
                    def value_854():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_855 = local_t2p_l1667_c06ade3d60_605
                        value_856 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_855, True)
                        local_t2p_l1695_0aae7a2891_856 = value_856
                        value_858 = local_t2p_l1619_815cffc3c1_26
                        value_859 = local_t2p_l1695_0aae7a2891_856
                        value_860 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_858, value_859, True)
                        value_861 = local_t2p_l1695_0aae7a2891_856
                        value_862 = value_861
                        value_863 = value_862
                    value_854()
                else:
                    pass
            else:
                pass
        else:
            pass
        value_864 = local_t2p_l1606_9baef8b129_1
        local_t2p_l1696_7c082f9cd6_864 = value_864
        value_866 = "options"
        value_867 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_866,))
        local_t2p_l1697_c311290fba_867 = value_867
        value_869 = local_t2p_l1616_53e1bde191_20
        value_870 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_869, True)
        local_t2p_l1698_874b103f2b_870 = value_870
        value_872 = local_t2p_l1696_7c082f9cd6_864
        value_873 = local_t2p_l1697_c311290fba_867
        value_874 = local_t2p_l1698_874b103f2b_870
        value_875 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_872, value_873, value_874, True, True)
        value_876 = local_t2p_l1698_874b103f2b_870
        value_877 = value_876
        value_878 = value_877
        value_879 = local_t2p_l1620_77574b5ffb_28
        value_880 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_879, True)
        value_881 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_880, True)
        if value_881:
            value_882 = local_t2p_l1606_9baef8b129_1
            local_t2p_l1699_9ba02651eb_882 = value_882
            value_884 = "pendingMin"
            value_885 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_884,))
            local_t2p_l1700_2c73da1af7_885 = value_885
            value_887 = 0.0
            value_888 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_887,))
            local_t2p_l1701_d334225e2d_888 = value_888
            value_890 = local_t2p_l1699_9ba02651eb_882
            value_891 = local_t2p_l1700_2c73da1af7_885
            value_892 = local_t2p_l1701_d334225e2d_888
            value_893 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_890, value_891, value_892, True, True)
            value_894 = local_t2p_l1701_d334225e2d_888
            value_895 = value_894
            value_896 = value_895
            value_897 = local_t2p_l1606_9baef8b129_1
            local_t2p_l1702_81478edeba_897 = value_897
            value_899 = "itemSizeCacheVersion"
            value_900 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_899,))
            local_t2p_l1703_c1481a5fc4_900 = value_900
            value_902 = local_t2p_l1702_81478edeba_897
            value_903 = local_t2p_l1703_c1481a5fc4_900
            value_904 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_902, value_903, True)
            value_905 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_904, True)
            local_t2p_l1704_1b585e45bc_905 = value_905
            value_907 = local_t2p_l1704_1b585e45bc_905
            value_908 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_907, 1.0, True)
            local_t2p_l1705_ce9486d568_908 = value_908
            value_910 = local_t2p_l1702_81478edeba_897
            value_911 = local_t2p_l1703_c1481a5fc4_900
            value_912 = local_t2p_l1705_ce9486d568_908
            value_913 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_910, value_911, value_912, True, True)
            value_914 = local_t2p_l1704_1b585e45bc_905
            value_915 = value_914
        else:
            pass
        value_916 = local_t2p_l1621_5eca5aa561_30
        value_917 = False
        value_918 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_917,))
        value_919 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_916, value_918, True)
        value_920 = local_t2p_l1622_fa4d1e5576_32
        value_921 = 0.0
        value_922 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_921,))
        value_923 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_920, value_922, True)
        value_924 = local_t2p_l1618_0b7ee226e5_24
        value_925 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_924, True)
        local_t2p_l1706_072e590982_925 = value_925
        value_927 = local_t2p_l1706_072e590982_925
        value_928 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_927, True)
        if value_928:
            value_930 = local_t2p_l1606_9baef8b129_1
            value_931 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_930, "scrollOffset", True)
            value_932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_933 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_931, value_932, True)
            value_934 = not (value_933)
            value_935 = value_934
            value_936 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_935,))
            value_929 = value_936
        else:
            value_937 = local_t2p_l1706_072e590982_925
            value_929 = value_937
        value_938 = value_929
        value_939 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_938, True)
        if value_939:
            value_940 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "anchorKey", False, True)
            local_t2p_l1707_3c87365ab9_940 = value_940
            value_942 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "anchorOffset", False, True)
            local_t2p_l1708_1a9188ee38_942 = value_942
            value_944 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "newMeasurements", False, True)
            local_t2p_l1709_3be538cd91_944 = value_944
            value_946 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "count", False, True)
            local_t2p_l1710_9db5d9f9de_946 = value_946
            value_948 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getItemKey", False, True)
            local_t2p_l1711_eff5b67206_948 = value_948
            value_950 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "idx", True, True)
            local_t2p_l1712_3c4a552f24_950 = value_950
            value_952 = local_t2p_l1618_0b7ee226e5_24
            value_953 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_952, True)
            value_954 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_953, True)
            local_t2p_l1713_0e73cc2573_954 = value_954
            value_956 = local_t2p_l1707_3c87365ab9_940
            local_t2p_l1714_0656b8ade9_956 = _Cell(None, False)
            value_958 = None
            try:
                try:
                    def value_960():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_961 = local_t2p_l1713_0e73cc2573_954
                        value_962 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_961, 0.0, True)
                        local_t2p_l1714_0656b8ade9_956._value = value_962
                        local_t2p_l1714_0656b8ade9_956._state = 0
                    value_960()
                except _Thrown as value_959:
                    if value_959.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1715_87f095d5a5_962 = _Cell(value_959.value)
                        value_964 = None
                        try:
                            try:
                                def value_966():
                                    nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                                    value_967 = None
                                    try:
                                        try:
                                            value_969 = local_t2p_l1713_0e73cc2573_954
                                            value_970 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_969, True)
                                        except _Thrown as value_968:
                                            if value_968.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l1716_01c8f5e0f8_970 = _Cell(value_968.value)
                                            else:
                                                raise
                                    except BaseException as value_968:
                                        value_967 = value_968
                                    if not isinstance(value_967, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_967):
                                                pass
                                        except BaseException as value_968:
                                            value_967 = value_968
                                    if value_967 is not None:
                                        raise value_967
                                value_966()
                            except _Thrown as value_965:
                                if value_965.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1717_aa343da678_971 = _Cell(value_965.value)
                                else:
                                    raise
                        except BaseException as value_965:
                            value_964 = value_965
                        if not isinstance(value_964, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_964):
                                    pass
                            except BaseException as value_965:
                                value_964 = value_965
                        if value_964 is not None:
                            raise value_964
                        value_973 = local_t2p_l1715_87f095d5a5_962._value if not local_t2p_l1715_87f095d5a5_962._state else local_t2p_l1715_87f095d5a5_962.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_973, True)
                    else:
                        raise
            except BaseException as value_959:
                value_958 = value_959
            if not isinstance(value_958, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_958):
                        pass
                except BaseException as value_959:
                    value_958 = value_959
            if value_958 is not None:
                raise value_958
            value_974 = local_t2p_l1714_0656b8ade9_956._value if not local_t2p_l1714_0656b8ade9_956._state else local_t2p_l1714_0656b8ade9_956.get()
            value_975 = value_974
            value_976 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_956, value_975, True)
            value_977 = local_t2p_l1708_1a9188ee38_942
            local_t2p_l1718_b778939fb9_977 = _Cell(None, False)
            value_979 = None
            try:
                try:
                    def value_981():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_982 = local_t2p_l1713_0e73cc2573_954
                        value_983 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_982, 1.0, True)
                        local_t2p_l1718_b778939fb9_977._value = value_983
                        local_t2p_l1718_b778939fb9_977._state = 0
                    value_981()
                except _Thrown as value_980:
                    if value_980.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1719_f3dbdfe22f_983 = _Cell(value_980.value)
                        value_985 = None
                        try:
                            try:
                                def value_987():
                                    nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                                    value_988 = None
                                    try:
                                        try:
                                            value_990 = local_t2p_l1713_0e73cc2573_954
                                            value_991 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_990, True)
                                        except _Thrown as value_989:
                                            if value_989.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l1720_a205effc23_991 = _Cell(value_989.value)
                                            else:
                                                raise
                                    except BaseException as value_989:
                                        value_988 = value_989
                                    if not isinstance(value_988, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_988):
                                                pass
                                        except BaseException as value_989:
                                            value_988 = value_989
                                    if value_988 is not None:
                                        raise value_988
                                value_987()
                            except _Thrown as value_986:
                                if value_986.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1721_2091e83c55_992 = _Cell(value_986.value)
                                else:
                                    raise
                        except BaseException as value_986:
                            value_985 = value_986
                        if not isinstance(value_985, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_985):
                                    pass
                            except BaseException as value_986:
                                value_985 = value_986
                        if value_985 is not None:
                            raise value_985
                        value_994 = local_t2p_l1719_f3dbdfe22f_983._value if not local_t2p_l1719_f3dbdfe22f_983._state else local_t2p_l1719_f3dbdfe22f_983.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_994, True)
                    else:
                        raise
            except BaseException as value_980:
                value_979 = value_980
            if not isinstance(value_979, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_979):
                        pass
                except BaseException as value_980:
                    value_979 = value_980
            if value_979 is not None:
                raise value_979
            value_995 = local_t2p_l1718_b778939fb9_977._value if not local_t2p_l1718_b778939fb9_977._state else local_t2p_l1718_b778939fb9_977.get()
            value_996 = value_995
            value_997 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_977, value_996, True)
            value_998 = local_t2p_l1713_0e73cc2573_954
            value_999 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_998, 2.0, True)
            value_1000 = local_t2p_l1709_3be538cd91_944
            value_1001 = local_t2p_l1606_9baef8b129_1
            local_t2p_l1722_6f7e1af8a8_1001 = value_1001
            value_1003 = local_t2p_l1722_6f7e1af8a8_1001
            value_1004 = "getMeasurements"
            value_1005 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1004,))
            value_1006 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1003, value_1005, True)
            local_t2p_l1723_8c3b309948_1006 = value_1006
            value_1008 = local_t2p_l1722_6f7e1af8a8_1001
            value_1009 = local_t2p_l1723_8c3b309948_1006
            value_1010 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1008, value_1009, True)
            local_t2p_l1724_6f8d172757_1010 = value_1010
            value_1012 = local_t2p_l1724_6f8d172757_1010
            value_1013 = local_t2p_l1722_6f7e1af8a8_1001
            value_1014 = local_t2p_l1723_8c3b309948_1006
            value_1015 = _Vector([], 0)
            local_t2p_l1725_8f6917fb6b_1015 = _Cell(value_1015)
            value_1017 = local_t2p_l1725_8f6917fb6b_1015
            value_1018 = value_1017
            value_1019 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1012, value_1013, value_1014, value_1018, True)
            value_1020 = value_1019
            value_1021 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1000, value_1020, True)
            value_1022 = local_t2p_l1606_9baef8b129_1
            value_1023 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1022, "options", True)
            value_1024 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_1023, True)
            local_t2p_l1726_00abcf0e1f_1024 = value_1024
            value_1026 = local_t2p_l1710_9db5d9f9de_946
            value_1027 = local_t2p_l1726_00abcf0e1f_1024
            value_1028 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1027, "count", True)
            value_1029 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1026, value_1028, True)
            value_1030 = local_t2p_l1711_eff5b67206_948
            value_1031 = local_t2p_l1726_00abcf0e1f_1024
            value_1032 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1031, "getItemKey", True)
            value_1033 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1030, value_1032, True)
            value_1034 = local_t2p_l1712_3c4a552f24_950
            value_1035 = 0.0
            value_1036 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1035,))
            value_1037 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1034, value_1036, True)
            while True:
                value_1038 = local_t2p_l1712_3c4a552f24_950
                value_1039 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1038, True)
                value_1040 = local_t2p_l1710_9db5d9f9de_946
                value_1041 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1040, True)
                value_1042 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_1039, value_1041, "Lt", True)
                value_1043 = value_1042
                value_1044 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1043,))
                local_t2p_l1727_5c9ab8bba3_1044 = value_1044
                value_1046 = local_t2p_l1727_5c9ab8bba3_1044
                value_1047 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1046, True)
                if value_1047:
                    value_1049 = local_t2p_l1711_eff5b67206_948
                    value_1050 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1049, True)
                    value_1051 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_1052():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_1053 = local_t2p_l1712_3c4a552f24_950
                        value_1054 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1053, True)
                        value_1055 = _Cell(value_1054)
                        value_1056 = _Vector([value_1055], 1)
                        local_t2p_l1728_bc9a76fea5_1056 = _Cell(value_1056)
                        value_1058 = local_t2p_l1728_bc9a76fea5_1056
                        value_1059 = value_1058
                        return value_1059
                    value_1060 = value_1052()
                    value_1061 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1050, value_1051, value_1060, "getItemKey", True, True)
                    value_1062 = local_t2p_l1707_3c87365ab9_940
                    value_1063 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1062, True)
                    value_1064 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1061, value_1063, True)
                    value_1065 = not (value_1064)
                    value_1066 = value_1065
                    value_1067 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1066,))
                    value_1048 = value_1067
                else:
                    value_1068 = local_t2p_l1727_5c9ab8bba3_1044
                    value_1048 = value_1068
                value_1069 = value_1048
                value_1070 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1069, True)
                value_1071 = value_1070
                if not value_1071:
                    break
                try:
                    def value_1072():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_1073 = local_t2p_l1712_3c4a552f24_950
                        value_1074 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1073, "idx", True)
                        value_1075 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_1074, True)
                        local_t2p_l1729_d5fb8267a7_1075 = value_1075
                        value_1077 = local_t2p_l1729_d5fb8267a7_1075
                        value_1078 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_1077, 1.0, True)
                        local_t2p_l1730_05bb28ad5a_1078 = value_1078
                        value_1080 = local_t2p_l1712_3c4a552f24_950
                        value_1081 = local_t2p_l1730_05bb28ad5a_1078
                        value_1082 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1080, value_1081, True)
                        value_1083 = local_t2p_l1729_d5fb8267a7_1075
                        value_1084 = value_1083
                        return value_1084
                    value_1085 = value_1072()
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
            value_1086 = local_t2p_l1712_3c4a552f24_950
            value_1087 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1086, True)
            value_1088 = local_t2p_l1710_9db5d9f9de_946
            value_1089 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1088, True)
            value_1090 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_1087, value_1089, "Lt", True)
            value_1091 = value_1090
            value_1092 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1091,))
            value_1093 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1092, True)
            if value_1093:
                value_1094 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "anchorItem", False, True)
                local_t2p_l1731_c24e0893ea_1094 = value_1094
                value_1096 = local_t2p_l1731_c24e0893ea_1094
                value_1097 = local_t2p_l1709_3be538cd91_944
                value_1098 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1097, True)
                value_1099 = local_t2p_l1712_3c4a552f24_950
                value_1100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1099, True)
                value_1101 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1098, value_1100, True)
                value_1102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1096, value_1101, True)
                value_1103 = local_t2p_l1731_c24e0893ea_1094
                value_1104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1103, True)
                value_1105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1104, True)
                if value_1105:
                    def value_1106():
                        nonlocal local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1613_74a1aac59d_8
                        value_1107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "newOffset", False, True)
                        local_t2p_l1732_87c7f8248c_1107 = value_1107
                        value_1109 = local_t2p_l1732_87c7f8248c_1107
                        value_1110 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                        local_t2p_l1733_9f592727ef_1110 = value_1110
                        value_1112 = local_t2p_l1733_9f592727ef_1110
                        value_1113 = "max"
                        value_1114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1113,))
                        value_1115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1112, value_1114, True)
                        local_t2p_l1734_7752b93034_1115 = value_1115
                        value_1117 = local_t2p_l1733_9f592727ef_1110
                        value_1118 = local_t2p_l1734_7752b93034_1115
                        value_1119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1117, value_1118, True)
                        local_t2p_l1735_548abfbf50_1119 = value_1119
                        value_1121 = local_t2p_l1735_548abfbf50_1119
                        value_1122 = local_t2p_l1733_9f592727ef_1110
                        value_1123 = local_t2p_l1734_7752b93034_1115
                        value_1124 = 0.0
                        value_1125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1124,))
                        value_1126 = _Cell(value_1125)
                        value_1127 = local_t2p_l1731_c24e0893ea_1094
                        value_1128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1127, True)
                        value_1129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1128, "start", True)
                        value_1130 = local_t2p_l1708_1a9188ee38_942
                        value_1131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1130, True)
                        value_1132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1129, value_1131, True)
                        value_1133 = _Cell(value_1132)
                        value_1134 = _Vector([value_1126, value_1133], 2)
                        local_t2p_l1736_d5257b47c1_1134 = _Cell(value_1134)
                        value_1136 = local_t2p_l1736_d5257b47c1_1134
                        value_1137 = value_1136
                        value_1138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1121, value_1122, value_1123, value_1137, True)
                        value_1139 = value_1138
                        value_1140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1109, value_1139, True)
                        value_1141 = local_t2p_l1732_87c7f8248c_1107
                        value_1142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1141, True)
                        value_1143 = local_t2p_l1606_9baef8b129_1
                        value_1144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1143, "scrollOffset", True)
                        value_1145 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1142, value_1144, True)
                        value_1146 = not (value_1145)
                        value_1147 = value_1146
                        value_1148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1147,))
                        value_1149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1148, True)
                        if value_1149:
                            value_1150 = local_t2p_l1732_87c7f8248c_1107
                            value_1151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1150, True)
                            value_1152 = local_t2p_l1606_9baef8b129_1
                            value_1153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1152, "scrollOffset", True)
                            value_1154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_1151, value_1153, True)
                            local_t2p_l1737_c8d83a8490_1154 = value_1154
                            value_1156 = local_t2p_l1622_fa4d1e5576_32
                            value_1157 = local_t2p_l1737_c8d83a8490_1154
                            value_1158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1156, value_1157, True)
                            value_1159 = local_t2p_l1737_c8d83a8490_1154
                            value_1160 = value_1159
                            value_1161 = value_1160
                            value_1162 = local_t2p_l1606_9baef8b129_1
                            local_t2p_l1738_b927b68822_1162 = value_1162
                            value_1164 = "scrollOffset"
                            value_1165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1164,))
                            local_t2p_l1739_18e2cbe73b_1165 = value_1165
                            value_1167 = local_t2p_l1732_87c7f8248c_1107
                            value_1168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1167, True)
                            local_t2p_l1740_c799d710c8_1168 = value_1168
                            value_1170 = local_t2p_l1738_b927b68822_1162
                            value_1171 = local_t2p_l1739_18e2cbe73b_1165
                            value_1172 = local_t2p_l1740_c799d710c8_1168
                            value_1173 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1170, value_1171, value_1172, True, True)
                            value_1174 = local_t2p_l1740_c799d710c8_1168
                            value_1175 = value_1174
                            value_1176 = value_1175
                            value_1177 = True
                            value_1178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1177,))
                            local_t2p_l1741_52cb2ec999_1178 = value_1178
                            value_1180 = local_t2p_l1621_5eca5aa561_30
                            value_1181 = local_t2p_l1741_52cb2ec999_1178
                            value_1182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1180, value_1181, True)
                            value_1183 = local_t2p_l1741_52cb2ec999_1178
                            value_1184 = value_1183
                            value_1185 = value_1184
                        else:
                            pass
                    value_1106()
                else:
                    pass
            else:
                pass
        else:
            pass
        value_1186 = local_t2p_l1621_5eca5aa561_30
        value_1187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1186, True)
        local_t2p_l1742_86d2310fff_1187 = value_1187
        value_1189 = local_t2p_l1742_86d2310fff_1187
        value_1190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1189, True)
        if value_1190:
            value_1192 = local_t2p_l1742_86d2310fff_1187
            value_1191 = value_1192
        else:
            value_1193 = local_t2p_l1619_815cffc3c1_26
            value_1194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1193, True)
            value_1191 = value_1194
        value_1195 = value_1191
        value_1196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1195, True)
        if value_1196:
            value_1197 = local_t2p_l1606_9baef8b129_1
            local_t2p_l1743_be3afb5a83_1197 = value_1197
            value_1199 = "pendingScrollAnchor"
            value_1200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1199,))
            local_t2p_l1744_8831f91762_1200 = value_1200
            value_1202 = local_t2p_l1621_5eca5aa561_30
            value_1203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1202, True)
            value_1204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1203, True)
            if value_1204:
                value_1206 = local_t2p_l1618_0b7ee226e5_24
                value_1207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1206, True)
                value_1208 = 0.0
                value_1209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1208,))
                value_1210 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1207, value_1209, True)
                value_1205 = value_1210
            else:
                value_1211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_1205 = value_1211
            value_1212 = _Cell(value_1205)
            value_1213 = local_t2p_l1621_5eca5aa561_30
            value_1214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1213, True)
            value_1215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1214, True)
            if value_1215:
                value_1217 = local_t2p_l1618_0b7ee226e5_24
                value_1218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1217, True)
                value_1219 = 1.0
                value_1220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1219,))
                value_1221 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1218, value_1220, True)
                value_1216 = value_1221
            else:
                value_1222 = 0.0
                value_1223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1222,))
                value_1216 = value_1223
            value_1224 = _Cell(value_1216)
            value_1225 = local_t2p_l1619_815cffc3c1_26
            value_1226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1225, True)
            value_1227 = _Cell(value_1226)
            value_1228 = local_t2p_l1622_fa4d1e5576_32
            value_1229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1228, True)
            value_1230 = _Cell(value_1229)
            value_1231 = _Vector([value_1212, value_1224, value_1227, value_1230], 4)
            local_t2p_l1745_aac493346b_1231 = _Cell(value_1231)
            value_1233 = local_t2p_l1745_aac493346b_1231
            value_1234 = value_1233
            value_1235 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_1234, True)
            local_t2p_l1746_0f8e5d6a4a_1235 = value_1235
            value_1237 = local_t2p_l1743_be3afb5a83_1197
            value_1238 = local_t2p_l1744_8831f91762_1200
            value_1239 = local_t2p_l1746_0f8e5d6a4a_1235
            value_1240 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1237, value_1238, value_1239, True, True)
            value_1241 = local_t2p_l1746_0f8e5d6a4a_1235
            value_1242 = value_1241
            value_1243 = value_1242
        else:
            pass
        value_1244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_1244)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437 = False
def fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437(state, local_t2p_l1787_4c4167fdca_0, local_t2p_l1788_4e6c2848ab_1, local_t2p_l1789_cf36b144ac_2, local_t2p_l1790_450274f35e_3, local_t2p_l1791_50f7ecbecc_4, local_t2p_l1792_aca0c38372_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437"
    if not _by_value:
        local_t2p_l1787_4c4167fdca_0 = local_t2p_l1787_4c4167fdca_0._value if not local_t2p_l1787_4c4167fdca_0._state else local_t2p_l1787_4c4167fdca_0.get()
        local_t2p_l1788_4e6c2848ab_1 = local_t2p_l1788_4e6c2848ab_1._value if not local_t2p_l1788_4e6c2848ab_1._state else local_t2p_l1788_4e6c2848ab_1.get()
        local_t2p_l1789_cf36b144ac_2 = local_t2p_l1789_cf36b144ac_2._value if not local_t2p_l1789_cf36b144ac_2._state else local_t2p_l1789_cf36b144ac_2.get()
        local_t2p_l1790_450274f35e_3 = local_t2p_l1790_450274f35e_3._value if not local_t2p_l1790_450274f35e_3._state else local_t2p_l1790_450274f35e_3.get()
        local_t2p_l1792_aca0c38372_5 = local_t2p_l1792_aca0c38372_5._value if not local_t2p_l1792_aca0c38372_5._state else local_t2p_l1792_aca0c38372_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437 = True
    try:
        value_7 = local_t2p_l1787_4c4167fdca_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1788_4e6c2848ab_1
        value_10 = local_t2p_l1792_aca0c38372_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1789_cf36b144ac_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1790_450274f35e_3
        value_15 = _Cell(value_14)
        value_16 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0 = False
def fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0(state, local_t2p_l2077_098d73c45b_0, local_t2p_l2078_8b5896a18e_1, local_t2p_l2079_8512047026_2, local_t2p_l2080_34b6c3a29c_3, local_t2p_l2081_91e746e817_4, local_t2p_l2082_b133ec412f_5, local_t2p_l2083_eb28528119_6, local_t2p_l2084_d8c24e59da_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0"
    if not _by_value:
        local_t2p_l2078_8b5896a18e_1 = local_t2p_l2078_8b5896a18e_1._value if not local_t2p_l2078_8b5896a18e_1._state else local_t2p_l2078_8b5896a18e_1.get()
        local_t2p_l2079_8512047026_2 = local_t2p_l2079_8512047026_2._value if not local_t2p_l2079_8512047026_2._state else local_t2p_l2079_8512047026_2.get()
        local_t2p_l2080_34b6c3a29c_3 = local_t2p_l2080_34b6c3a29c_3._value if not local_t2p_l2080_34b6c3a29c_3._state else local_t2p_l2080_34b6c3a29c_3.get()
        local_t2p_l2081_91e746e817_4 = local_t2p_l2081_91e746e817_4._value if not local_t2p_l2081_91e746e817_4._state else local_t2p_l2081_91e746e817_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0 = True
    try:
        value_9 = local_t2p_l2079_8512047026_2
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l2085_1636a98ccb_10 = value_10
        value_12 = local_t2p_l2085_1636a98ccb_10
        value_13 = "removeEventListener"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l2086_1afdb1e639_15 = value_15
        value_17 = local_t2p_l2085_1636a98ccb_10
        value_18 = local_t2p_l2086_1afdb1e639_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l2087_7ab6240dc0_19 = value_19
        value_21 = local_t2p_l2087_7ab6240dc0_19
        value_22 = local_t2p_l2085_1636a98ccb_10
        value_23 = local_t2p_l2086_1afdb1e639_15
        value_24 = "touchstart"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l2080_34b6c3a29c_3
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_26, value_29], 2)
        local_t2p_l2088_c9c74dd12a_30 = _Cell(value_30)
        value_32 = local_t2p_l2088_c9c74dd12a_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l2079_8512047026_2
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        local_t2p_l2089_45b0b1a2e8_37 = value_37
        value_39 = local_t2p_l2089_45b0b1a2e8_37
        value_40 = "removeEventListener"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l2090_40d09093cb_42 = value_42
        value_44 = local_t2p_l2089_45b0b1a2e8_37
        value_45 = local_t2p_l2090_40d09093cb_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l2091_43a546c83e_46 = value_46
        value_48 = local_t2p_l2091_43a546c83e_46
        value_49 = local_t2p_l2089_45b0b1a2e8_37
        value_50 = local_t2p_l2090_40d09093cb_42
        value_51 = "touchend"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l2081_91e746e817_4
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_53, value_56], 2)
        local_t2p_l2092_76ee652a21_57 = _Cell(value_57)
        value_59 = local_t2p_l2092_76ee652a21_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_60, True)
        value_62 = value_61
        value_63 = local_t2p_l2078_8b5896a18e_1
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "_iosTouchEndTimerId", True)
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_64, value_65, True)
        value_67 = not (value_66)
        value_68 = value_67
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
        local_t2p_l2093_ff2a4a20bf_69 = value_69
        value_71 = local_t2p_l2093_ff2a4a20bf_69
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_74 = local_t2p_l2078_8b5896a18e_1
            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "targetWindow", True)
            value_76 = _Cell(value_75)
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_78 = _Cell(value_77)
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_76, value_78)
            value_80 = not (value_79)
            value_81 = value_80
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
            value_73 = value_82
        else:
            value_83 = local_t2p_l2093_ff2a4a20bf_69
            value_73 = value_83
        value_84 = value_73
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_86 = local_t2p_l2078_8b5896a18e_1
            value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "targetWindow", True)
            local_t2p_l2094_42c33c169c_87 = value_87
            value_89 = local_t2p_l2094_42c33c169c_87
            value_90 = "clearTimeout"
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
            local_t2p_l2095_3d3e3e9249_92 = value_92
            value_94 = local_t2p_l2094_42c33c169c_87
            value_95 = local_t2p_l2095_3d3e3e9249_92
            value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
            local_t2p_l2096_4af9f99203_96 = value_96
            value_98 = local_t2p_l2096_4af9f99203_96
            value_99 = local_t2p_l2094_42c33c169c_87
            value_100 = local_t2p_l2095_3d3e3e9249_92
            value_101 = local_t2p_l2078_8b5896a18e_1
            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "_iosTouchEndTimerId", True)
            value_103 = _Cell(value_102)
            value_104 = _Vector([value_103], 1)
            local_t2p_l2097_bcef4ff140_104 = _Cell(value_104)
            value_106 = local_t2p_l2097_bcef4ff140_104
            value_107 = value_106
            value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_107, True)
            value_109 = value_108
            value_110 = local_t2p_l2078_8b5896a18e_1
            local_t2p_l2098_c450038df6_110 = value_110
            value_112 = "_iosTouchEndTimerId"
            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
            local_t2p_l2099_6c4d28240f_113 = value_113
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l2100_975617c521_115 = value_115
            value_117 = local_t2p_l2098_c450038df6_110
            value_118 = local_t2p_l2099_6c4d28240f_113
            value_119 = local_t2p_l2100_975617c521_115
            value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_117, value_118, value_119, True, True)
            value_121 = local_t2p_l2100_975617c521_115
            value_122 = value_121
            value_123 = value_122
        else:
            pass
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_124
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4 = False
def fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4(state, local_t2p_l3020_c46e945e50_0, local_t2p_l3021_769c770f1d_1, local_t2p_l3022_f46c52d41d_2, local_t2p_l3023_338e3cc57d_3, local_t2p_l3024_1beeabeac6_4, local_t2p_l3025_5a66676681_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4"
    if not _by_value:
        local_t2p_l3020_c46e945e50_0 = local_t2p_l3020_c46e945e50_0._value if not local_t2p_l3020_c46e945e50_0._state else local_t2p_l3020_c46e945e50_0.get()
        local_t2p_l3021_769c770f1d_1 = local_t2p_l3021_769c770f1d_1._value if not local_t2p_l3021_769c770f1d_1._state else local_t2p_l3021_769c770f1d_1.get()
        local_t2p_l3022_f46c52d41d_2 = local_t2p_l3022_f46c52d41d_2._value if not local_t2p_l3022_f46c52d41d_2._state else local_t2p_l3022_f46c52d41d_2.get()
        local_t2p_l3023_338e3cc57d_3 = local_t2p_l3023_338e3cc57d_3._value if not local_t2p_l3023_338e3cc57d_3._state else local_t2p_l3023_338e3cc57d_3.get()
        local_t2p_l3025_5a66676681_5 = local_t2p_l3025_5a66676681_5._value if not local_t2p_l3025_5a66676681_5._state else local_t2p_l3025_5a66676681_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4, unit_4b904c3060f4, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4 = True
    try:
        value_7 = local_t2p_l3020_c46e945e50_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3021_769c770f1d_1
        value_10 = local_t2p_l3025_5a66676681_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3022_f46c52d41d_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3023_338e3cc57d_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3025_5a66676681_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l3025_5a66676681_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f = False
def fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f(state, local_t2p_l3935_7af8072874_0, local_t2p_l3936_d6ed3ddf58_1, local_t2p_l3937_fe74bdac1e_2, local_t2p_l3938_9577e71c25_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f"
    if not _by_value:
        local_t2p_l3935_7af8072874_0 = local_t2p_l3935_7af8072874_0._value if not local_t2p_l3935_7af8072874_0._state else local_t2p_l3935_7af8072874_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f = True
    try:
        value_5 = local_t2p_l3935_7af8072874_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef = False
def fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef(state, local_t2p_l4020_efd975959a_0, local_t2p_l4021_19f52cd4ee_1, local_t2p_l4022_dc8992304b_2, local_t2p_l4023_23c687c7b5_3, local_t2p_l4024_f129c921a3_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef"
    if not _by_value:
        local_t2p_l4020_efd975959a_0 = local_t2p_l4020_efd975959a_0._value if not local_t2p_l4020_efd975959a_0._state else local_t2p_l4020_efd975959a_0.get()
        local_t2p_l4021_19f52cd4ee_1 = local_t2p_l4021_19f52cd4ee_1._value if not local_t2p_l4021_19f52cd4ee_1._state else local_t2p_l4021_19f52cd4ee_1.get()
        local_t2p_l4022_dc8992304b_2 = local_t2p_l4022_dc8992304b_2._value if not local_t2p_l4022_dc8992304b_2._state else local_t2p_l4022_dc8992304b_2.get()
        local_t2p_l4024_f129c921a3_4 = local_t2p_l4024_f129c921a3_4._value if not local_t2p_l4024_f129c921a3_4._state else local_t2p_l4024_f129c921a3_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef = True
    try:
        value_6 = local_t2p_l4020_efd975959a_0
        value_7 = local_t2p_l4024_f129c921a3_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4021_19f52cd4ee_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4022_dc8992304b_2
        value_12 = _Cell(value_11)
        value_13 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856 = False
def fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856(state, local_t2p_l4043_2984959a69_0, local_t2p_l4044_0da2cf608d_1, local_t2p_l4045_5e409b4d41_2, local_t2p_l4046_0a56d88530_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856"
    if not _by_value:
        local_t2p_l4043_2984959a69_0 = local_t2p_l4043_2984959a69_0._value if not local_t2p_l4043_2984959a69_0._state else local_t2p_l4043_2984959a69_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856 = True
    try:
        value_5 = local_t2p_l4043_2984959a69_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value
