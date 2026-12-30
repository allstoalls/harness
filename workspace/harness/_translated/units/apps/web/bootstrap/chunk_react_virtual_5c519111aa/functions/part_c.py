# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_fn_35507____310914503a = False
def fn_chunk_react_virtual_mjs_t2p_fn_35507____310914503a(state, local_t2p_l601_17bd24895f_0, local_t2p_l602_35ad8f350d_1, local_t2p_l603_659002e41b_2, local_t2p_l604_5c73495b6a_3, local_t2p_l605_f3210bc4db_4, local_t2p_l606_548bfca67e_5, local_t2p_l607_d1388aeabe_6, local_t2p_l608_0813a5c274_7, local_t2p_l609_8eb6f84026_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35507____310914503a"
    if not _by_value:
        local_t2p_l601_17bd24895f_0 = local_t2p_l601_17bd24895f_0._value if not local_t2p_l601_17bd24895f_0._state else local_t2p_l601_17bd24895f_0.get()
        local_t2p_l602_35ad8f350d_1 = local_t2p_l602_35ad8f350d_1._value if not local_t2p_l602_35ad8f350d_1._state else local_t2p_l602_35ad8f350d_1.get()
        local_t2p_l603_659002e41b_2 = local_t2p_l603_659002e41b_2._value if not local_t2p_l603_659002e41b_2._state else local_t2p_l603_659002e41b_2.get()
        local_t2p_l604_5c73495b6a_3 = local_t2p_l604_5c73495b6a_3._value if not local_t2p_l604_5c73495b6a_3._state else local_t2p_l604_5c73495b6a_3.get()
        local_t2p_l609_8eb6f84026_8 = local_t2p_l609_8eb6f84026_8._value if not local_t2p_l609_8eb6f84026_8._state else local_t2p_l609_8eb6f84026_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35507____310914503a, unit_232313f05355, unit_408a44ecdc23, unit_7b3fe7ddb961, unit_8ce6fe68a7a5, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35507____310914503a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35507____310914503a = True
    try:
        value_10 = local_t2p_l604_5c73495b6a_3
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l610_8fcb7e5587_13 = value_13
        value_15 = local_t2p_l610_8fcb7e5587_13
        def value_16():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35590___685c9daf14(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_16()
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35590___685c9daf14, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35590___685c9daf14), (state, ))
        value_17 = value_16()
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getScrollElement", 0.0, "()=>typeof document!==`undefined`?window:null", False, True, value_17, True)
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "getScrollElement", value_18, True)
        value_20 = local_t2p_l610_8fcb7e5587_13
        value_21 = local_t2p_l601_17bd24895f_0
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "observeElementRect", value_22, True)
        value_24 = local_t2p_l610_8fcb7e5587_13
        value_25 = local_t2p_l602_35ad8f350d_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "observeElementOffset", value_26, True)
        value_28 = local_t2p_l610_8fcb7e5587_13
        value_29 = local_t2p_l603_659002e41b_2
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "scrollToFn", value_30, True)
        value_32 = local_t2p_l610_8fcb7e5587_13
        def value_33():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_33()
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b), (state, ))
        value_34 = value_33()
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "initialOffset", 0.0, "()=>typeof document!==`undefined`?window.scrollY:0", False, True, value_34, True)
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "initialOffset", value_35, True)
        value_37 = local_t2p_l610_8fcb7e5587_13
        value_38 = local_t2p_l609_8eb6f84026_8
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_37, value_38, True)
        value_40 = local_t2p_l610_8fcb7e5587_13
        value_41 = value_40
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l611_023b6f0a0f_43 = _Cell(value_43)
        value_45 = local_t2p_l611_023b6f0a0f_43
        value_46 = value_45
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_46, "useVirtualizerBase", True, True)
        return value_47
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9 = False
def fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9(state, local_t2p_l824_24222d541b_0, local_t2p_l825_ee2860b1a6_1, local_t2p_l826_eb84f48600_2, local_t2p_l827_cb9fe9de61_3, local_t2p_l828_23cbb029ff_4, local_t2p_l829_99e41982d7_5, local_t2p_l830_503ec3ddf1_6, local_t2p_l831_ccd751c3fb_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9"
    if not _by_value:
        local_t2p_l824_24222d541b_0 = local_t2p_l824_24222d541b_0._value if not local_t2p_l824_24222d541b_0._state else local_t2p_l824_24222d541b_0.get()
        local_t2p_l825_ee2860b1a6_1 = local_t2p_l825_ee2860b1a6_1._value if not local_t2p_l825_ee2860b1a6_1._state else local_t2p_l825_ee2860b1a6_1.get()
        local_t2p_l826_eb84f48600_2 = local_t2p_l826_eb84f48600_2._value if not local_t2p_l826_eb84f48600_2._state else local_t2p_l826_eb84f48600_2.get()
        local_t2p_l827_cb9fe9de61_3 = local_t2p_l827_cb9fe9de61_3._value if not local_t2p_l827_cb9fe9de61_3._state else local_t2p_l827_cb9fe9de61_3.get()
        local_t2p_l828_23cbb029ff_4 = local_t2p_l828_23cbb029ff_4._value if not local_t2p_l828_23cbb029ff_4._state else local_t2p_l828_23cbb029ff_4.get()
        local_t2p_l829_99e41982d7_5 = local_t2p_l829_99e41982d7_5._value if not local_t2p_l829_99e41982d7_5._state else local_t2p_l829_99e41982d7_5.get()
        local_t2p_l831_ccd751c3fb_7 = local_t2p_l831_ccd751c3fb_7._value if not local_t2p_l831_ccd751c3fb_7._state else local_t2p_l831_ccd751c3fb_7.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9, unit_010ddc700f9b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9 = True
    try:
        value_9 = local_t2p_l824_24222d541b_0
        value_10 = local_t2p_l825_ee2860b1a6_1
        value_11 = local_t2p_l826_eb84f48600_2
        value_12 = local_t2p_l827_cb9fe9de61_3
        value_13 = local_t2p_l831_ccd751c3fb_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l828_23cbb029ff_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l829_99e41982d7_5
        value_18 = _Cell(value_17)
        value_19 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_3677____c6d55534a5 = False
def fn_chunk_react_virtual_mjs_t2p_fn_3677____c6d55534a5(state, local_t2p_l902_a41dcfb6d4_0, local_t2p_l903_d57d2019b6_1, local_t2p_l904_e7b9d7ae21_2, local_t2p_l905_9650a0a178_3, local_t2p_l906_90092b2cc7_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_3677____c6d55534a5"
    if not _by_value:
        local_t2p_l902_a41dcfb6d4_0 = local_t2p_l902_a41dcfb6d4_0._value if not local_t2p_l902_a41dcfb6d4_0._state else local_t2p_l902_a41dcfb6d4_0.get()
        local_t2p_l903_d57d2019b6_1 = local_t2p_l903_d57d2019b6_1._value if not local_t2p_l903_d57d2019b6_1._state else local_t2p_l903_d57d2019b6_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_3677____c6d55534a5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_3677____c6d55534a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_3677____c6d55534a5 = True
    try:
        value_6 = local_t2p_l902_a41dcfb6d4_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l907_a3437a993c_7 = value_7
        value_9 = local_t2p_l907_a3437a993c_7
        value_10 = "removeEventListener"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l908_7db36b2428_12 = value_12
        value_14 = local_t2p_l907_a3437a993c_7
        value_15 = local_t2p_l908_7db36b2428_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l909_909fbe256a_16 = value_16
        value_18 = local_t2p_l909_909fbe256a_16
        value_19 = local_t2p_l907_a3437a993c_7
        value_20 = local_t2p_l908_7db36b2428_12
        value_21 = "resize"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l903_d57d2019b6_1
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_23, value_26], 2)
        local_t2p_l910_a5cac83124_27 = _Cell(value_27)
        value_29 = local_t2p_l910_a5cac83124_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_30, True)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a = False
def fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a(state, local_t2p_l1010_9d06159309_0, local_t2p_l1011_0b8148a55f_1, local_t2p_l1012_d9641f60b9_2, local_t2p_l1013_78f7c393d1_3, local_t2p_l1014_c613cca9a6_4, local_t2p_l1015_0e45ce844a_5, local_t2p_l1016_c31e294762_6, local_t2p_l1017_9476119c8e_7, local_t2p_l1018_14cb2ba68c_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a"
    if not _by_value:
        local_t2p_l1010_9d06159309_0 = local_t2p_l1010_9d06159309_0._value if not local_t2p_l1010_9d06159309_0._state else local_t2p_l1010_9d06159309_0.get()
        local_t2p_l1011_0b8148a55f_1 = local_t2p_l1011_0b8148a55f_1._value if not local_t2p_l1011_0b8148a55f_1._state else local_t2p_l1011_0b8148a55f_1.get()
        local_t2p_l1012_d9641f60b9_2 = local_t2p_l1012_d9641f60b9_2._value if not local_t2p_l1012_d9641f60b9_2._state else local_t2p_l1012_d9641f60b9_2.get()
        local_t2p_l1013_78f7c393d1_3 = local_t2p_l1013_78f7c393d1_3._value if not local_t2p_l1013_78f7c393d1_3._state else local_t2p_l1013_78f7c393d1_3.get()
        local_t2p_l1014_c613cca9a6_4 = local_t2p_l1014_c613cca9a6_4._value if not local_t2p_l1014_c613cca9a6_4._state else local_t2p_l1014_c613cca9a6_4.get()
        local_t2p_l1015_0e45ce844a_5 = local_t2p_l1015_0e45ce844a_5._value if not local_t2p_l1015_0e45ce844a_5._state else local_t2p_l1015_0e45ce844a_5.get()
        local_t2p_l1016_c31e294762_6 = local_t2p_l1016_c31e294762_6._value if not local_t2p_l1016_c31e294762_6._state else local_t2p_l1016_c31e294762_6.get()
        local_t2p_l1018_14cb2ba68c_8 = local_t2p_l1018_14cb2ba68c_8._value if not local_t2p_l1018_14cb2ba68c_8._state else local_t2p_l1018_14cb2ba68c_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a, unit_7ec2e00a4d29
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a = True
    try:
        value_10 = local_t2p_l1010_9d06159309_0
        value_11 = local_t2p_l1011_0b8148a55f_1
        value_12 = local_t2p_l1012_d9641f60b9_2
        value_13 = local_t2p_l1013_78f7c393d1_3
        value_14 = local_t2p_l1014_c613cca9a6_4
        value_15 = local_t2p_l1018_14cb2ba68c_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1015_0e45ce844a_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1016_c31e294762_6
        value_20 = _Cell(value_19)
        value_21 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_4545____c243880a38(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4897____ff7e4b6ea1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_4897____ff7e4b6ea1(state, local_t2p_l1092_b1d9b8ff39_0, local_t2p_l1093_c475a4fb51_1, local_t2p_l1094_94c0690383_2, local_t2p_l1095_baf5403672_3, local_t2p_l1096_5d05e007d6_4, local_t2p_l1097_e0f447ecb2_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4897____ff7e4b6ea1"
    if not _by_value:
        local_t2p_l1092_b1d9b8ff39_0 = local_t2p_l1092_b1d9b8ff39_0._value if not local_t2p_l1092_b1d9b8ff39_0._state else local_t2p_l1092_b1d9b8ff39_0.get()
        local_t2p_l1096_5d05e007d6_4 = local_t2p_l1096_5d05e007d6_4._value if not local_t2p_l1096_5d05e007d6_4._state else local_t2p_l1096_5d05e007d6_4.get()
        local_t2p_l1097_e0f447ecb2_5 = local_t2p_l1097_e0f447ecb2_5._value if not local_t2p_l1097_e0f447ecb2_5._state else local_t2p_l1097_e0f447ecb2_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4897____ff7e4b6ea1, unit_010ddc700f9b, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4897____ff7e4b6ea1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4897____ff7e4b6ea1 = True
    try:
        value_7 = local_t2p_l1092_b1d9b8ff39_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l1096_5d05e007d6_4
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1097_e0f447ecb2_5
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1096_5d05e007d6_4
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                return value_16(value_19)
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710), (state, capture0,))
        value_20 = value_16(value_15)
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "win=>instance.options.horizontal?win.scrollX:win.scrollY", False, True, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_11, value_13, value_22], 3)
        local_t2p_l1098_5d247c8d0c_23 = _Cell(value_23)
        value_25 = local_t2p_l1098_5d247c8d0c_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_26, "observeOffset", True, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_6876____debfb2de67 = False
def fn_chunk_react_virtual_mjs_t2p_fn_6876____debfb2de67(state, local_t2p_l1505_d5ef840ef8_0, local_t2p_l1506_64be332e84_1, local_t2p_l1507_9728d5a870_2, local_t2p_l1508_b6b480bde9_3, local_t2p_l1509_b53483743d_4, local_t2p_l1510_6138a3bfe8_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_6876____debfb2de67"
    if not _by_value:
        local_t2p_l1505_d5ef840ef8_0 = local_t2p_l1505_d5ef840ef8_0._value if not local_t2p_l1505_d5ef840ef8_0._state else local_t2p_l1505_d5ef840ef8_0.get()
        local_t2p_l1506_64be332e84_1 = local_t2p_l1506_64be332e84_1._value if not local_t2p_l1506_64be332e84_1._state else local_t2p_l1506_64be332e84_1.get()
        local_t2p_l1507_9728d5a870_2 = local_t2p_l1507_9728d5a870_2._value if not local_t2p_l1507_9728d5a870_2._state else local_t2p_l1507_9728d5a870_2.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_6876____debfb2de67, unit_408a44ecdc23, unit_73e301235121, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_6876____debfb2de67:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_6876____debfb2de67 = True
    try:
        value_7 = local_t2p_l1507_9728d5a870_2
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = local_t2p_l1507_9728d5a870_2
            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l1506_64be332e84_1
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "targetWindow", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        value_15 = not (value_14)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        local_t2p_l1511_ccf4a2c3c8_17 = value_17
        value_19 = local_t2p_l1511_ccf4a2c3c8_17
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_22 = local_t2p_l1511_ccf4a2c3c8_17
            value_21 = value_22
        else:
            value_23 = local_t2p_l1506_64be332e84_1
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "targetWindow", True)
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "ResizeObserver", True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
            value_27 = not (value_26)
            value_28 = value_27
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
            value_21 = value_29
        value_30 = value_21
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_32
        else:
            pass
        value_33 = local_t2p_l1506_64be332e84_1
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "targetWindow", True)
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "ResizeObserver", True)
        value_36 = local_t2p_l1505_d5ef840ef8_0
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l1506_64be332e84_1
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7016____10ef59f9e0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                value_43 = capture1._value if not capture1._state else capture1.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                return value_40(value_42, value_45)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7016____10ef59f9e0, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7016____10ef59f9e0), (state, capture0, capture1,))
        value_46 = value_40(value_37, value_39)
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "entries=>{entries.forEach(entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()})}", False, True, value_46, True)
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l1512_9bdb08a4b7_49 = _Cell(value_49)
        value_51 = local_t2p_l1512_9bdb08a4b7_49
        value_52 = value_51
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_35, value_52, True)
        local_t2p_l1513_dfad8940a9_53 = value_53
        value_55 = local_t2p_l1507_9728d5a870_2
        value_56 = local_t2p_l1513_dfad8940a9_53
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_56, True)
        value_58 = local_t2p_l1513_dfad8940a9_53
        value_59 = value_58
        value_60 = value_59
        return value_60
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db = False
def fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db(state, local_t2p_l1563_0b31a137e5_0, local_t2p_l1564_e5776ec7dd_1, local_t2p_l1565_1c867710b4_2, local_t2p_l1566_95039040d1_3, local_t2p_l1567_78e24b75a8_4, local_t2p_l1568_1f96886123_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db"
    if not _by_value:
        local_t2p_l1564_e5776ec7dd_1 = local_t2p_l1564_e5776ec7dd_1._value if not local_t2p_l1564_e5776ec7dd_1._state else local_t2p_l1564_e5776ec7dd_1.get()
        local_t2p_l1568_1f96886123_5 = local_t2p_l1568_1f96886123_5._value if not local_t2p_l1568_1f96886123_5._state else local_t2p_l1568_1f96886123_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l1569_796877d639_7 = value_7
        value_9 = local_t2p_l1569_796877d639_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = local_t2p_l1564_e5776ec7dd_1
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = _Vector([], 0)
        local_t2p_l1570_7c3e50e5c3_15 = _Cell(value_15)
        value_17 = local_t2p_l1570_7c3e50e5c3_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_18, "get", True, True)
        local_t2p_l1571_b53a56d587_19 = value_19
        value_21 = local_t2p_l1569_796877d639_7
        value_22 = local_t2p_l1571_b53a56d587_19
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_21, value_22, True)
        value_24 = local_t2p_l1571_b53a56d587_19
        value_25 = value_24
        value_26 = value_25
        value_27 = _Cell(value_26)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_29 = _Cell(value_28)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_27, value_29)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = 0.0
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_38 = value_37
            value_34 = value_38
        else:
            value_39 = local_t2p_l1569_796877d639_7
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
            local_t2p_l1572_4daf635c62_40 = value_40
            value_42 = local_t2p_l1572_4daf635c62_40
            value_43 = "unobserve"
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
            value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
            local_t2p_l1573_d074ebd4a5_45 = value_45
            value_47 = local_t2p_l1572_4daf635c62_40
            value_48 = local_t2p_l1573_d074ebd4a5_45
            value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
            local_t2p_l1574_538c9becae_49 = value_49
            value_51 = local_t2p_l1574_538c9becae_49
            value_52 = local_t2p_l1572_4daf635c62_40
            value_53 = local_t2p_l1573_d074ebd4a5_45
            value_54 = local_t2p_l1568_1f96886123_5
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l1575_20a0f2bf0e_56 = _Cell(value_56)
            value_58 = local_t2p_l1575_20a0f2bf0e_56
            value_59 = value_58
            value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_59, True)
            value_61 = value_60
            value_34 = value_61
        return value_34
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac = False
def fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac(state, local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1594_3dcc330c67_4, local_t2p_l1595_1da9b876fe_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac"
    if not _by_value:
        local_t2p_l1590_bf43ab69f7_0 = local_t2p_l1590_bf43ab69f7_0._value if not local_t2p_l1590_bf43ab69f7_0._state else local_t2p_l1590_bf43ab69f7_0.get()
        local_t2p_l1591_6a01b3a610_1 = local_t2p_l1591_6a01b3a610_1._value if not local_t2p_l1591_6a01b3a610_1._state else local_t2p_l1591_6a01b3a610_1.get()
        local_t2p_l1592_e56ce52d78_2 = local_t2p_l1592_e56ce52d78_2._value if not local_t2p_l1592_e56ce52d78_2._state else local_t2p_l1592_e56ce52d78_2.get()
        local_t2p_l1593_28a1848bf9_3 = local_t2p_l1593_28a1848bf9_3._value if not local_t2p_l1593_28a1848bf9_3._state else local_t2p_l1593_28a1848bf9_3.get()
        local_t2p_l1595_1da9b876fe_5 = local_t2p_l1595_1da9b876fe_5._value if not local_t2p_l1595_1da9b876fe_5._state else local_t2p_l1595_1da9b876fe_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac, unit_8e3a9c397fa9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac = True
    try:
        value_7 = local_t2p_l1590_bf43ab69f7_0
        value_8 = local_t2p_l1591_6a01b3a610_1
        value_9 = local_t2p_l1595_1da9b876fe_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1592_e56ce52d78_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1593_28a1848bf9_3
        value_14 = _Cell(value_13)
        value_15 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_8054____c135631bac = False
def fn_chunk_react_virtual_mjs_t2p_fn_8054____c135631bac(state, local_t2p_l1596_c4e2ed7e59_0, local_t2p_l1597_81ec187a82_1, local_t2p_l1598_3960fbc2a8_2, local_t2p_l1599_184872641d_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_8054____c135631bac"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_8054____c135631bac, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_8054____c135631bac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_8054____c135631bac = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011 = False
def fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011(state, local_t2p_l1905_5545156cf8_0, local_t2p_l1906_a90da381cf_1, local_t2p_l1907_0528553063_2, local_t2p_l1908_5cafaa0419_3, local_t2p_l1909_ee6cc7fb0c_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011"
    if not _by_value:
        local_t2p_l1905_5545156cf8_0 = local_t2p_l1905_5545156cf8_0._value if not local_t2p_l1905_5545156cf8_0._state else local_t2p_l1905_5545156cf8_0.get()
        local_t2p_l1906_a90da381cf_1 = local_t2p_l1906_a90da381cf_1._value if not local_t2p_l1906_a90da381cf_1._state else local_t2p_l1906_a90da381cf_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011, unit_8ce6fe68a7a5, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011 = True
    try:
        value_6 = local_t2p_l1905_5545156cf8_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1906_a90da381cf_1
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                return value_10(value_12, value_15)
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676), (state, capture0, capture1,))
        value_16 = value_10(value_7, value_9)
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{this.cleanup()}", False, True, value_16, True)
        return value_17
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2 = False
def fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2(state, local_t2p_l1997_acde40acd6_0, local_t2p_l1998_b44d98d499_1, local_t2p_l1999_8519d420e3_2, local_t2p_l2000_20f210833c_3, local_t2p_l2001_7ef093e21e_4, local_t2p_l2002_46b133a14b_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2"
    if not _by_value:
        local_t2p_l1997_acde40acd6_0 = local_t2p_l1997_acde40acd6_0._value if not local_t2p_l1997_acde40acd6_0._state else local_t2p_l1997_acde40acd6_0.get()
        local_t2p_l1998_b44d98d499_1 = local_t2p_l1998_b44d98d499_1._value if not local_t2p_l1998_b44d98d499_1._state else local_t2p_l1998_b44d98d499_1.get()
        local_t2p_l1999_8519d420e3_2 = local_t2p_l1999_8519d420e3_2._value if not local_t2p_l1999_8519d420e3_2._state else local_t2p_l1999_8519d420e3_2.get()
        local_t2p_l2000_20f210833c_3 = local_t2p_l2000_20f210833c_3._value if not local_t2p_l2000_20f210833c_3._state else local_t2p_l2000_20f210833c_3.get()
        local_t2p_l2002_46b133a14b_5 = local_t2p_l2002_46b133a14b_5._value if not local_t2p_l2002_46b133a14b_5._state else local_t2p_l2002_46b133a14b_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2, unit_4e31027b0653, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2 = True
    try:
        value_7 = local_t2p_l1997_acde40acd6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1998_b44d98d499_1
        value_10 = local_t2p_l2002_46b133a14b_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1999_8519d420e3_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2000_20f210833c_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2002_46b133a14b_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l2002_46b133a14b_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_11906____54d4e59c29(state, value_8, value_9, value_11, value_13, value_15, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b = False
def fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b(state, local_t2p_l2377_fdca215500_0, local_t2p_l2378_e598130898_1, local_t2p_l2379_235b47e7fe_2, local_t2p_l2380_79e4731f5d_3, local_t2p_l2381_bec785af05_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b"
    if not _by_value:
        local_t2p_l2378_e598130898_1 = local_t2p_l2378_e598130898_1._value if not local_t2p_l2378_e598130898_1._state else local_t2p_l2378_e598130898_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b = True
    try:
        value_6 = local_t2p_l2378_e598130898_1
        local_t2p_l2382_e4f1ef2514_6 = value_6
        value_8 = local_t2p_l2382_e4f1ef2514_6
        value_9 = "getMeasurementOptions"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2383_20d39dd500_11 = value_11
        value_13 = local_t2p_l2382_e4f1ef2514_6
        value_14 = local_t2p_l2383_20d39dd500_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2384_b454300488_15 = value_15
        value_17 = local_t2p_l2384_b454300488_15
        value_18 = local_t2p_l2382_e4f1ef2514_6
        value_19 = local_t2p_l2383_20d39dd500_11
        value_20 = _Vector([], 0)
        local_t2p_l2385_29702a686e_20 = _Cell(value_20)
        value_22 = local_t2p_l2385_29702a686e_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l2378_e598130898_1
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "itemSizeCacheVersion", True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_26, value_29], 2)
        local_t2p_l2386_da0dc383be_30 = _Cell(value_30)
        value_32 = local_t2p_l2386_da0dc383be_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_33, True)
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_18971____bf06218ae5 = False
def fn_chunk_react_virtual_mjs_t2p_fn_18971____bf06218ae5(state, local_t2p_l2658_93bafbe743_0, local_t2p_l2659_61be9619bc_1, local_t2p_l2660_ddefda8e71_2, local_t2p_l2661_654e6cf3ca_3, local_t2p_l2662_8ee177aea1_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_18971____bf06218ae5"
    if not _by_value:
        local_t2p_l2659_61be9619bc_1 = local_t2p_l2659_61be9619bc_1._value if not local_t2p_l2659_61be9619bc_1._state else local_t2p_l2659_61be9619bc_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_18971____bf06218ae5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_18971____bf06218ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_18971____bf06218ae5 = True
    try:
        value_6 = local_t2p_l2659_61be9619bc_1
        local_t2p_l2663_5073f6205c_6 = value_6
        value_8 = local_t2p_l2663_5073f6205c_6
        value_9 = "getMeasurements"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2664_55074d5486_11 = value_11
        value_13 = local_t2p_l2663_5073f6205c_6
        value_14 = local_t2p_l2664_55074d5486_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2665_801c35dd20_15 = value_15
        value_17 = local_t2p_l2665_801c35dd20_15
        value_18 = local_t2p_l2663_5073f6205c_6
        value_19 = local_t2p_l2664_55074d5486_11
        value_20 = _Vector([], 0)
        local_t2p_l2666_8a1fe421eb_20 = _Cell(value_20)
        value_22 = local_t2p_l2666_8a1fe421eb_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l2659_61be9619bc_1
        local_t2p_l2667_ed06f3093e_27 = value_27
        value_29 = local_t2p_l2667_ed06f3093e_27
        value_30 = "getSize"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l2668_88db75a495_32 = value_32
        value_34 = local_t2p_l2667_ed06f3093e_27
        value_35 = local_t2p_l2668_88db75a495_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l2669_51c0d98159_36 = value_36
        value_38 = local_t2p_l2669_51c0d98159_36
        value_39 = local_t2p_l2667_ed06f3093e_27
        value_40 = local_t2p_l2668_88db75a495_32
        value_41 = _Vector([], 0)
        local_t2p_l2670_63dc496705_41 = _Cell(value_41)
        value_43 = local_t2p_l2670_63dc496705_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l2659_61be9619bc_1
        local_t2p_l2671_a152dd866f_48 = value_48
        value_50 = local_t2p_l2671_a152dd866f_48
        value_51 = "getScrollOffset"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l2672_71cba14d80_53 = value_53
        value_55 = local_t2p_l2671_a152dd866f_48
        value_56 = local_t2p_l2672_71cba14d80_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l2673_d95e56851b_57 = value_57
        value_59 = local_t2p_l2673_d95e56851b_57
        value_60 = local_t2p_l2671_a152dd866f_48
        value_61 = local_t2p_l2672_71cba14d80_53
        value_62 = _Vector([], 0)
        local_t2p_l2674_2ea4419074_62 = _Cell(value_62)
        value_64 = local_t2p_l2674_2ea4419074_62
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_65, True)
        value_67 = value_66
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l2659_61be9619bc_1
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "options", True)
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "lanes", True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_26, value_47, value_68, value_72], 4)
        local_t2p_l2675_9c086e6359_73 = _Cell(value_73)
        value_75 = local_t2p_l2675_9c086e6359_73
        value_76 = value_75
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_76, True)
        return value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_23652____5b5c3145ce = False
def fn_chunk_react_virtual_mjs_t2p_fn_23652____5b5c3145ce(state, local_t2p_l3132_f69f176201_0, local_t2p_l3133_a75fd1c092_1, local_t2p_l3134_42be3cc762_2, local_t2p_l3135_f26e03e406_3, local_t2p_l3136_f0667162d2_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_23652____5b5c3145ce"
    if not _by_value:
        local_t2p_l3133_a75fd1c092_1 = local_t2p_l3133_a75fd1c092_1._value if not local_t2p_l3133_a75fd1c092_1._state else local_t2p_l3133_a75fd1c092_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_23652____5b5c3145ce, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_23652____5b5c3145ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_23652____5b5c3145ce = True
    try:
        value_6 = local_t2p_l3133_a75fd1c092_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "scrollElement", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = 0.0
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
            return value_14
        else:
            pass
        value_15 = local_t2p_l3133_a75fd1c092_1
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "scrollElement", True)
        value_17 = "scrollHeight"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_16, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = local_t2p_l3133_a75fd1c092_1
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "options", True)
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "horizontal", True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
            if value_26:
                value_28 = local_t2p_l3133_a75fd1c092_1
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "scrollElement", True)
                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "scrollWidth", True)
                value_31 = local_t2p_l3133_a75fd1c092_1
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "scrollElement", True)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "clientWidth", True)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_30, value_33, True)
                value_27 = value_34
            else:
                value_35 = local_t2p_l3133_a75fd1c092_1
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "scrollElement", True)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "scrollHeight", True)
                value_38 = local_t2p_l3133_a75fd1c092_1
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "scrollElement", True)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "clientHeight", True)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_37, value_40, True)
                value_27 = value_41
            return value_27
        else:
            value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "doc", False, True)
            local_t2p_l3137_373920fb86_42 = value_42
            value_44 = local_t2p_l3137_373920fb86_42
            value_45 = local_t2p_l3133_a75fd1c092_1
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "scrollElement", True)
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "document", True)
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "documentElement", True)
            value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_48, True)
            value_50 = local_t2p_l3133_a75fd1c092_1
            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "options", True)
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "horizontal", True)
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
            if value_53:
                value_55 = local_t2p_l3137_373920fb86_42
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "scrollWidth", True)
                value_58 = local_t2p_l3133_a75fd1c092_1
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "scrollElement", True)
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "innerWidth", True)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_57, value_60, True)
                value_54 = value_61
            else:
                value_62 = local_t2p_l3137_373920fb86_42
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "scrollHeight", True)
                value_65 = local_t2p_l3133_a75fd1c092_1
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "scrollElement", True)
                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "innerHeight", True)
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_64, value_67, True)
                value_54 = value_68
            return value_54
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d = False
def fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d(state, local_t2p_l3188_4fe2df96cb_0, local_t2p_l3189_a2b5e28346_1, local_t2p_l3190_f6a9bad66b_2, local_t2p_l3191_8c5e46d609_3, local_t2p_l3192_06a636a8fc_4, local_t2p_l3193_041b641ba6_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d"
    if not _by_value:
        local_t2p_l3188_4fe2df96cb_0 = local_t2p_l3188_4fe2df96cb_0._value if not local_t2p_l3188_4fe2df96cb_0._state else local_t2p_l3188_4fe2df96cb_0.get()
        local_t2p_l3189_a2b5e28346_1 = local_t2p_l3189_a2b5e28346_1._value if not local_t2p_l3189_a2b5e28346_1._state else local_t2p_l3189_a2b5e28346_1.get()
        local_t2p_l3190_f6a9bad66b_2 = local_t2p_l3190_f6a9bad66b_2._value if not local_t2p_l3190_f6a9bad66b_2._state else local_t2p_l3190_f6a9bad66b_2.get()
        local_t2p_l3191_8c5e46d609_3 = local_t2p_l3191_8c5e46d609_3._value if not local_t2p_l3191_8c5e46d609_3._state else local_t2p_l3191_8c5e46d609_3.get()
        local_t2p_l3193_041b641ba6_5 = local_t2p_l3193_041b641ba6_5._value if not local_t2p_l3193_041b641ba6_5._state else local_t2p_l3193_041b641ba6_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d = True
    try:
        value_7 = local_t2p_l3188_4fe2df96cb_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3189_a2b5e28346_1
        value_10 = local_t2p_l3193_041b641ba6_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3190_f6a9bad66b_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3191_8c5e46d609_3
        value_15 = _Cell(value_14)
        value_16 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_24209____07453b04fe(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13 = False
def fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13(state, local_t2p_l3300_7db9375bac_0, local_t2p_l3301_3ebd075ef5_1, local_t2p_l3302_0fb35d07b8_2, local_t2p_l3303_ce5fb1c96b_3, local_t2p_l3304_8f1b7861fd_4, local_t2p_l3305_ec3a25ea52_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13"
    if not _by_value:
        local_t2p_l3300_7db9375bac_0 = local_t2p_l3300_7db9375bac_0._value if not local_t2p_l3300_7db9375bac_0._state else local_t2p_l3300_7db9375bac_0.get()
        local_t2p_l3301_3ebd075ef5_1 = local_t2p_l3301_3ebd075ef5_1._value if not local_t2p_l3301_3ebd075ef5_1._state else local_t2p_l3301_3ebd075ef5_1.get()
        local_t2p_l3302_0fb35d07b8_2 = local_t2p_l3302_0fb35d07b8_2._value if not local_t2p_l3302_0fb35d07b8_2._state else local_t2p_l3302_0fb35d07b8_2.get()
        local_t2p_l3303_ce5fb1c96b_3 = local_t2p_l3303_ce5fb1c96b_3._value if not local_t2p_l3303_ce5fb1c96b_3._state else local_t2p_l3303_ce5fb1c96b_3.get()
        local_t2p_l3305_ec3a25ea52_5 = local_t2p_l3305_ec3a25ea52_5._value if not local_t2p_l3305_ec3a25ea52_5._state else local_t2p_l3305_ec3a25ea52_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13, unit_51fda80c043a, unit_aeda36f2ade4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13 = True
    try:
        value_7 = local_t2p_l3300_7db9375bac_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3301_3ebd075ef5_1
        value_10 = local_t2p_l3305_ec3a25ea52_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3302_0fb35d07b8_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3303_ce5fb1c96b_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3305_ec3a25ea52_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3305_ec3a25ea52_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_fn_24809____99cc43c203(state, value_8, value_9, value_11, value_13, value_15, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987 = False
def fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987(state, local_t2p_l3601_edaa1b7a5f_0, local_t2p_l3602_9795715b15_1, local_t2p_l3603_6881214490_2, local_t2p_l3604_10eed67a87_3, local_t2p_l3605_e887d6a94f_4, local_t2p_l3606_b4cf7dac01_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987"
    if not _by_value:
        local_t2p_l3601_edaa1b7a5f_0 = local_t2p_l3601_edaa1b7a5f_0._value if not local_t2p_l3601_edaa1b7a5f_0._state else local_t2p_l3601_edaa1b7a5f_0.get()
        local_t2p_l3602_9795715b15_1 = local_t2p_l3602_9795715b15_1._value if not local_t2p_l3602_9795715b15_1._state else local_t2p_l3602_9795715b15_1.get()
        local_t2p_l3603_6881214490_2 = local_t2p_l3603_6881214490_2._value if not local_t2p_l3603_6881214490_2._state else local_t2p_l3603_6881214490_2.get()
        local_t2p_l3604_10eed67a87_3 = local_t2p_l3604_10eed67a87_3._value if not local_t2p_l3604_10eed67a87_3._state else local_t2p_l3604_10eed67a87_3.get()
        local_t2p_l3606_b4cf7dac01_5 = local_t2p_l3606_b4cf7dac01_5._value if not local_t2p_l3606_b4cf7dac01_5._state else local_t2p_l3606_b4cf7dac01_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987, unit_7ec2e00a4d29
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        _linked_fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987 = True
    try:
        value_7 = local_t2p_l3601_edaa1b7a5f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3602_9795715b15_1
        value_10 = local_t2p_l3606_b4cf7dac01_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3603_6881214490_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3604_10eed67a87_3
        value_15 = _Cell(value_14)
        value_16 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_27592____8d0eaae69f(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63 = False
def fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63(state, local_t2p_l3607_937cb7ac0a_0, local_t2p_l3608_f134c9349f_1, local_t2p_l3609_e91a0c825a_2, local_t2p_l3610_62dade459a_3, local_t2p_l3611_5ec9bcf85d_4, local_t2p_l3612_339e56eea8_5, local_t2p_l3613_08e2632442_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63"
    if not _by_value:
        local_t2p_l3608_f134c9349f_1 = local_t2p_l3608_f134c9349f_1._value if not local_t2p_l3608_f134c9349f_1._state else local_t2p_l3608_f134c9349f_1.get()
        local_t2p_l3612_339e56eea8_5 = local_t2p_l3612_339e56eea8_5._value if not local_t2p_l3612_339e56eea8_5._state else local_t2p_l3612_339e56eea8_5.get()
        local_t2p_l3613_08e2632442_6 = local_t2p_l3613_08e2632442_6._value if not local_t2p_l3613_08e2632442_6._state else local_t2p_l3613_08e2632442_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63 = True
    try:
        value_8 = local_t2p_l3613_08e2632442_6
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_8, True)
        local_t2p_l3614_5a9ae36de9_9 = value_9
        value_11 = local_t2p_l3614_5a9ae36de9_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "adjustments", True)
        local_t2p_l3615_762fe5fef4_12 = value_12
        value_14 = local_t2p_l3614_5a9ae36de9_9
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "behavior", True)
        local_t2p_l3616_30c472a6d6_15 = value_15
        value_17 = local_t2p_l3608_f134c9349f_1
        local_t2p_l3617_f52e1ae3e7_17 = value_17
        value_19 = "_intendedScrollOffset"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        local_t2p_l3618_becba5c361_20 = value_20
        value_22 = local_t2p_l3612_339e56eea8_5
        value_23 = local_t2p_l3615_762fe5fef4_12
        local_t2p_l3619_f4fffda9e6_23 = value_23
        value_25 = local_t2p_l3619_f4fffda9e6_23
        value_26 = value_25.tag
        value_27 = value_26 == 0
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l3619_f4fffda9e6_23
            value_30 = value_29.tag
            value_31 = value_30 == 1
            value_28 = value_31
        if value_28:
            value_33 = 0.0
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
            value_32 = value_34
        else:
            value_35 = local_t2p_l3619_f4fffda9e6_23
            value_32 = value_35
        value_36 = value_32
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_22, value_36, True)
        local_t2p_l3620_a5f518218e_37 = value_37
        value_39 = local_t2p_l3617_f52e1ae3e7_17
        value_40 = local_t2p_l3618_becba5c361_20
        value_41 = local_t2p_l3620_a5f518218e_37
        value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_39, value_40, value_41, True, True)
        value_43 = local_t2p_l3620_a5f518218e_37
        value_44 = value_43
        value_45 = value_44
        value_46 = local_t2p_l3608_f134c9349f_1
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "options", True)
        local_t2p_l3621_cd5771a34d_47 = value_47
        value_49 = local_t2p_l3621_cd5771a34d_47
        value_50 = "scrollToFn"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
        local_t2p_l3622_1d58e20d14_52 = value_52
        value_54 = local_t2p_l3621_cd5771a34d_47
        value_55 = local_t2p_l3622_1d58e20d14_52
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
        local_t2p_l3623_c5f71b5a63_56 = value_56
        value_58 = local_t2p_l3623_c5f71b5a63_56
        value_59 = local_t2p_l3621_cd5771a34d_47
        value_60 = local_t2p_l3622_1d58e20d14_52
        value_61 = local_t2p_l3612_339e56eea8_5
        value_62 = _Cell(value_61)
        value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3624_dab8221765_63 = value_63
        value_65 = local_t2p_l3624_dab8221765_63
        value_66 = local_t2p_l3616_30c472a6d6_15
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_65, "behavior", value_66, True)
        value_68 = local_t2p_l3624_dab8221765_63
        value_69 = local_t2p_l3615_762fe5fef4_12
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "adjustments", value_69, True)
        value_71 = local_t2p_l3624_dab8221765_63
        value_72 = value_71
        value_73 = _Cell(value_72)
        value_74 = local_t2p_l3608_f134c9349f_1
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_62, value_73, value_75], 3)
        local_t2p_l3625_c6a254cbc3_76 = _Cell(value_76)
        value_78 = local_t2p_l3625_c6a254cbc3_76
        value_79 = value_78
        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_79, True)
        value_81 = value_80
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_82
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0 = False
def fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0(state, local_t2p_l3632_317c808175_0, local_t2p_l3633_9c43504fba_1, local_t2p_l3634_6ed8cbc9bd_2, local_t2p_l3635_7c7cc2293b_3, local_t2p_l3636_373a0adb2b_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0"
    if not _by_value:
        local_t2p_l3633_9c43504fba_1 = local_t2p_l3633_9c43504fba_1._value if not local_t2p_l3633_9c43504fba_1._state else local_t2p_l3633_9c43504fba_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0 = True
    try:
        value_6 = local_t2p_l3633_9c43504fba_1
        local_t2p_l3637_d3a20ddc66_6 = value_6
        value_8 = "pendingMin"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l3638_05e46f4345_9 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3639_baeb7dc082_11 = value_11
        value_13 = local_t2p_l3637_d3a20ddc66_6
        value_14 = local_t2p_l3638_05e46f4345_9
        value_15 = local_t2p_l3639_baeb7dc082_11
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_13, value_14, value_15, True, True)
        value_17 = local_t2p_l3639_baeb7dc082_11
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l3633_9c43504fba_1
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "itemSizeCache", True)
        local_t2p_l3640_513d6ca7bb_21 = value_21
        value_23 = local_t2p_l3640_513d6ca7bb_21
        value_24 = "clear"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l3641_2218f13ef3_26 = value_26
        value_28 = local_t2p_l3640_513d6ca7bb_21
        value_29 = local_t2p_l3641_2218f13ef3_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l3642_382eb4bc2c_30 = value_30
        value_32 = local_t2p_l3642_382eb4bc2c_30
        value_33 = local_t2p_l3640_513d6ca7bb_21
        value_34 = local_t2p_l3641_2218f13ef3_26
        value_35 = _Vector([], 0)
        local_t2p_l3643_507f0858b8_35 = _Cell(value_35)
        value_37 = local_t2p_l3643_507f0858b8_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_38, True)
        value_40 = value_39
        value_41 = local_t2p_l3633_9c43504fba_1
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "laneAssignments", True)
        local_t2p_l3644_6c97c1463e_42 = value_42
        value_44 = local_t2p_l3644_6c97c1463e_42
        value_45 = "clear"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
        local_t2p_l3645_6f77e07672_47 = value_47
        value_49 = local_t2p_l3644_6c97c1463e_42
        value_50 = local_t2p_l3645_6f77e07672_47
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
        local_t2p_l3646_44624b2281_51 = value_51
        value_53 = local_t2p_l3646_44624b2281_51
        value_54 = local_t2p_l3644_6c97c1463e_42
        value_55 = local_t2p_l3645_6f77e07672_47
        value_56 = _Vector([], 0)
        local_t2p_l3647_1bed75e947_56 = _Cell(value_56)
        value_58 = local_t2p_l3647_1bed75e947_56
        value_59 = value_58
        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_59, True)
        value_61 = value_60
        value_62 = local_t2p_l3633_9c43504fba_1
        local_t2p_l3648_a174e131e7_62 = value_62
        value_64 = "itemSizeCacheVersion"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        local_t2p_l3649_ec9a710ef4_65 = value_65
        value_67 = local_t2p_l3648_a174e131e7_62
        value_68 = local_t2p_l3649_ec9a710ef4_65
        value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_67, value_68, True)
        value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_69, True)
        local_t2p_l3650_c51fcd0a87_70 = value_70
        value_72 = local_t2p_l3650_c51fcd0a87_70
        value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_72, 1.0, True)
        local_t2p_l3651_f4f1aec9b2_73 = value_73
        value_75 = local_t2p_l3648_a174e131e7_62
        value_76 = local_t2p_l3649_ec9a710ef4_65
        value_77 = local_t2p_l3651_f4f1aec9b2_73
        value_78 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_75, value_76, value_77, True, True)
        value_79 = local_t2p_l3650_c51fcd0a87_70
        value_80 = value_79
        value_81 = local_t2p_l3633_9c43504fba_1
        local_t2p_l3652_5680101a34_81 = value_81
        value_83 = local_t2p_l3652_5680101a34_81
        value_84 = "notify"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
        local_t2p_l3653_2b8f7e346e_86 = value_86
        value_88 = local_t2p_l3652_5680101a34_81
        value_89 = local_t2p_l3653_2b8f7e346e_86
        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
        local_t2p_l3654_2f1269a62e_90 = value_90
        value_92 = local_t2p_l3654_2f1269a62e_90
        value_93 = local_t2p_l3652_5680101a34_81
        value_94 = local_t2p_l3653_2b8f7e346e_86
        value_95 = False
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_97], 1)
        local_t2p_l3655_68ca2845a2_98 = _Cell(value_98)
        value_100 = local_t2p_l3655_68ca2845a2_98
        value_101 = value_100
        value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_101, True)
        value_103 = value_102
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_104
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32038____ca3f183bef = False
def fn_chunk_react_virtual_mjs_t2p_fn_32038____ca3f183bef(state, local_t2p_l3962_492dc2e43c_0, local_t2p_l3963_092daa4553_1, local_t2p_l3964_990294b1eb_2, local_t2p_l3965_c874aba7df_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32038____ca3f183bef"
    if not _by_value:
        local_t2p_l3962_492dc2e43c_0 = local_t2p_l3962_492dc2e43c_0._value if not local_t2p_l3962_492dc2e43c_0._state else local_t2p_l3962_492dc2e43c_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32038____ca3f183bef, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32038____ca3f183bef:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32038____ca3f183bef = True
    try:
        value_5 = local_t2p_l3962_492dc2e43c_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99 = False
def fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99(state, local_t2p_l3984_40f0d3ff2a_0, local_t2p_l3985_939d089c10_1, local_t2p_l3986_4c2f0f7598_2, local_t2p_l3987_2b3ccfb867_3, local_t2p_l3988_cbc3aed77e_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99"
    if not _by_value:
        local_t2p_l3984_40f0d3ff2a_0 = local_t2p_l3984_40f0d3ff2a_0._value if not local_t2p_l3984_40f0d3ff2a_0._state else local_t2p_l3984_40f0d3ff2a_0.get()
        local_t2p_l3985_939d089c10_1 = local_t2p_l3985_939d089c10_1._value if not local_t2p_l3985_939d089c10_1._state else local_t2p_l3985_939d089c10_1.get()
        local_t2p_l3986_4c2f0f7598_2 = local_t2p_l3986_4c2f0f7598_2._value if not local_t2p_l3986_4c2f0f7598_2._state else local_t2p_l3986_4c2f0f7598_2.get()
        local_t2p_l3988_cbc3aed77e_4 = local_t2p_l3988_cbc3aed77e_4._value if not local_t2p_l3988_cbc3aed77e_4._state else local_t2p_l3988_cbc3aed77e_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99 = True
    try:
        value_6 = local_t2p_l3984_40f0d3ff2a_0
        value_7 = local_t2p_l3988_cbc3aed77e_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3985_939d089c10_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3986_4c2f0f7598_2
        value_12 = _Cell(value_11)
        value_13 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32214____12d4df3bd3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_32214____12d4df3bd3(state, local_t2p_l4007_d9d2f253e9_0, local_t2p_l4008_046f2d74c6_1, local_t2p_l4009_cdf33ca5a2_2, local_t2p_l4010_b5252ddb4f_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32214____12d4df3bd3"
    if not _by_value:
        local_t2p_l4007_d9d2f253e9_0 = local_t2p_l4007_d9d2f253e9_0._value if not local_t2p_l4007_d9d2f253e9_0._state else local_t2p_l4007_d9d2f253e9_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32214____12d4df3bd3, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32214____12d4df3bd3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32214____12d4df3bd3 = True
    try:
        value_5 = local_t2p_l4007_d9d2f253e9_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_module_refer_17ae6009b1 = False
def fn_chunk_react_virtual_mjs_t2p_module_refer_17ae6009b1(state):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_refer_17ae6009b1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_module_refer_17ae6009b1, unit_ff6c52e2c129
    if not _linked_fn_chunk_react_virtual_mjs_t2p_module_refer_17ae6009b1:
        from harness._translated.units.apps.web.bootstrap import chunk_react_virtual_5c519111aa as unit_ff6c52e2c129
        _linked_fn_chunk_react_virtual_mjs_t2p_module_refer_17ae6009b1 = True
    _leaf_result = None
    value_1 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
