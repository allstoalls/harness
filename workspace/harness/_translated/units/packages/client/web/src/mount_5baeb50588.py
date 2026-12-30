# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c = False
def fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False):
    "Generated function: fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
    global _linked_fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c = True
    try:
        value_3 = local_t2p_l1_135d58562b_0
        value_4 = local_t2p_l2_2f5406a576_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_3, value_4, True)
        local_t2p_l3_4724bf89c3_5 = value_5
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l3_4724bf89c3_5
                value_10 = local_t2p_l2_2f5406a576_1
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_9, "@t2:async:840:852:parameterInput", value_11, True)
                value_13 = local_t2p_l3_4724bf89c3_5
                value_14 = local_t2p_l2_2f5406a576_1
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_13, "@t2:async:854:876:parameterInput", value_15, True)
                value_17 = local_t2p_l3_4724bf89c3_5
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_17, "ctx_840", "ctx", True, True)
                value_19 = local_t2p_l3_4724bf89c3_5
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_19, "container_854", "container", True, True)
                value_21 = local_t2p_l3_4724bf89c3_5
                def value_22():
                    def invoke(argument0):
                        return fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e(state, _Cell(argument0))
                    def clone():
                        return value_22()
                    return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e), (state, ))
                value_23 = value_22()
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_21, value_23, True)
                raise _Return(value_24)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l4_683efe3e44_24 = _Cell(value_8.value)
                    value_26 = local_t2p_l3_4724bf89c3_5
                    value_27 = local_t2p_l4_683efe3e44_24._value if not local_t2p_l4_683efe3e44_24._state else local_t2p_l4_683efe3e44_24.get()
                    value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_26, value_27, True)
                    value_29 = local_t2p_l3_4724bf89c3_5
                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_29, True)
                    raise _Return(value_30)
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_mount_ts_t2p_mod_53dd0b2600(state) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_mod_53dd0b2600"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_mount_ts_t2p_mod_d90a6c1787(state):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_mod_d90a6c1787"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_1 = _Cell(value_1)
        value_3 = local_t2p_l5_b0cb50bf84_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_mod_58e4fc7697 = False
def fn_packages_client_web_src_mount_ts_t2p_mod_58e4fc7697(state) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_mod_58e4fc7697"
    global _linked_fn_packages_client_web_src_mount_ts_t2p_mod_58e4fc7697, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_mod_58e4fc7697:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_mount_ts_t2p_mod_58e4fc7697 = True
    try:
        value_1 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29 = False
def fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29(state):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29"
    global _linked_fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29 = True
    try:
        value_1 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "mountClient", value_1, "mountClient_828", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l6_67104717c4_6 = _Cell(value_6)
        value_8 = local_t2p_l6_67104717c4_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_mount_ts_t2p_mod_ba5e97c4d7(state):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_mod_ba5e97c4d7"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_1 = _Cell(value_1)
        value_3 = local_t2p_l7_cf2c831fd4_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d = False
def fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d(state, local_t2p_l8_73d7c64049_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d = True
    try:
        value_2 = local_t2p_l8_73d7c64049_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c = False
def fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c(state, local_t2p_l9_48b1474cb7_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c = True
    try:
        value_2 = local_t2p_l9_48b1474cb7_0
        value_3 = local_t2p_l9_48b1474cb7_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_ffa263fa3d), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1 = False
def fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1(state, local_t2p_l10_bfb1783f2d_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1 = True
    try:
        value_2 = local_t2p_l10_bfb1783f2d_0
        value_3 = local_t2p_l10_bfb1783f2d_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "mounted_903", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l10_bfb1783f2d_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_37d382995c), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324 = False
def fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324(state, local_t2p_l11_3de17e38ad_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324 = True
    try:
        value_2 = local_t2p_l11_3de17e38ad_0
        value_3 = local_t2p_l11_3de17e38ad_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "mounted_903", value_4, True)
        value_6 = local_t2p_l11_3de17e38ad_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_94478cdae1), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_fn__7079817198 = False
def fn_packages_client_web_src_mount_ts_t2p_fn__7079817198(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_fn__7079817198"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_fn__7079817198, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_fn__7079817198:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_mount_ts_t2p_fn__7079817198 = True
    try:
        value_6 = local_t2p_l13_7c5e0b83ce_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "uiRenderer", True)
        local_t2p_l17_abcbcd630c_7 = value_7
        value_9 = local_t2p_l17_abcbcd630c_7
        value_10 = "mount"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l18_8601e4b9fd_12 = value_12
        value_14 = local_t2p_l17_abcbcd630c_7
        value_15 = local_t2p_l18_8601e4b9fd_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l19_4c1a73dcb3_16 = value_16
        value_18 = local_t2p_l19_4c1a73dcb3_16
        value_19 = local_t2p_l17_abcbcd630c_7
        value_20 = local_t2p_l18_8601e4b9fd_12
        value_21 = local_t2p_l12_ce5cecb714_0
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l20_414de710bd_24 = _Cell(value_24)
        value_26 = local_t2p_l20_414de710bd_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_27, True)
        value_29 = value_28
        return value_29
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_mount_ts_t2p_cal_ac3abf27eb(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, local_t2p_l26_3953cfda15_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_cal_ac3abf27eb"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
        local_t2p_l23_70c7383ef8_2 = local_t2p_l23_70c7383ef8_2._value if not local_t2p_l23_70c7383ef8_2._state else local_t2p_l23_70c7383ef8_2.get()
        local_t2p_l24_80c640f929_3 = local_t2p_l24_80c640f929_3._value if not local_t2p_l24_80c640f929_3._state else local_t2p_l24_80c640f929_3.get()
        local_t2p_l26_3953cfda15_5 = local_t2p_l26_3953cfda15_5._value if not local_t2p_l26_3953cfda15_5._state else local_t2p_l26_3953cfda15_5.get()
    try:
        value_7 = local_t2p_l21_5df930dc86_0
        value_8 = local_t2p_l22_ac72df1520_1
        value_9 = local_t2p_l26_3953cfda15_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l23_70c7383ef8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l24_80c640f929_3
        value_14 = _Cell(value_13)
        value_15 = fn_packages_client_web_src_mount_ts_t2p_fn__7079817198(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_fn__e6fc59c0af = False
def fn_packages_client_web_src_mount_ts_t2p_fn__e6fc59c0af(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_fn__e6fc59c0af"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l31_c45a39a612_4 = local_t2p_l31_c45a39a612_4._value if not local_t2p_l31_c45a39a612_4._state else local_t2p_l31_c45a39a612_4.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_fn__e6fc59c0af, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_fn__e6fc59c0af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_mount_ts_t2p_fn__e6fc59c0af = True
    try:
        value_6 = local_t2p_l31_c45a39a612_4
        local_t2p_l32_adacdc6612_6 = value_6
        value_8 = local_t2p_l32_adacdc6612_6
        value_9 = "effect"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l33_2273933e52_11 = value_11
        value_13 = local_t2p_l32_adacdc6612_6
        value_14 = local_t2p_l33_2273933e52_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l34_ff37ecc8ca_15 = value_15
        value_17 = local_t2p_l34_ff37ecc8ca_15
        value_18 = local_t2p_l32_adacdc6612_6
        value_19 = local_t2p_l33_2273933e52_11
        value_20 = local_t2p_l27_bbe1d21ecf_0
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l31_c45a39a612_4
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_packages_client_web_src_mount_ts_t2p_cal_ac3abf27eb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_24(value_26, value_29)
            return _Function(fn_packages_client_web_src_mount_ts_t2p_cal_ac3abf27eb, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_cal_ac3abf27eb), (state, capture0, capture1,))
        value_30 = value_24(value_21, value_23)
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = "web boot: application mount"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_32, value_35], 2)
        local_t2p_l35_b2aa569bbd_36 = _Cell(value_36)
        value_38 = local_t2p_l35_b2aa569bbd_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_39, True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614 = False
def fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l40_8779ef86a9_4 = local_t2p_l40_8779ef86a9_4._value if not local_t2p_l40_8779ef86a9_4._state else local_t2p_l40_8779ef86a9_4.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614 = True
    try:
        value_6 = local_t2p_l36_817f2a98e4_0
        value_7 = local_t2p_l40_8779ef86a9_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l37_91a9f6584d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l38_1ba6fabe56_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l40_8779ef86a9_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_packages_client_web_src_mount_ts_t2p_fn__e6fc59c0af(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5 = False
def fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5(state, local_t2p_l41_2e65edf862_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5 = True
    try:
        value_2 = local_t2p_l41_2e65edf862_0
        value_3 = local_t2p_l41_2e65edf862_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "ctx_840", True)
        local_t2p_l42_cf6373f4d7_4 = value_4
        value_6 = local_t2p_l42_cf6373f4d7_4
        value_7 = "inject"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l43_afdf41e8b9_9 = value_9
        value_11 = local_t2p_l42_cf6373f4d7_4
        value_12 = local_t2p_l43_afdf41e8b9_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l44_98e87f3811_13 = value_13
        value_15 = local_t2p_l44_98e87f3811_13
        value_16 = local_t2p_l42_cf6373f4d7_4
        value_17 = local_t2p_l43_afdf41e8b9_9
        value_18 = "uiRenderer"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l45_43479e4ff3_21 = _Cell(value_21)
        value_23 = local_t2p_l45_43479e4ff3_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l41_2e65edf862_0
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_27, "container_854", True)
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_cal_a350fc2614), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_33, True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_26, value_35], 2)
        local_t2p_l46_1d7e83e9bb_36 = _Cell(value_36)
        value_38 = local_t2p_l46_1d7e83e9bb_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_39, True)
        value_41 = value_40
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_41, True)
        value_43 = local_t2p_l41_2e65edf862_0
        def value_44():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324(state, _Cell(argument0))
            def clone():
                return value_44()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_6e3f337324), (state, ))
        value_45 = value_44()
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455 = False
def fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455(state, local_t2p_l47_e24738c294_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455 = True
    try:
        value_2 = local_t2p_l47_e24738c294_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "mounted_903", "mounted", False, True)
        value_4 = local_t2p_l47_e24738c294_0
        def value_5():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_6d787f4cb5), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb = False
def fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb(state, local_t2p_l48_6e13c3f6c3_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb = True
    try:
        value_2 = local_t2p_l48_6e13c3f6c3_0
        value_3 = local_t2p_l48_6e13c3f6c3_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "container_854", value_4, True)
        value_6 = local_t2p_l48_6e13c3f6c3_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_1b57a74455), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb = False
def fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb(state, local_t2p_l49_dfa465f779_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb = True
    try:
        value_2 = local_t2p_l49_dfa465f779_0
        value_3 = local_t2p_l49_dfa465f779_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:854:876:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l49_dfa465f779_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_73ea827bcb), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58 = False
def fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58(state, local_t2p_l50_a93244f920_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58 = True
    try:
        value_2 = local_t2p_l50_a93244f920_0
        value_3 = local_t2p_l50_a93244f920_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "ctx_840", value_4, True)
        value_6 = local_t2p_l50_a93244f920_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_3130b217bb), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e = False
def fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e(state, local_t2p_l51_495981ac44_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
    global _linked_fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_mount_ts_t2p_asy_9df85cbf9e = True
    try:
        value_2 = local_t2p_l51_495981ac44_0
        value_3 = local_t2p_l51_495981ac44_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:840:852:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l51_495981ac44_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_asy_b286fc5d58), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_mount_ts_t2p_mod_0aa49ade63(state):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_mod_0aa49ade63"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9 = False
def fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9(state):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9"
    global _linked_fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9, unit_232313f05355
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_packages_client_web_src_mount_ts_t2p_exp_c7306440e9 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_mountCl_4a7c09c08c), (state, ))
        value_2 = value_1()
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "packages_client_web_src_mount_ts:828", "mountClient", 2.0, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts__initia_7666a9e32e = False
def fn_packages_client_web_src_mount_ts__initia_7666a9e32e(state) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts__initia_7666a9e32e"
    global _linked_fn_packages_client_web_src_mount_ts__initia_7666a9e32e, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_mount_ts__initia_7666a9e32e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_mount_ts__initia_7666a9e32e = True
    try:
        value_1 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_mount_ts_t2p_mod_d90a6c1787(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_mod_d90a6c1787, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_mod_d90a6c1787), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_packages_client_web_src_mount_ts_t2p_mod_53dd0b2600(state)
            def clone():
                return value_4()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_mod_53dd0b2600, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_mod_53dd0b2600), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29(state)
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_mod_733e707c29), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_packages_client_web_src_mount_ts_t2p_mod_ba5e97c4d7(state)
            def clone():
                return value_10()
            return _Function(fn_packages_client_web_src_mount_ts_t2p_mod_ba5e97c4d7, invoke, clone, state._function_code(fn_packages_client_web_src_mount_ts_t2p_mod_ba5e97c4d7), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/mount.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_mount_ts_t2p_mod_3978921e51 = False
def fn_packages_client_web_src_mount_ts_t2p_mod_3978921e51(state):
    "Generated function: fn_packages_client_web_src_mount_ts_t2p_mod_3978921e51"
    global _linked_fn_packages_client_web_src_mount_ts_t2p_mod_3978921e51, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_mount_ts_t2p_mod_3978921e51:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_mount_ts_t2p_mod_3978921e51 = True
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

def fn_packages_client_web_src_mount_ts__initia_b464b48d8f(state) -> None:
    "Generated function: fn_packages_client_web_src_mount_ts__initia_b464b48d8f"
    try:
        value_1 = fn_packages_client_web_src_mount_ts__initia_7666a9e32e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
