# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_setsE_650b981e32 = False
def fn_packages_client_store_lib_index_js_setsE_650b981e32(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_setsE_650b981e32"
    if not _by_value:
        local_t2p_l89_8ab40717a2_3 = local_t2p_l89_8ab40717a2_3._value if not local_t2p_l89_8ab40717a2_3._state else local_t2p_l89_8ab40717a2_3.get()
        local_t2p_l90_7eadb0def4_4 = local_t2p_l90_7eadb0def4_4._value if not local_t2p_l90_7eadb0def4_4._state else local_t2p_l90_7eadb0def4_4.get()
    global _linked_fn_packages_client_store_lib_index_js_setsE_650b981e32, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_setsE_650b981e32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_setsE_650b981e32 = True
    try:
        value_6 = local_t2p_l89_8ab40717a2_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "size", True)
        value_8 = local_t2p_l90_7eadb0def4_4
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "size", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = False
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            raise _Return(value_16)
        else:
            pass
        value_17 = local_t2p_l89_8ab40717a2_3
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_17, True)
        local_t2p_l91_73f9084c56_18 = value_18
        value_20 = local_t2p_l91_73f9084c56_18
        value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_20, 0.0, True)
        local_t2p_l92_887e886a3b_21 = value_21
        value_23 = None
        try:
            try:
                while True:
                    value_25 = local_t2p_l92_887e886a3b_21
                    value_26 = value_25 >= 0.0
                    value_27 = value_26
                    if not value_27:
                        break
                    try:
                        def value_28():
                            nonlocal local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, local_t2p_l92_887e886a3b_21
                            value_29 = local_t2p_l91_73f9084c56_18
                            value_30 = local_t2p_l92_887e886a3b_21
                            value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_29, value_30, True)
                            local_t2p_l93_bae8f70828_31 = value_31
                            value_33 = local_t2p_l90_7eadb0def4_4
                            local_t2p_l94_457d2acd90_33 = value_33
                            value_35 = local_t2p_l94_457d2acd90_33
                            value_36 = "has"
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
                            local_t2p_l95_83189293b8_38 = value_38
                            value_40 = local_t2p_l94_457d2acd90_33
                            value_41 = local_t2p_l95_83189293b8_38
                            value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
                            local_t2p_l96_15cb31a92e_42 = value_42
                            value_44 = local_t2p_l96_15cb31a92e_42
                            value_45 = local_t2p_l94_457d2acd90_33
                            value_46 = local_t2p_l95_83189293b8_38
                            value_47 = local_t2p_l93_bae8f70828_31
                            value_48 = _Cell(value_47)
                            value_49 = _Vector([value_48], 1)
                            local_t2p_l97_710aa6b62f_49 = _Cell(value_49)
                            value_51 = local_t2p_l97_710aa6b62f_49
                            value_52 = value_51
                            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_52, True)
                            value_54 = value_53
                            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
                            value_56 = not (value_55)
                            value_57 = value_56
                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
                            if value_59:
                                value_60 = False
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                                raise _Return(value_61)
                            else:
                                pass
                        value_28()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_62():
                            nonlocal local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, local_t2p_l92_887e886a3b_21
                            value_63 = local_t2p_l91_73f9084c56_18
                            value_64 = local_t2p_l92_887e886a3b_21
                            value_65 = value_64 + 1.0
                            value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_63, value_65, True)
                            local_t2p_l92_887e886a3b_21 = value_66
                        value_62()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_24:
                if value_24.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l98_fb80d8a83a_66 = _Cell(value_24.value)
                    value_68 = None
                    try:
                        try:
                            def value_70():
                                nonlocal local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, local_t2p_l92_887e886a3b_21
                                value_71 = local_t2p_l91_73f9084c56_18
                                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_71, True)
                            value_70()
                        except _Thrown as value_69:
                            if value_69.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l99_92f082e013_72 = _Cell(value_69.value)
                            else:
                                raise
                    except BaseException as value_69:
                        value_68 = value_69
                    if not isinstance(value_68, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_68):
                                pass
                        except BaseException as value_69:
                            value_68 = value_69
                    if value_68 is not None:
                        raise value_68
                    value_74 = local_t2p_l98_fb80d8a83a_66._value if not local_t2p_l98_fb80d8a83a_66._state else local_t2p_l98_fb80d8a83a_66.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_74, True)
                else:
                    raise
        except BaseException as value_24:
            value_23 = value_24
        if not isinstance(value_23, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_23):
                    value_75 = local_t2p_l91_73f9084c56_18
                    value_76 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_75, True)
            except BaseException as value_24:
                value_23 = value_24
        if value_23 is not None:
            raise value_23
        value_77 = True
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
        raise _Return(value_78)
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_79)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_e5946f0377 = False
def fn_packages_client_store_lib_index_js_t2p_m_e5946f0377(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_e5946f0377"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_e5946f0377, unit_42c03ace01dc
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_e5946f0377:
        from pcc_npm_zustand.units.esm import vanilla_70ac10de88 as unit_42c03ace01dc
        _linked_fn_packages_client_store_lib_index_js_t2p_m_e5946f0377 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7 = False
def fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3, local_t2p_l333_c4a0bbdee7_4, local_t2p_l334_b526001ead_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7"
    if not _by_value:
        local_t2p_l329_66e44cccec_0 = local_t2p_l329_66e44cccec_0._value if not local_t2p_l329_66e44cccec_0._state else local_t2p_l329_66e44cccec_0.get()
        local_t2p_l330_a7a556d2e6_1 = local_t2p_l330_a7a556d2e6_1._value if not local_t2p_l330_a7a556d2e6_1._state else local_t2p_l330_a7a556d2e6_1.get()
        local_t2p_l331_04a0b96ad3_2 = local_t2p_l331_04a0b96ad3_2._value if not local_t2p_l331_04a0b96ad3_2._state else local_t2p_l331_04a0b96ad3_2.get()
        local_t2p_l332_2e8e5cea2c_3 = local_t2p_l332_2e8e5cea2c_3._value if not local_t2p_l332_2e8e5cea2c_3._state else local_t2p_l332_2e8e5cea2c_3.get()
        local_t2p_l334_b526001ead_5 = local_t2p_l334_b526001ead_5._value if not local_t2p_l334_b526001ead_5._state else local_t2p_l334_b526001ead_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7, unit_839268397f24
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_6 as unit_839268397f24
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7 = True
    try:
        value_7 = local_t2p_l329_66e44cccec_0
        value_8 = local_t2p_l330_a7a556d2e6_1
        value_9 = local_t2p_l334_b526001ead_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l331_04a0b96ad3_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l332_2e8e5cea2c_3
        value_14 = _Cell(value_13)
        value_15 = unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_f_f854efb356(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_b05b857e67 = False
def fn_packages_client_store_lib_index_js_t2p_c_b05b857e67(state, local_t2p_l344_14dfc5db96_0, local_t2p_l345_3f7dd99a61_1, local_t2p_l346_6915abd1f2_2, local_t2p_l347_8684e3be51_3, local_t2p_l348_5ae7dcd2e8_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_b05b857e67"
    if not _by_value:
        local_t2p_l344_14dfc5db96_0 = local_t2p_l344_14dfc5db96_0._value if not local_t2p_l344_14dfc5db96_0._state else local_t2p_l344_14dfc5db96_0.get()
        local_t2p_l345_3f7dd99a61_1 = local_t2p_l345_3f7dd99a61_1._value if not local_t2p_l345_3f7dd99a61_1._state else local_t2p_l345_3f7dd99a61_1.get()
        local_t2p_l346_6915abd1f2_2 = local_t2p_l346_6915abd1f2_2._value if not local_t2p_l346_6915abd1f2_2._state else local_t2p_l346_6915abd1f2_2.get()
        local_t2p_l348_5ae7dcd2e8_4 = local_t2p_l348_5ae7dcd2e8_4._value if not local_t2p_l348_5ae7dcd2e8_4._state else local_t2p_l348_5ae7dcd2e8_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_b05b857e67, unit_51fda80c043a, unit_fef7d2b06412
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_b05b857e67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_2 as unit_fef7d2b06412
        _linked_fn_packages_client_store_lib_index_js_t2p_c_b05b857e67 = True
    try:
        value_6 = local_t2p_l344_14dfc5db96_0
        value_7 = local_t2p_l348_5ae7dcd2e8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l345_3f7dd99a61_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l346_6915abd1f2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l348_5ae7dcd2e8_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
