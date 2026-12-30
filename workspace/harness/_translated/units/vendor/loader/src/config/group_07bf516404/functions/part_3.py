# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_49d61b8064 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_49d61b8064(state) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_49d61b8064"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_49d61b8064, unit_4851991deb95, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_49d61b8064:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_49d61b8064 = True
    try:
        value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274"
    if not _by_value:
        local_t2p_l203_4e0e49947a_1 = local_t2p_l203_4e0e49947a_1._value if not local_t2p_l203_4e0e49947a_1._state else local_t2p_l203_4e0e49947a_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274 = True
    try:
        value_3 = local_t2p_l203_4e0e49947a_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339(state, local_t2p_l254_9eb1c5a67d_0, local_t2p_l255_f3b5395029_1, local_t2p_l256_f6bd75e590_2, local_t2p_l257_5f50f1db47_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339"
    if not _by_value:
        local_t2p_l254_9eb1c5a67d_0 = local_t2p_l254_9eb1c5a67d_0._value if not local_t2p_l254_9eb1c5a67d_0._state else local_t2p_l254_9eb1c5a67d_0.get()
        local_t2p_l255_f3b5395029_1 = local_t2p_l255_f3b5395029_1._value if not local_t2p_l255_f3b5395029_1._state else local_t2p_l255_f3b5395029_1.get()
        local_t2p_l256_f6bd75e590_2 = local_t2p_l256_f6bd75e590_2._value if not local_t2p_l256_f6bd75e590_2._state else local_t2p_l256_f6bd75e590_2.get()
        local_t2p_l257_5f50f1db47_3 = local_t2p_l257_5f50f1db47_3._value if not local_t2p_l257_5f50f1db47_3._state else local_t2p_l257_5f50f1db47_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339, unit_048cfe28cd6a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_8 as unit_048cfe28cd6a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339 = True
    try:
        value_5 = local_t2p_l257_5f50f1db47_3
        value_6 = local_t2p_l254_9eb1c5a67d_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l255_f3b5395029_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l256_f6bd75e590_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327, invoke, clone, state._function_code(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_fn_b614672713 = False
def fn_vendor_loader_src_config_group_ts_t2p_fn_b614672713(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2, local_t2p_l309_1a90556cb8_3, local_t2p_l310_3975a271aa_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_fn_b614672713"
    if not _by_value:
        local_t2p_l310_3975a271aa_4 = local_t2p_l310_3975a271aa_4._value if not local_t2p_l310_3975a271aa_4._state else local_t2p_l310_3975a271aa_4.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_b614672713, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_b614672713:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_b614672713 = True
    try:
        value_6 = local_t2p_l310_3975a271aa_4
        local_t2p_l311_53ad2dc0e0_6 = value_6
        value_8 = local_t2p_l311_53ad2dc0e0_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l311_53ad2dc0e0_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l311_53ad2dc0e0_6
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "id", True)
            value_15 = value_18
        value_19 = value_15
        local_t2p_l312_ab6f8b126c_19 = value_19
        value_21 = local_t2p_l312_ab6f8b126c_19
        value_22 = value_21.tag
        value_23 = value_22 == 0
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l312_ab6f8b126c_19
            value_26 = value_25.tag
            value_27 = value_26 == 1
            value_24 = value_27
        if value_24:
            value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_31 = "anonymous"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            value_33 = _Cell(value_32)
            value_34 = _Vector([value_33], 1)
            local_t2p_l313_f74b5ddcdd_34 = _Cell(value_34)
            value_36 = local_t2p_l313_f74b5ddcdd_34
            value_37 = value_36
            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_29, value_30, value_37, "Symbol", True, True)
            value_28 = value_38
        else:
            value_39 = local_t2p_l312_ab6f8b126c_19
            value_28 = value_39
        value_40 = value_28
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l310_3975a271aa_4
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_41, value_43], 2)
        local_t2p_l314_1c638b37ab_44 = _Cell(value_44)
        value_46 = local_t2p_l314_1c638b37ab_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_47, True)
        return value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630 = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3, local_t2p_l319_55f9447d0a_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630"
    if not _by_value:
        local_t2p_l315_124c45f2b1_0 = local_t2p_l315_124c45f2b1_0._value if not local_t2p_l315_124c45f2b1_0._state else local_t2p_l315_124c45f2b1_0.get()
        local_t2p_l316_152145f1e3_1 = local_t2p_l316_152145f1e3_1._value if not local_t2p_l316_152145f1e3_1._state else local_t2p_l316_152145f1e3_1.get()
        local_t2p_l317_421895d534_2 = local_t2p_l317_421895d534_2._value if not local_t2p_l317_421895d534_2._state else local_t2p_l317_421895d534_2.get()
        local_t2p_l319_55f9447d0a_4 = local_t2p_l319_55f9447d0a_4._value if not local_t2p_l319_55f9447d0a_4._state else local_t2p_l319_55f9447d0a_4.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630 = True
    try:
        value_6 = local_t2p_l315_124c45f2b1_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l319_55f9447d0a_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l316_152145f1e3_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l317_421895d534_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l319_55f9447d0a_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = fn_vendor_loader_src_config_group_ts_t2p_fn_b614672713(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6(state, local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6"
    if not _by_value:
        local_t2p_l367_14d9630820_0 = local_t2p_l367_14d9630820_0._value if not local_t2p_l367_14d9630820_0._state else local_t2p_l367_14d9630820_0.get()
        local_t2p_l368_362cc58a57_1 = local_t2p_l368_362cc58a57_1._value if not local_t2p_l368_362cc58a57_1._state else local_t2p_l368_362cc58a57_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6, unit_8667e5abd78d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_4 as unit_8667e5abd78d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6 = True
    try:
        value_3 = local_t2p_l368_362cc58a57_1
        value_4 = local_t2p_l368_362cc58a57_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:3184:3206:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l368_362cc58a57_1
        value_8 = local_t2p_l367_14d9630820_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369, invoke, clone, state._function_code(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df = False
def fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df(state, local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df"
    if not _by_value:
        local_t2p_l369_94f30f14f9_0 = local_t2p_l369_94f30f14f9_0._value if not local_t2p_l369_94f30f14f9_0._state else local_t2p_l369_94f30f14f9_0.get()
        local_t2p_l370_2b87c65c33_1 = local_t2p_l370_2b87c65c33_1._value if not local_t2p_l370_2b87c65c33_1._state else local_t2p_l370_2b87c65c33_1.get()
        local_t2p_l371_6ecd3c440e_2 = local_t2p_l371_6ecd3c440e_2._value if not local_t2p_l371_6ecd3c440e_2._state else local_t2p_l371_6ecd3c440e_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df = True
    try:
        value_4 = local_t2p_l370_2b87c65c33_1
        value_5 = local_t2p_l371_6ecd3c440e_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l372_e9c71ca793_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l372_e9c71ca793_6
                value_11 = local_t2p_l371_6ecd3c440e_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:3184:3206:parameterInput", value_12, True)
                value_14 = local_t2p_l372_e9c71ca793_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "config_3184", "config", True, True)
                value_16 = local_t2p_l372_e9c71ca793_6
                value_17 = local_t2p_l369_94f30f14f9_0
                value_18 = _Cell(value_17)
                def value_19(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6, invoke, clone, state._function_code(fn_vendor_loader_src_config_group_ts_t2p_as_06b9a5ccb6), (state, capture0,))
                value_22 = value_19(value_18)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_22, True)
                raise _Return(value_23)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l373_fd1ef3ff75_23 = _Cell(value_9.value)
                    value_25 = local_t2p_l372_e9c71ca793_6
                    value_26 = local_t2p_l373_fd1ef3ff75_23._value if not local_t2p_l373_fd1ef3ff75_23._state else local_t2p_l373_fd1ef3ff75_23.get()
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_25, value_26, True)
                    value_28 = local_t2p_l372_e9c71ca793_6
                    value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_28, True)
                    raise _Return(value_29)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value
