# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659"
    if not _by_value:
        local_t2p_l87_b8501ed3b0_0 = local_t2p_l87_b8501ed3b0_0._value if not local_t2p_l87_b8501ed3b0_0._state else local_t2p_l87_b8501ed3b0_0.get()
        local_t2p_l88_53a4f681e3_1 = local_t2p_l88_53a4f681e3_1._value if not local_t2p_l88_53a4f681e3_1._state else local_t2p_l88_53a4f681e3_1.get()
        local_t2p_l90_7eadb0def4_3 = local_t2p_l90_7eadb0def4_3._value if not local_t2p_l90_7eadb0def4_3._state else local_t2p_l90_7eadb0def4_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659, unit_51fda80c043a, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659 = True
    try:
        value_5 = local_t2p_l88_53a4f681e3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l90_7eadb0def4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l87_b8501ed3b0_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l90_7eadb0def4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8"
    if not _by_value:
        local_t2p_l187_a8ac76b31e_0 = local_t2p_l187_a8ac76b31e_0._value if not local_t2p_l187_a8ac76b31e_0._state else local_t2p_l187_a8ac76b31e_0.get()
        local_t2p_l188_42f5e9db0d_1 = local_t2p_l188_42f5e9db0d_1._value if not local_t2p_l188_42f5e9db0d_1._state else local_t2p_l188_42f5e9db0d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8, unit_015e0cf98f5c, unit_11f35dc89608, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8 = True
    try:
        value_3 = local_t2p_l188_42f5e9db0d_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l188_42f5e9db0d_1
            value_7 = local_t2p_l187_a8ac76b31e_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l188_42f5e9db0d_1
            value_15 = local_t2p_l187_a8ac76b31e_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d"
    if not _by_value:
        local_t2p_l304_f7bf752b09_0 = local_t2p_l304_f7bf752b09_0._value if not local_t2p_l304_f7bf752b09_0._state else local_t2p_l304_f7bf752b09_0.get()
        local_t2p_l305_b60955803d_1 = local_t2p_l305_b60955803d_1._value if not local_t2p_l305_b60955803d_1._state else local_t2p_l305_b60955803d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d, unit_1aaeea0ca1e1, unit_5f1acd6a945c, unit_73e301235121, unit_a28d0c353178, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d = True
    try:
        value_3 = local_t2p_l305_b60955803d_1
        value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "EntryValidationError", "EntryValidationError", True)
        value_6 = local_t2p_l305_b60955803d_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "issues_5607", True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l306_e215249c92_9 = _Cell(value_9)
        value_11 = local_t2p_l306_e215249c92_9
        value_12 = value_11
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_13, True)
        value_15 = local_t2p_l305_b60955803d_1
        value_16 = local_t2p_l304_f7bf752b09_0
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc(state, capture0, _Cell(argument1))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc), (state, capture0,))
        value_21 = value_18(value_17)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041"
    if not _by_value:
        local_t2p_l309_1a90556cb8_0 = local_t2p_l309_1a90556cb8_0._value if not local_t2p_l309_1a90556cb8_0._state else local_t2p_l309_1a90556cb8_0.get()
        local_t2p_l310_3975a271aa_1 = local_t2p_l310_3975a271aa_1._value if not local_t2p_l310_3975a271aa_1._state else local_t2p_l310_3975a271aa_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041, unit_a28d0c353178, unit_a3f5c78ce292, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041 = True
    try:
        value_3 = local_t2p_l310_3975a271aa_1
        value_4 = local_t2p_l310_3975a271aa_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "issues_5607", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "length", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l310_3975a271aa_1
        value_9 = local_t2p_l309_1a90556cb8_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab"
    if not _by_value:
        local_t2p_l316_152145f1e3_0 = local_t2p_l316_152145f1e3_0._value if not local_t2p_l316_152145f1e3_0._state else local_t2p_l316_152145f1e3_0.get()
        local_t2p_l317_421895d534_1 = local_t2p_l317_421895d534_1._value if not local_t2p_l317_421895d534_1._state else local_t2p_l317_421895d534_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab = True
    try:
        value_3 = local_t2p_l317_421895d534_1
        value_4 = local_t2p_l317_421895d534_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "group_5563", value_5, True)
        value_7 = local_t2p_l317_421895d534_1
        value_8 = local_t2p_l316_152145f1e3_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32(state, local_t2p_l408_0278637f05_0, local_t2p_l409_9f61996219_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32"
    if not _by_value:
        local_t2p_l408_0278637f05_0 = local_t2p_l408_0278637f05_0._value if not local_t2p_l408_0278637f05_0._state else local_t2p_l408_0278637f05_0.get()
        local_t2p_l409_9f61996219_1 = local_t2p_l409_9f61996219_1._value if not local_t2p_l409_9f61996219_1._state else local_t2p_l409_9f61996219_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32, unit_3839177a7474, unit_a28d0c353178, unit_a3f5c78ce292, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32 = True
    try:
        value_3 = local_t2p_l409_9f61996219_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l409_9f61996219_1
            value_7 = local_t2p_l408_0278637f05_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l409_9f61996219_1
            value_15 = local_t2p_l408_0278637f05_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46(state, local_t2p_l410_988862de5b_0, local_t2p_l411_d1da75cbbd_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46"
    if not _by_value:
        local_t2p_l410_988862de5b_0 = local_t2p_l410_988862de5b_0._value if not local_t2p_l410_988862de5b_0._state else local_t2p_l410_988862de5b_0.get()
        local_t2p_l411_d1da75cbbd_1 = local_t2p_l411_d1da75cbbd_1._value if not local_t2p_l411_d1da75cbbd_1._state else local_t2p_l411_d1da75cbbd_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46 = True
    try:
        value_3 = local_t2p_l411_d1da75cbbd_1
        value_4 = local_t2p_l411_d1da75cbbd_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_6397", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "parent", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "tree", True)
        value_8 = local_t2p_l411_d1da75cbbd_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "source_6432", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "tree", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_14, True)
        value_16 = local_t2p_l411_d1da75cbbd_1
        value_17 = local_t2p_l410_988862de5b_0
        value_18 = _Cell(value_17)
        def value_19(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32(state, capture0, _Cell(argument1))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                return value_19(value_21)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32), (state, capture0,))
        value_22 = value_19(value_18)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4(state, local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4"
    if not _by_value:
        local_t2p_l456_b9221b7e47_0 = local_t2p_l456_b9221b7e47_0._value if not local_t2p_l456_b9221b7e47_0._state else local_t2p_l456_b9221b7e47_0.get()
        local_t2p_l457_5c93c63624_1 = local_t2p_l457_5c93c63624_1._value if not local_t2p_l457_5c93c63624_1._state else local_t2p_l457_5c93c63624_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4 = True
    try:
        value_3 = local_t2p_l457_5c93c63624_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "target_6693", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "data", True)
        local_t2p_l458_738c2d6f83_5 = value_5
        value_7 = local_t2p_l458_738c2d6f83_5
        value_8 = "splice"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l459_f025a8fe43_10 = value_10
        value_12 = local_t2p_l458_738c2d6f83_5
        value_13 = local_t2p_l459_f025a8fe43_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l460_9b507ad7c4_14 = value_14
        value_16 = local_t2p_l460_9b507ad7c4_14
        value_17 = local_t2p_l458_738c2d6f83_5
        value_18 = local_t2p_l459_f025a8fe43_10
        value_19 = local_t2p_l457_5c93c63624_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "position_6366", True)
        local_t2p_l461_2459c399db_20 = value_20
        value_22 = local_t2p_l461_2459c399db_20
        value_23 = value_22.tag
        value_24 = value_23 == 0
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l461_2459c399db_20
            value_27 = value_26.tag
            value_28 = value_27 == 1
            value_25 = value_28
        if value_25:
            value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Infinity", True, True)
            value_29 = value_30
        else:
            value_31 = local_t2p_l461_2459c399db_20
            value_29 = value_31
        value_32 = value_29
        value_33 = _Cell(value_32)
        value_34 = 0.0
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l457_5c93c63624_1
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, "entry_6397", True)
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "options", True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_33, value_36, value_40], 3)
        local_t2p_l462_8dbc4a143e_41 = _Cell(value_41)
        value_43 = local_t2p_l462_8dbc4a143e_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_44, True)
        value_46 = value_45
        value_47 = local_t2p_l457_5c93c63624_1
        value_48 = local_t2p_l456_b9221b7e47_0
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke(argument1):
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249(state, capture0, _Cell(argument1))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                return value_50(value_52)
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249), (state, capture0,))
        value_53 = value_50(value_49)
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_53, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29(state, local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29"
    if not _by_value:
        local_t2p_l478_ae37251f97_0 = local_t2p_l478_ae37251f97_0._value if not local_t2p_l478_ae37251f97_0._state else local_t2p_l478_ae37251f97_0.get()
        local_t2p_l479_05409d6a8c_1 = local_t2p_l479_05409d6a8c_1._value if not local_t2p_l479_05409d6a8c_1._state else local_t2p_l479_05409d6a8c_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29 = True
    try:
        value_3 = local_t2p_l479_05409d6a8c_1
        value_4 = local_t2p_l479_05409d6a8c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "id_6850", value_5, True)
        value_7 = local_t2p_l479_05409d6a8c_1
        value_8 = local_t2p_l478_ae37251f97_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba(state, local_t2p_l480_3616a0eccc_0, local_t2p_l481_b96326ab50_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba"
    if not _by_value:
        local_t2p_l480_3616a0eccc_0 = local_t2p_l480_3616a0eccc_0._value if not local_t2p_l480_3616a0eccc_0._state else local_t2p_l480_3616a0eccc_0.get()
        local_t2p_l481_b96326ab50_1 = local_t2p_l481_b96326ab50_1._value if not local_t2p_l481_b96326ab50_1._state else local_t2p_l481_b96326ab50_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba = True
    try:
        value_3 = local_t2p_l481_b96326ab50_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_4, True)
        local_t2p_l482_951451dd01_5 = value_5
        value_7 = local_t2p_l481_b96326ab50_1
        value_8 = local_t2p_l482_951451dd01_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_7, "@t2:async:6848:6854:excludedKeys", value_8, True)
        value_10 = local_t2p_l481_b96326ab50_1
        value_11 = local_t2p_l481_b96326ab50_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "@t2:async:6848:6854:objectPattern", True)
        value_13 = local_t2p_l482_951451dd01_5
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_14, True)
        value_16 = local_t2p_l481_b96326ab50_1
        value_17 = local_t2p_l480_3616a0eccc_0
        value_18 = _Cell(value_17)
        def value_19(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29(state, capture0, _Cell(argument1))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                return value_19(value_21)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29), (state, capture0,))
        value_22 = value_19(value_18)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268(state, local_t2p_l493_fa8f39ed4f_0, local_t2p_l494_ab787e6efb_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268"
    if not _by_value:
        local_t2p_l493_fa8f39ed4f_0 = local_t2p_l493_fa8f39ed4f_0._value if not local_t2p_l493_fa8f39ed4f_0._state else local_t2p_l493_fa8f39ed4f_0.get()
        local_t2p_l494_ab787e6efb_1 = local_t2p_l494_ab787e6efb_1._value if not local_t2p_l494_ab787e6efb_1._state else local_t2p_l494_ab787e6efb_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268 = True
    try:
        value_3 = local_t2p_l494_ab787e6efb_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "member_6815", "member", False, True)
        value_5 = local_t2p_l494_ab787e6efb_1
        value_6 = local_t2p_l493_fa8f39ed4f_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b(state, local_t2p_l523_dc52ff6926_0, local_t2p_l524_fe15ee999e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b"
    if not _by_value:
        local_t2p_l524_fe15ee999e_1 = local_t2p_l524_fe15ee999e_1._value if not local_t2p_l524_fe15ee999e_1._state else local_t2p_l524_fe15ee999e_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b = True
    try:
        value_3 = local_t2p_l524_fe15ee999e_1
        value_4 = local_t2p_l524_fe15ee999e_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb(state, local_t2p_l525_a3d70e171d_0, local_t2p_l526_573d1a5220_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb"
    if not _by_value:
        local_t2p_l525_a3d70e171d_0 = local_t2p_l525_a3d70e171d_0._value if not local_t2p_l525_a3d70e171d_0._state else local_t2p_l525_a3d70e171d_0.get()
        local_t2p_l526_573d1a5220_1 = local_t2p_l526_573d1a5220_1._value if not local_t2p_l526_573d1a5220_1._state else local_t2p_l526_573d1a5220_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb, unit_5f1acd6a945c, unit_73e301235121, unit_a28d0c353178, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb = True
    try:
        value_3 = local_t2p_l526_573d1a5220_1
        value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "EntryValidationError", "EntryValidationError", True)
        value_6 = local_t2p_l526_573d1a5220_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "issues_6504", True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l527_e0c5459c24_9 = _Cell(value_9)
        value_11 = local_t2p_l527_e0c5459c24_9
        value_12 = value_11
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_13, True)
        value_15 = local_t2p_l526_573d1a5220_1
        value_16 = local_t2p_l525_a3d70e171d_0
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b(state, capture0, _Cell(argument1))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b), (state, capture0,))
        value_21 = value_18(value_17)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952(state, local_t2p_l748_c69dc87999_0, local_t2p_l749_43b5bcfde9_1, local_t2p_l750_a99328a5cb_2, local_t2p_l751_0ff01b33b6_3, local_t2p_l752_f592c34038_4, local_t2p_l753_373fe7cb50_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952"
    if not _by_value:
        local_t2p_l748_c69dc87999_0 = local_t2p_l748_c69dc87999_0._value if not local_t2p_l748_c69dc87999_0._state else local_t2p_l748_c69dc87999_0.get()
        local_t2p_l749_43b5bcfde9_1 = local_t2p_l749_43b5bcfde9_1._value if not local_t2p_l749_43b5bcfde9_1._state else local_t2p_l749_43b5bcfde9_1.get()
        local_t2p_l750_a99328a5cb_2 = local_t2p_l750_a99328a5cb_2._value if not local_t2p_l750_a99328a5cb_2._state else local_t2p_l750_a99328a5cb_2.get()
        local_t2p_l751_0ff01b33b6_3 = local_t2p_l751_0ff01b33b6_3._value if not local_t2p_l751_0ff01b33b6_3._state else local_t2p_l751_0ff01b33b6_3.get()
        local_t2p_l752_f592c34038_4 = local_t2p_l752_f592c34038_4._value if not local_t2p_l752_f592c34038_4._state else local_t2p_l752_f592c34038_4.get()
        local_t2p_l753_373fe7cb50_5 = local_t2p_l753_373fe7cb50_5._value if not local_t2p_l753_373fe7cb50_5._state else local_t2p_l753_373fe7cb50_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952 = True
    try:
        value_7 = local_t2p_l753_373fe7cb50_5
        value_8 = local_t2p_l748_c69dc87999_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l749_43b5bcfde9_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l750_a99328a5cb_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l751_0ff01b33b6_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l752_f592c34038_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                value_28 = capture4._value if not capture4._state else capture4.get()
                value_29 = _Cell(value_28)
                return value_18(value_21, value_23, value_25, value_27, value_29)
            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff(state, local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1, local_t2p_l780_fbfd6948bc_2, local_t2p_l781_c47e86511d_3, local_t2p_l782_9fb05ece17_4, local_t2p_l783_2669cbf378_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff"
    if not _by_value:
        local_t2p_l778_53aa33fb10_0 = local_t2p_l778_53aa33fb10_0._value if not local_t2p_l778_53aa33fb10_0._state else local_t2p_l778_53aa33fb10_0.get()
        local_t2p_l779_c8c1da2317_1 = local_t2p_l779_c8c1da2317_1._value if not local_t2p_l779_c8c1da2317_1._state else local_t2p_l779_c8c1da2317_1.get()
        local_t2p_l780_fbfd6948bc_2 = local_t2p_l780_fbfd6948bc_2._value if not local_t2p_l780_fbfd6948bc_2._state else local_t2p_l780_fbfd6948bc_2.get()
        local_t2p_l781_c47e86511d_3 = local_t2p_l781_c47e86511d_3._value if not local_t2p_l781_c47e86511d_3._state else local_t2p_l781_c47e86511d_3.get()
        local_t2p_l782_9fb05ece17_4 = local_t2p_l782_9fb05ece17_4._value if not local_t2p_l782_9fb05ece17_4._state else local_t2p_l782_9fb05ece17_4.get()
        local_t2p_l783_2669cbf378_5 = local_t2p_l783_2669cbf378_5._value if not local_t2p_l783_2669cbf378_5._state else local_t2p_l783_2669cbf378_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff, unit_3e7029cebb62, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff = True
    try:
        value_7 = local_t2p_l783_2669cbf378_5
        value_8 = local_t2p_l783_2669cbf378_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, "resolve_9476", value_9, True)
        value_11 = local_t2p_l783_2669cbf378_5
        value_12 = local_t2p_l778_53aa33fb10_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l779_c8c1da2317_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l780_fbfd6948bc_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l781_c47e86511d_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l782_9fb05ece17_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                return value_22(value_25, value_27, value_29, value_31, value_33)
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034(state, local_t2p_l819_ac1b72ef0e_0, local_t2p_l820_155c17c366_1, local_t2p_l821_1fd1a58e33_2, local_t2p_l822_2e65f76d5d_3, local_t2p_l823_f61a35aebc_4, local_t2p_l824_24222d541b_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034"
    if not _by_value:
        local_t2p_l819_ac1b72ef0e_0 = local_t2p_l819_ac1b72ef0e_0._value if not local_t2p_l819_ac1b72ef0e_0._state else local_t2p_l819_ac1b72ef0e_0.get()
        local_t2p_l820_155c17c366_1 = local_t2p_l820_155c17c366_1._value if not local_t2p_l820_155c17c366_1._state else local_t2p_l820_155c17c366_1.get()
        local_t2p_l821_1fd1a58e33_2 = local_t2p_l821_1fd1a58e33_2._value if not local_t2p_l821_1fd1a58e33_2._state else local_t2p_l821_1fd1a58e33_2.get()
        local_t2p_l822_2e65f76d5d_3 = local_t2p_l822_2e65f76d5d_3._value if not local_t2p_l822_2e65f76d5d_3._state else local_t2p_l822_2e65f76d5d_3.get()
        local_t2p_l823_f61a35aebc_4 = local_t2p_l823_f61a35aebc_4._value if not local_t2p_l823_f61a35aebc_4._state else local_t2p_l823_f61a35aebc_4.get()
        local_t2p_l824_24222d541b_5 = local_t2p_l824_24222d541b_5._value if not local_t2p_l824_24222d541b_5._state else local_t2p_l824_24222d541b_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034, unit_0562ff66fac8, unit_940be905919c, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034 = True
    try:
        value_7 = local_t2p_l824_24222d541b_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = local_t2p_l824_24222d541b_5
            value_11 = local_t2p_l819_ac1b72ef0e_0
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l820_155c17c366_1
            value_14 = _Cell(value_13)
            value_15 = local_t2p_l821_1fd1a58e33_2
            value_16 = _Cell(value_15)
            value_17 = local_t2p_l822_2e65f76d5d_3
            value_18 = _Cell(value_17)
            value_19 = local_t2p_l823_f61a35aebc_4
            value_20 = _Cell(value_19)
            def value_21(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5):
                    return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                def clone():
                    value_22 = capture0._value if not capture0._state else capture0.get()
                    value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                    value_24 = _Cell(value_23)
                    value_25 = capture1._value if not capture1._state else capture1.get()
                    value_26 = _Cell(value_25)
                    value_27 = capture2._value if not capture2._state else capture2.get()
                    value_28 = _Cell(value_27)
                    value_29 = capture3._value if not capture3._state else capture3.get()
                    value_30 = _Cell(value_29)
                    value_31 = capture4._value if not capture4._state else capture4.get()
                    value_32 = _Cell(value_31)
                    return value_21(value_24, value_26, value_28, value_30, value_32)
                return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053), (state, capture0, capture1, capture2, capture3, capture4,))
            value_33 = value_21(value_12, value_14, value_16, value_18, value_20)
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_33, True)
        else:
            value_35 = local_t2p_l824_24222d541b_5
            value_36 = local_t2p_l819_ac1b72ef0e_0
            value_37 = _Cell(value_36)
            value_38 = local_t2p_l820_155c17c366_1
            value_39 = _Cell(value_38)
            value_40 = local_t2p_l821_1fd1a58e33_2
            value_41 = _Cell(value_40)
            value_42 = local_t2p_l822_2e65f76d5d_3
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l823_f61a35aebc_4
            value_45 = _Cell(value_44)
            def value_46(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5):
                    return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                def clone():
                    value_47 = capture0._value if not capture0._state else capture0.get()
                    value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                    value_49 = _Cell(value_48)
                    value_50 = capture1._value if not capture1._state else capture1.get()
                    value_51 = _Cell(value_50)
                    value_52 = capture2._value if not capture2._state else capture2.get()
                    value_53 = _Cell(value_52)
                    value_54 = capture3._value if not capture3._state else capture3.get()
                    value_55 = _Cell(value_54)
                    value_56 = capture4._value if not capture4._state else capture4.get()
                    value_57 = _Cell(value_56)
                    return value_46(value_49, value_51, value_53, value_55, value_57)
                return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf), (state, capture0, capture1, capture2, capture3, capture4,))
            value_58 = value_46(value_37, value_39, value_41, value_43, value_45)
            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_58, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3, local_t2p_l857_d26d744a14_4, local_t2p_l858_b94bc366e1_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822"
    if not _by_value:
        local_t2p_l853_a16b08583d_0 = local_t2p_l853_a16b08583d_0._value if not local_t2p_l853_a16b08583d_0._state else local_t2p_l853_a16b08583d_0.get()
        local_t2p_l854_15d1a88b43_1 = local_t2p_l854_15d1a88b43_1._value if not local_t2p_l854_15d1a88b43_1._state else local_t2p_l854_15d1a88b43_1.get()
        local_t2p_l855_9448e4b991_2 = local_t2p_l855_9448e4b991_2._value if not local_t2p_l855_9448e4b991_2._state else local_t2p_l855_9448e4b991_2.get()
        local_t2p_l856_5b0935ece8_3 = local_t2p_l856_5b0935ece8_3._value if not local_t2p_l856_5b0935ece8_3._state else local_t2p_l856_5b0935ece8_3.get()
        local_t2p_l857_d26d744a14_4 = local_t2p_l857_d26d744a14_4._value if not local_t2p_l857_d26d744a14_4._state else local_t2p_l857_d26d744a14_4.get()
        local_t2p_l858_b94bc366e1_5 = local_t2p_l858_b94bc366e1_5._value if not local_t2p_l858_b94bc366e1_5._state else local_t2p_l858_b94bc366e1_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822 = True
    try:
        value_7 = local_t2p_l858_b94bc366e1_5
        value_8 = local_t2p_l858_b94bc366e1_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "@t2:async:9022:9026:parameterInput", True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_9, True)
        value_11 = local_t2p_l858_b94bc366e1_5
        value_12 = local_t2p_l853_a16b08583d_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l854_15d1a88b43_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l855_9448e4b991_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l856_5b0935ece8_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l857_d26d744a14_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                return value_22(value_25, value_27, value_29, value_31, value_33)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda(state, local_t2p_l868_2819ecb2dc_0, local_t2p_l869_068c6b426f_1, local_t2p_l870_1c97df3b8c_2, local_t2p_l871_93477ab4a2_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda"
    if not _by_value:
        local_t2p_l868_2819ecb2dc_0 = local_t2p_l868_2819ecb2dc_0._value if not local_t2p_l868_2819ecb2dc_0._state else local_t2p_l868_2819ecb2dc_0.get()
        local_t2p_l869_068c6b426f_1 = local_t2p_l869_068c6b426f_1._value if not local_t2p_l869_068c6b426f_1._state else local_t2p_l869_068c6b426f_1.get()
        local_t2p_l871_93477ab4a2_3 = local_t2p_l871_93477ab4a2_3._value if not local_t2p_l871_93477ab4a2_3._state else local_t2p_l871_93477ab4a2_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda, unit_51fda80c043a, unit_940be905919c
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda = True
    try:
        value_5 = local_t2p_l869_068c6b426f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l871_93477ab4a2_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l868_2819ecb2dc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l871_93477ab4a2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_940be905919c.fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc(state, local_t2p_l919_656cf0cafa_0, local_t2p_l920_69fd72e8f7_1, local_t2p_l921_7b8cf40a5a_2, local_t2p_l922_ec6882db8b_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc"
    if not _by_value:
        local_t2p_l919_656cf0cafa_0 = local_t2p_l919_656cf0cafa_0._value if not local_t2p_l919_656cf0cafa_0._state else local_t2p_l919_656cf0cafa_0.get()
        local_t2p_l920_69fd72e8f7_1 = local_t2p_l920_69fd72e8f7_1._value if not local_t2p_l920_69fd72e8f7_1._state else local_t2p_l920_69fd72e8f7_1.get()
        local_t2p_l922_ec6882db8b_3 = local_t2p_l922_ec6882db8b_3._value if not local_t2p_l922_ec6882db8b_3._state else local_t2p_l922_ec6882db8b_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc, unit_02e8c38ac988, unit_285ef597c7ac, unit_3d0c4d3b503e, unit_4ff413ae5149, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parent", True, True)
        local_t2p_l923_8eaca52f49_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unresolved", True, True)
        local_t2p_l924_90476d8159_7 = value_7
        value_9 = local_t2p_l921_7b8cf40a5a_2._value if not local_t2p_l921_7b8cf40a5a_2._state else local_t2p_l921_7b8cf40a5a_2.get()
        local_t2p_l925_62f5dd8f2e_9 = value_9
        value_11 = local_t2p_l925_62f5dd8f2e_9
        value_12 = "startsWith"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l926_b296909323_14 = value_14
        value_16 = local_t2p_l925_62f5dd8f2e_9
        value_17 = local_t2p_l926_b296909323_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l927_7bd715d3ff_18 = value_18
        value_20 = local_t2p_l927_7bd715d3ff_18
        value_21 = local_t2p_l925_62f5dd8f2e_9
        value_22 = local_t2p_l926_b296909323_14
        value_23 = "cordis:"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l928_9ea648a8e3_26 = _Cell(value_26)
        value_28 = local_t2p_l928_9ea648a8e3_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_29, True)
        value_31 = value_30
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_33 = local_t2p_l920_69fd72e8f7_1
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "ctx", True)
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "loader", True)
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "builtins", True)
            value_37 = local_t2p_l921_7b8cf40a5a_2._value if not local_t2p_l921_7b8cf40a5a_2._state else local_t2p_l921_7b8cf40a5a_2.get()
            local_t2p_l929_04d031ed53_37 = value_37
            value_39 = local_t2p_l929_04d031ed53_37
            value_40 = "slice"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
            local_t2p_l930_8fc8a77fd2_42 = value_42
            value_44 = local_t2p_l929_04d031ed53_37
            value_45 = local_t2p_l930_8fc8a77fd2_42
            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
            local_t2p_l931_ee078de018_46 = value_46
            value_48 = local_t2p_l931_ee078de018_46
            value_49 = local_t2p_l929_04d031ed53_37
            value_50 = local_t2p_l930_8fc8a77fd2_42
            value_51 = 7.0
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
            value_53 = _Cell(value_52)
            value_54 = _Vector([value_53], 1)
            local_t2p_l932_91bedf4b7a_54 = _Cell(value_54)
            value_56 = local_t2p_l932_91bedf4b7a_54
            value_57 = value_56
            value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_57, True)
            value_59 = value_58
            value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_36, value_59, True)
            return value_60
        else:
            pass
        value_61 = "browser"
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        value_63 = "win32"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_64, True)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
        local_t2p_l933_33669da8e1_67 = value_67
        value_69 = local_t2p_l933_33669da8e1_67
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
        if value_70:
            value_72 = state.global_vendor_loader_src_config_tree_ts_driveLe_7b0bf06918
            value_72 = value_72._value if not value_72._state else value_72.get()
            value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "driveLetter", True)
            local_t2p_l934_aad8be63d6_73 = value_73
            value_75 = local_t2p_l934_aad8be63d6_73
            value_76 = "test"
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
            value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_75, value_77, True)
            local_t2p_l935_a115a2bb49_78 = value_78
            value_80 = local_t2p_l934_aad8be63d6_73
            value_81 = local_t2p_l935_a115a2bb49_78
            value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_80, value_81, True)
            local_t2p_l936_06c9f58fca_82 = value_82
            value_84 = local_t2p_l936_06c9f58fca_82
            value_85 = local_t2p_l934_aad8be63d6_73
            value_86 = local_t2p_l935_a115a2bb49_78
            value_87 = local_t2p_l921_7b8cf40a5a_2._value if not local_t2p_l921_7b8cf40a5a_2._state else local_t2p_l921_7b8cf40a5a_2.get()
            value_88 = _Cell(value_87)
            value_89 = _Vector([value_88], 1)
            local_t2p_l937_05a72c8605_89 = _Cell(value_89)
            value_91 = local_t2p_l937_05a72c8605_89
            value_92 = value_91
            value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_84, value_85, value_86, value_92, True)
            value_94 = value_93
            value_71 = value_94
        else:
            value_95 = local_t2p_l933_33669da8e1_67
            value_71 = value_95
        value_96 = value_71
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_96, True)
        if value_97:
            value_98 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
            value_98 = value_98._value if not value_98._state else value_98.get()
            value_99 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_98, "default", "url", True)
            local_t2p_l938_4acf75f896_99 = value_99
            value_101 = local_t2p_l938_4acf75f896_99
            value_102 = "pathToFileURL"
            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_101, value_103, True)
            local_t2p_l939_cbe7f05893_104 = value_104
            value_106 = local_t2p_l938_4acf75f896_99
            value_107 = local_t2p_l939_cbe7f05893_104
            value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_106, value_107, True)
            local_t2p_l940_d44095e315_108 = value_108
            value_110 = local_t2p_l940_d44095e315_108
            value_111 = local_t2p_l938_4acf75f896_99
            value_112 = local_t2p_l939_cbe7f05893_104
            value_113 = local_t2p_l921_7b8cf40a5a_2._value if not local_t2p_l921_7b8cf40a5a_2._state else local_t2p_l921_7b8cf40a5a_2.get()
            value_114 = _Cell(value_113)
            value_115 = _Vector([value_114], 1)
            local_t2p_l941_c4eb588b19_115 = _Cell(value_115)
            value_117 = local_t2p_l941_c4eb588b19_115
            value_118 = value_117
            value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_110, value_111, value_112, value_118, True)
            value_120 = value_119
            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_120, "href", True)
            local_t2p_l942_ac09700e8a_121 = value_121
            value_123 = local_t2p_l942_ac09700e8a_121
            local_t2p_l921_7b8cf40a5a_2._value = value_123
            local_t2p_l921_7b8cf40a5a_2._state = 0
            value_124 = local_t2p_l942_ac09700e8a_121
            value_125 = value_124
            value_126 = value_125
        else:
            pass
        value_127 = local_t2p_l923_8eaca52f49_5
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_127, value_128, True)
        value_130 = local_t2p_l924_90476d8159_7
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_130, value_131, True)
        value_133 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_133 = value_133._value if not value_133._state else value_133.get()
        value_134 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_133, "composeError", "composeError", True)
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_136 = local_t2p_l920_69fd72e8f7_1
        value_137 = _Cell(value_136)
        value_138 = local_t2p_l921_7b8cf40a5a_2
        value_139 = _Cell(value_138)
        value_140 = local_t2p_l923_8eaca52f49_5
        value_141 = _Cell(value_140)
        value_142 = local_t2p_l924_90476d8159_7
        value_143 = _Cell(value_142)
        value_144 = local_t2p_l919_656cf0cafa_0
        value_145 = _Cell(value_144)
        def value_146(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
            def clone():
                value_147 = capture0._value if not capture0._state else capture0.get()
                value_148 = _storage._copy_e18b50ad06c684(value_147, True)
                value_149 = _Cell(value_148)
                value_150 = capture1._value if not capture1._state else capture1.get()
                value_151 = _Cell(value_150)
                value_152 = capture2._value if not capture2._state else capture2.get()
                value_153 = _Cell(value_152)
                value_154 = capture3._value if not capture3._state else capture3.get()
                value_155 = _Cell(value_154)
                value_156 = capture4._value if not capture4._state else capture4.get()
                value_157 = _Cell(value_156)
                return value_146(value_149, value_151, value_153, value_155, value_157)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81), (state, capture0, capture1, capture2, capture3, capture4,))
        value_158 = value_146(value_137, value_139, value_141, value_143, value_145)
        value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 1.0, value_158, True)
        value_160 = _Cell(value_159)
        value_161 = local_t2p_l922_ec6882db8b_3
        value_162 = _Cell(value_161)
        value_163 = _Vector([value_160, value_162], 2)
        local_t2p_l943_4bfd2f2df0_163 = _Cell(value_163)
        value_165 = local_t2p_l943_4bfd2f2df0_163
        value_166 = value_165
        value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_134, value_135, value_166, "composeError", True, True)
        local_t2p_l944_216d3a158f_167 = value_167
        value_169 = local_t2p_l944_216d3a158f_167
        value_170 = "catch"
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
        value_172 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_169, value_171, True)
        local_t2p_l945_8ae1cd3c16_172 = value_172
        value_174 = local_t2p_l944_216d3a158f_167
        value_175 = local_t2p_l945_8ae1cd3c16_172
        value_176 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_174, value_175, True)
        local_t2p_l946_98d75d0a2a_176 = value_176
        value_178 = local_t2p_l946_98d75d0a2a_176
        value_179 = local_t2p_l944_216d3a158f_167
        value_180 = local_t2p_l945_8ae1cd3c16_172
        value_181 = local_t2p_l919_656cf0cafa_0
        value_182 = _Cell(value_181)
        value_183 = local_t2p_l921_7b8cf40a5a_2
        value_184 = _Cell(value_183)
        value_185 = local_t2p_l922_ec6882db8b_3
        value_186 = _Cell(value_185)
        value_187 = local_t2p_l923_8eaca52f49_5
        value_188 = _Cell(value_187)
        value_189 = local_t2p_l924_90476d8159_7
        value_190 = _Cell(value_189)
        def value_191(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_192 = capture0._value if not capture0._state else capture0.get()
                value_193 = _Cell(value_192)
                value_194 = capture1._value if not capture1._state else capture1.get()
                value_195 = _Cell(value_194)
                value_196 = capture2._value if not capture2._state else capture2.get()
                value_197 = _storage._copy_e18b50ad06c684(value_196, True)
                value_198 = _Cell(value_197)
                value_199 = capture3._value if not capture3._state else capture3.get()
                value_200 = _Cell(value_199)
                value_201 = capture4._value if not capture4._state else capture4.get()
                value_202 = _Cell(value_201)
                return value_191(value_193, value_195, value_198, value_200, value_202)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3), (state, capture0, capture1, capture2, capture3, capture4,))
        value_203 = value_191(value_182, value_184, value_186, value_188, value_190)
        value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_203, True)
        value_205 = _Cell(value_204)
        value_206 = _Vector([value_205], 1)
        local_t2p_l947_dfaeb78d22_206 = _Cell(value_206)
        value_208 = local_t2p_l947_dfaeb78d22_206
        value_209 = value_208
        value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_178, value_179, value_180, value_209, True)
        value_211 = value_210
        return value_211
        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_212
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d(state, local_t2p_l948_6a49b6293e_0, local_t2p_l949_8b2ab5495f_1, local_t2p_l950_7de07bd2bf_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d"
    if not _by_value:
        local_t2p_l948_6a49b6293e_0 = local_t2p_l948_6a49b6293e_0._value if not local_t2p_l948_6a49b6293e_0._state else local_t2p_l948_6a49b6293e_0.get()
        local_t2p_l949_8b2ab5495f_1 = local_t2p_l949_8b2ab5495f_1._value if not local_t2p_l949_8b2ab5495f_1._state else local_t2p_l949_8b2ab5495f_1.get()
        local_t2p_l950_7de07bd2bf_2 = local_t2p_l950_7de07bd2bf_2._value if not local_t2p_l950_7de07bd2bf_2._state else local_t2p_l950_7de07bd2bf_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d = True
    try:
        value_4 = local_t2p_l948_6a49b6293e_0
        value_5 = local_t2p_l949_8b2ab5495f_1
        value_6 = local_t2p_l950_7de07bd2bf_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l950_7de07bd2bf_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc(state, value_4, value_5, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value
