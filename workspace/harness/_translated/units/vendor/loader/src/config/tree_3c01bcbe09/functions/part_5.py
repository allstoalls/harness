# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c(state, local_t2p_l229_5aaa784563_0, local_t2p_l230_8e22a7c75d_1, local_t2p_l231_a364d5672e_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c"
    if not _by_value:
        local_t2p_l229_5aaa784563_0 = local_t2p_l229_5aaa784563_0._value if not local_t2p_l229_5aaa784563_0._state else local_t2p_l229_5aaa784563_0.get()
        local_t2p_l230_8e22a7c75d_1 = local_t2p_l230_8e22a7c75d_1._value if not local_t2p_l230_8e22a7c75d_1._state else local_t2p_l230_8e22a7c75d_1.get()
        local_t2p_l231_a364d5672e_2 = local_t2p_l231_a364d5672e_2._value if not local_t2p_l231_a364d5672e_2._state else local_t2p_l231_a364d5672e_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c, unit_1aaeea0ca1e1, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c = True
    try:
        value_4 = local_t2p_l229_5aaa784563_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l230_8e22a7c75d_1
        value_7 = local_t2p_l231_a364d5672e_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_met_5380d8489c(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d(state, local_t2p_l334_b526001ead_0, local_t2p_l335_a902c26e78_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d"
    if not _by_value:
        local_t2p_l334_b526001ead_0 = local_t2p_l334_b526001ead_0._value if not local_t2p_l334_b526001ead_0._state else local_t2p_l334_b526001ead_0.get()
        local_t2p_l335_a902c26e78_1 = local_t2p_l335_a902c26e78_1._value if not local_t2p_l335_a902c26e78_1._state else local_t2p_l335_a902c26e78_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d = True
    try:
        value_3 = local_t2p_l335_a902c26e78_1
        value_4 = local_t2p_l335_a902c26e78_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "parent_5500", value_5, True)
        value_7 = local_t2p_l335_a902c26e78_1
        value_8 = local_t2p_l334_b526001ead_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46(state, local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46"
    if not _by_value:
        local_t2p_l340_8671252379_0 = local_t2p_l340_8671252379_0._value if not local_t2p_l340_8671252379_0._state else local_t2p_l340_8671252379_0.get()
        local_t2p_l341_e05c5baa67_1 = local_t2p_l341_e05c5baa67_1._value if not local_t2p_l341_e05c5baa67_1._state else local_t2p_l341_e05c5baa67_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46 = True
    try:
        value_3 = local_t2p_l341_e05c5baa67_1
        value_4 = local_t2p_l341_e05c5baa67_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:5500:5528:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l341_e05c5baa67_1
        value_8 = local_t2p_l340_8671252379_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b(state, local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b"
    if not _by_value:
        local_t2p_l386_24bcf44e94_0 = local_t2p_l386_24bcf44e94_0._value if not local_t2p_l386_24bcf44e94_0._state else local_t2p_l386_24bcf44e94_0.get()
        local_t2p_l387_4172b1a838_1 = local_t2p_l387_4172b1a838_1._value if not local_t2p_l387_4172b1a838_1._state else local_t2p_l387_4172b1a838_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_940be905919c, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b = True
    try:
        value_3 = local_t2p_l387_4172b1a838_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "source_6432", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "tree", True)
        local_t2p_l388_6f31287587_5 = value_5
        value_7 = local_t2p_l388_6f31287587_5
        value_8 = "commit"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l389_3da7494dc8_10 = value_10
        value_12 = local_t2p_l388_6f31287587_5
        value_13 = local_t2p_l389_3da7494dc8_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l390_a7b6cdc305_14 = value_14
        value_16 = local_t2p_l390_a7b6cdc305_14
        value_17 = local_t2p_l388_6f31287587_5
        value_18 = local_t2p_l389_3da7494dc8_10
        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l391_0a6d4143c5_19 = value_19
        value_21 = local_t2p_l391_0a6d4143c5_19
        value_22 = local_t2p_l387_4172b1a838_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "legacy_6464", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "id", True)
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "id", value_24, True)
        value_26 = local_t2p_l391_0a6d4143c5_19
        value_27 = local_t2p_l387_4172b1a838_1
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_27, "source_6432", True)
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "group", value_28, True)
        value_30 = local_t2p_l391_0a6d4143c5_19
        value_31 = local_t2p_l387_4172b1a838_1
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, "legacy_6464", True)
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "legacy", value_32, True)
        value_34 = local_t2p_l391_0a6d4143c5_19
        value_35 = value_34
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l392_0156687b58_37 = _Cell(value_37)
        value_39 = local_t2p_l392_0156687b58_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_40, True)
        value_42 = value_41
        value_43 = local_t2p_l387_4172b1a838_1
        value_44 = local_t2p_l386_24bcf44e94_0
        value_45 = _Cell(value_44)
        def value_46(capture0):
            def invoke(argument1):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301(state, capture0, _Cell(argument1))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                return value_46(value_48)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301), (state, capture0,))
        value_49 = value_46(value_45)
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_49, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30"
    if not _by_value:
        local_t2p_l402_f15f260e94_0 = local_t2p_l402_f15f260e94_0._value if not local_t2p_l402_f15f260e94_0._state else local_t2p_l402_f15f260e94_0.get()
        local_t2p_l403_6b35d8057f_1 = local_t2p_l403_6b35d8057f_1._value if not local_t2p_l403_6b35d8057f_1._state else local_t2p_l403_6b35d8057f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30 = True
    try:
        value_3 = local_t2p_l403_6b35d8057f_1
        value_4 = local_t2p_l403_6b35d8057f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "from_8045", value_5, True)
        value_7 = local_t2p_l403_6b35d8057f_1
        value_8 = local_t2p_l402_f15f260e94_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1, unit_940be905919c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1 = True
    try:
        value_3 = local_t2p_l407_abe4c55afc_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "from_8045", "from", False, True)
        value_5 = local_t2p_l407_abe4c55afc_1
        value_6 = local_t2p_l406_d8306e591d_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855(state, local_t2p_l742_10aee942ea_0, local_t2p_l743_aba8945b7f_1, local_t2p_l744_2ee26dfba0_2, local_t2p_l745_f8b0d923a9_3, local_t2p_l746_59fb67cb5d_4, local_t2p_l747_6887dac200_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855"
    if not _by_value:
        local_t2p_l742_10aee942ea_0 = local_t2p_l742_10aee942ea_0._value if not local_t2p_l742_10aee942ea_0._state else local_t2p_l742_10aee942ea_0.get()
        local_t2p_l743_aba8945b7f_1 = local_t2p_l743_aba8945b7f_1._value if not local_t2p_l743_aba8945b7f_1._state else local_t2p_l743_aba8945b7f_1.get()
        local_t2p_l744_2ee26dfba0_2 = local_t2p_l744_2ee26dfba0_2._value if not local_t2p_l744_2ee26dfba0_2._state else local_t2p_l744_2ee26dfba0_2.get()
        local_t2p_l745_f8b0d923a9_3 = local_t2p_l745_f8b0d923a9_3._value if not local_t2p_l745_f8b0d923a9_3._state else local_t2p_l745_f8b0d923a9_3.get()
        local_t2p_l746_59fb67cb5d_4 = local_t2p_l746_59fb67cb5d_4._value if not local_t2p_l746_59fb67cb5d_4._state else local_t2p_l746_59fb67cb5d_4.get()
        local_t2p_l747_6887dac200_5 = local_t2p_l747_6887dac200_5._value if not local_t2p_l747_6887dac200_5._state else local_t2p_l747_6887dac200_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855, unit_a28d0c353178, unit_b3bec980459e, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855 = True
    try:
        value_7 = local_t2p_l747_6887dac200_5
        value_8 = local_t2p_l742_10aee942ea_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l743_aba8945b7f_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l744_2ee26dfba0_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l745_f8b0d923a9_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l746_59fb67cb5d_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_7, value_30, True)
        value_32 = local_t2p_l747_6887dac200_5
        value_33 = local_t2p_l742_10aee942ea_0
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l743_aba8945b7f_1
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l744_2ee26dfba0_2
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l745_f8b0d923a9_3
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l746_59fb67cb5d_4
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                value_51 = capture3._value if not capture3._state else capture3.get()
                value_52 = _Cell(value_51)
                value_53 = capture4._value if not capture4._state else capture4.get()
                value_54 = _Cell(value_53)
                return value_43(value_46, value_48, value_50, value_52, value_54)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b), (state, capture0, capture1, capture2, capture3, capture4,))
        value_55 = value_43(value_34, value_36, value_38, value_40, value_42)
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_55, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c(state, local_t2p_l754_13cbea76dc_0, local_t2p_l755_ee96717f92_1, local_t2p_l756_af3588b420_2, local_t2p_l757_7ae637eae5_3, local_t2p_l758_dbb6fcd482_4, local_t2p_l759_cb36c8a1f3_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c"
    if not _by_value:
        local_t2p_l754_13cbea76dc_0 = local_t2p_l754_13cbea76dc_0._value if not local_t2p_l754_13cbea76dc_0._state else local_t2p_l754_13cbea76dc_0.get()
        local_t2p_l755_ee96717f92_1 = local_t2p_l755_ee96717f92_1._value if not local_t2p_l755_ee96717f92_1._state else local_t2p_l755_ee96717f92_1.get()
        local_t2p_l756_af3588b420_2 = local_t2p_l756_af3588b420_2._value if not local_t2p_l756_af3588b420_2._state else local_t2p_l756_af3588b420_2.get()
        local_t2p_l757_7ae637eae5_3 = local_t2p_l757_7ae637eae5_3._value if not local_t2p_l757_7ae637eae5_3._state else local_t2p_l757_7ae637eae5_3.get()
        local_t2p_l758_dbb6fcd482_4 = local_t2p_l758_dbb6fcd482_4._value if not local_t2p_l758_dbb6fcd482_4._state else local_t2p_l758_dbb6fcd482_4.get()
        local_t2p_l759_cb36c8a1f3_5 = local_t2p_l759_cb36c8a1f3_5._value if not local_t2p_l759_cb36c8a1f3_5._state else local_t2p_l759_cb36c8a1f3_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c, unit_4389df72674e, unit_940be905919c, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c = True
    try:
        value_7 = local_t2p_l759_cb36c8a1f3_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = local_t2p_l759_cb36c8a1f3_5
            value_11 = local_t2p_l754_13cbea76dc_0
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l755_ee96717f92_1
            value_14 = _Cell(value_13)
            value_15 = local_t2p_l756_af3588b420_2
            value_16 = _Cell(value_15)
            value_17 = local_t2p_l757_7ae637eae5_3
            value_18 = _Cell(value_17)
            value_19 = local_t2p_l758_dbb6fcd482_4
            value_20 = _Cell(value_19)
            def value_21(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5):
                    return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952), (state, capture0, capture1, capture2, capture3, capture4,))
            value_33 = value_21(value_12, value_14, value_16, value_18, value_20)
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_33, True)
        else:
            value_35 = local_t2p_l759_cb36c8a1f3_5
            value_36 = local_t2p_l754_13cbea76dc_0
            value_37 = _Cell(value_36)
            value_38 = local_t2p_l755_ee96717f92_1
            value_39 = _Cell(value_38)
            value_40 = local_t2p_l756_af3588b420_2
            value_41 = _Cell(value_40)
            value_42 = local_t2p_l757_7ae637eae5_3
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l758_dbb6fcd482_4
            value_45 = _Cell(value_44)
            def value_46(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5):
                    return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d), (state, capture0, capture1, capture2, capture3, capture4,))
            value_58 = value_46(value_37, value_39, value_41, value_43, value_45)
            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_58, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae(state, local_t2p_l797_4bfa0013d6_0, local_t2p_l798_4cfe301086_1, local_t2p_l799_63244c57b8_2, local_t2p_l800_01416cdfca_3, local_t2p_l801_04995216b3_4, local_t2p_l802_ff0ab0d4d6_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae"
    if not _by_value:
        local_t2p_l797_4bfa0013d6_0 = local_t2p_l797_4bfa0013d6_0._value if not local_t2p_l797_4bfa0013d6_0._state else local_t2p_l797_4bfa0013d6_0.get()
        local_t2p_l798_4cfe301086_1 = local_t2p_l798_4cfe301086_1._value if not local_t2p_l798_4cfe301086_1._state else local_t2p_l798_4cfe301086_1.get()
        local_t2p_l799_63244c57b8_2 = local_t2p_l799_63244c57b8_2._value if not local_t2p_l799_63244c57b8_2._state else local_t2p_l799_63244c57b8_2.get()
        local_t2p_l800_01416cdfca_3 = local_t2p_l800_01416cdfca_3._value if not local_t2p_l800_01416cdfca_3._state else local_t2p_l800_01416cdfca_3.get()
        local_t2p_l801_04995216b3_4 = local_t2p_l801_04995216b3_4._value if not local_t2p_l801_04995216b3_4._state else local_t2p_l801_04995216b3_4.get()
        local_t2p_l802_ff0ab0d4d6_5 = local_t2p_l802_ff0ab0d4d6_5._value if not local_t2p_l802_ff0ab0d4d6_5._state else local_t2p_l802_ff0ab0d4d6_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae, unit_0562ff66fac8, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae = True
    try:
        value_7 = local_t2p_l802_ff0ab0d4d6_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "resolve_9476", "resolve", False, True)
        value_9 = local_t2p_l802_ff0ab0d4d6_5
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "url_9536", "url", True, True)
        value_11 = local_t2p_l802_ff0ab0d4d6_5
        value_12 = local_t2p_l797_4bfa0013d6_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l798_4cfe301086_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l799_63244c57b8_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l800_01416cdfca_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l801_04995216b3_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3(state, local_t2p_l958_98f1915cd5_0, local_t2p_l959_2bb5b029e5_1, local_t2p_l960_822107ecc4_2, local_t2p_l961_2d46d8b4ae_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3"
    if not _by_value:
        local_t2p_l959_2bb5b029e5_1 = local_t2p_l959_2bb5b029e5_1._value if not local_t2p_l959_2bb5b029e5_1._state else local_t2p_l959_2bb5b029e5_1.get()
        local_t2p_l960_822107ecc4_2 = local_t2p_l960_822107ecc4_2._value if not local_t2p_l960_822107ecc4_2._state else local_t2p_l960_822107ecc4_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3, unit_232313f05355, unit_4851991deb95, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3 = True
    try:
        value_5 = local_t2p_l959_2bb5b029e5_1
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_5, "ctx", value_6, True)
        value_8 = local_t2p_l959_2bb5b029e5_1
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_8, "enableLogs", value_9, True)
        value_11 = local_t2p_l959_2bb5b029e5_1
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_11, "root", value_12, True)
        value_14 = local_t2p_l959_2bb5b029e5_1
        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l962_0bd80b9ec5_15 = value_15
        value_17 = local_t2p_l962_0bd80b9ec5_15
        value_18 = "create"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l963_56f6105e34_20 = value_20
        value_22 = local_t2p_l962_0bd80b9ec5_15
        value_23 = local_t2p_l963_56f6105e34_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l964_7a71a6f838_24 = value_24
        value_26 = local_t2p_l964_7a71a6f838_24
        value_27 = local_t2p_l962_0bd80b9ec5_15
        value_28 = local_t2p_l963_56f6105e34_20
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l965_1be1a4cd78_31 = _Cell(value_31)
        value_33 = local_t2p_l965_1be1a4cd78_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
        value_36 = value_35
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_14, "store", value_36, True)
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l966_8e3c83d514_38 = value_38
        value_40 = local_t2p_l959_2bb5b029e5_1
        local_t2p_l967_d5ebaad8cd_40 = value_40
        value_42 = "ctx"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        local_t2p_l968_65a52202e9_43 = value_43
        value_45 = local_t2p_l960_822107ecc4_2
        local_t2p_l969_1e297a988f_45 = value_45
        value_47 = local_t2p_l969_1e297a988f_45
        value_48 = "extend"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
        local_t2p_l970_28eefd140d_50 = value_50
        value_52 = local_t2p_l969_1e297a988f_45
        value_53 = local_t2p_l970_28eefd140d_50
        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
        local_t2p_l971_7d5ffef7e2_54 = value_54
        value_56 = local_t2p_l971_7d5ffef7e2_54
        value_57 = local_t2p_l969_1e297a988f_45
        value_58 = local_t2p_l970_28eefd140d_50
        value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l972_aad8dd7193_59 = value_59
        value_61 = local_t2p_l972_aad8dd7193_59
        value_62 = local_t2p_l960_822107ecc4_2
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "baseUrl", True)
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_61, "baseUrl", value_63, True)
        value_65 = local_t2p_l972_aad8dd7193_59
        value_66 = value_65
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l973_88efa1536a_68 = _Cell(value_68)
        value_70 = local_t2p_l973_88efa1536a_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_71, True)
        value_73 = value_72
        local_t2p_l974_6c445a6902_73 = value_73
        value_75 = local_t2p_l967_d5ebaad8cd_40
        value_76 = local_t2p_l968_65a52202e9_43
        value_77 = local_t2p_l974_6c445a6902_73
        value_78 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_75, value_76, value_77, True, True)
        value_79 = local_t2p_l974_6c445a6902_73
        value_80 = value_79
        value_81 = value_80
        value_82 = local_t2p_l959_2bb5b029e5_1
        local_t2p_l975_343ca477a0_82 = value_82
        value_84 = "root"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        local_t2p_l976_f1addb610b_85 = value_85
        value_87 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_87 = value_87._value if not value_87._state else value_87.get()
        value_88 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_87, "EntryGroup", "EntryGroup", True)
        value_89 = local_t2p_l959_2bb5b029e5_1
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "ctx", True)
        value_91 = _Cell(value_90)
        value_92 = local_t2p_l959_2bb5b029e5_1
        value_93 = _Cell(value_92)
        value_94 = _Vector([value_91, value_93], 2)
        local_t2p_l977_5ddcbbd744_94 = _Cell(value_94)
        value_96 = local_t2p_l977_5ddcbbd744_94
        value_97 = value_96
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_88, value_97, True)
        local_t2p_l978_83591d0c96_98 = value_98
        value_100 = local_t2p_l975_343ca477a0_82
        value_101 = local_t2p_l976_f1addb610b_85
        value_102 = local_t2p_l978_83591d0c96_98
        value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_100, value_101, value_102, True, True)
        value_104 = local_t2p_l978_83591d0c96_98
        value_105 = value_104
        value_106 = value_105
        value_107 = local_t2p_l966_8e3c83d514_38
        value_108 = local_t2p_l959_2bb5b029e5_1
        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "ctx", True)
        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "fiber", True)
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "entry", True)
        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_111, True)
        value_113 = local_t2p_l966_8e3c83d514_38
        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_114, True)
        if value_115:
            value_116 = local_t2p_l966_8e3c83d514_38
            value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
            local_t2p_l979_34bd622c05_117 = value_117
            value_119 = "subtree"
            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
            local_t2p_l980_a8ab78fe8b_120 = value_120
            value_122 = local_t2p_l959_2bb5b029e5_1
            local_t2p_l981_fdcc19d9fb_122 = value_122
            value_124 = local_t2p_l979_34bd622c05_117
            value_125 = local_t2p_l980_a8ab78fe8b_120
            value_126 = local_t2p_l981_fdcc19d9fb_122
            value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_124, value_125, value_126, True, True)
            value_128 = local_t2p_l981_fdcc19d9fb_122
            value_129 = value_128
            value_130 = value_129
        else:
            pass
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_131
        return None
    except _Return as returned:
        return returned.value
