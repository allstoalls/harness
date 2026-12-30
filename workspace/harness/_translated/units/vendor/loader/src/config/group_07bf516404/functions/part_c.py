# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82"
    if not _by_value:
        local_t2p_l85_d19e62c43f_0 = local_t2p_l85_d19e62c43f_0._value if not local_t2p_l85_d19e62c43f_0._state else local_t2p_l85_d19e62c43f_0.get()
        local_t2p_l86_e42fdd540d_1 = local_t2p_l86_e42fdd540d_1._value if not local_t2p_l86_e42fdd540d_1._state else local_t2p_l86_e42fdd540d_1.get()
        local_t2p_l87_b8501ed3b0_2 = local_t2p_l87_b8501ed3b0_2._value if not local_t2p_l87_b8501ed3b0_2._state else local_t2p_l87_b8501ed3b0_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82, unit_51fda80c043a, unit_8667e5abd78d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_4 as unit_8667e5abd78d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82 = True
    try:
        value_4 = local_t2p_l86_e42fdd540d_1
        value_5 = local_t2p_l87_b8501ed3b0_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l88_53a4f681e3_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l88_53a4f681e3_6
                value_11 = local_t2p_l87_b8501ed3b0_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:894:927:parameterInput", value_12, True)
                value_14 = local_t2p_l88_53a4f681e3_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "options_894", "options", True, True)
                value_16 = local_t2p_l88_53a4f681e3_6
                value_17 = local_t2p_l85_d19e62c43f_0
                value_18 = _Cell(value_17)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401, invoke, clone, state._function_code(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401), (state, capture0,))
                value_22 = value_19(value_18)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_22, True)
                raise _Return(value_23)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l89_8ab40717a2_23 = _Cell(value_9.value)
                    value_25 = local_t2p_l88_53a4f681e3_6
                    value_26 = local_t2p_l89_8ab40717a2_23._value if not local_t2p_l89_8ab40717a2_23._state else local_t2p_l89_8ab40717a2_23.get()
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_25, value_26, True)
                    value_28 = local_t2p_l88_53a4f681e3_6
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, local_t2p_l261_2cf8e99793_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133"
    if not _by_value:
        local_t2p_l258_e93f55970c_0 = local_t2p_l258_e93f55970c_0._value if not local_t2p_l258_e93f55970c_0._state else local_t2p_l258_e93f55970c_0.get()
        local_t2p_l259_a965fa378c_1 = local_t2p_l259_a965fa378c_1._value if not local_t2p_l259_a965fa378c_1._state else local_t2p_l259_a965fa378c_1.get()
        local_t2p_l260_14554628c3_2 = local_t2p_l260_14554628c3_2._value if not local_t2p_l260_14554628c3_2._state else local_t2p_l260_14554628c3_2.get()
        local_t2p_l261_2cf8e99793_3 = local_t2p_l261_2cf8e99793_3._value if not local_t2p_l261_2cf8e99793_3._state else local_t2p_l261_2cf8e99793_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133, unit_22183e80031a, unit_a28d0c353178, unit_a3f5c78ce292, unit_cb71145493b5
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_3 as unit_cb71145493b5
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133 = True
    try:
        value_5 = local_t2p_l261_2cf8e99793_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l261_2cf8e99793_3
            value_9 = local_t2p_l258_e93f55970c_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l259_a965fa378c_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l260_14554628c3_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l261_2cf8e99793_3
            value_26 = local_t2p_l258_e93f55970c_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l259_a965fa378c_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l260_14554628c3_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339, invoke, clone, state._function_code(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_f6ccc9c339), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894(state, local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894"
    if not _by_value:
        local_t2p_l363_609a962c3d_0 = local_t2p_l363_609a962c3d_0._value if not local_t2p_l363_609a962c3d_0._state else local_t2p_l363_609a962c3d_0.get()
        local_t2p_l364_986e6144f4_1 = local_t2p_l364_986e6144f4_1._value if not local_t2p_l364_986e6144f4_1._state else local_t2p_l364_986e6144f4_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894, unit_a28d0c353178, unit_d9c6204afeab
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_f as unit_d9c6204afeab
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894 = True
    try:
        value_3 = local_t2p_l364_986e6144f4_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "oldConfig_3220", "oldConfig", False, True)
        value_5 = local_t2p_l364_986e6144f4_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "oldMap_3293", "oldMap", False, True)
        value_7 = local_t2p_l364_986e6144f4_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "newMap_3425", "newMap", False, True)
        value_9 = local_t2p_l364_986e6144f4_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "ids_3562", "ids", False, True)
        value_11 = local_t2p_l364_986e6144f4_1
        value_12 = local_t2p_l363_609a962c3d_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e, invoke, clone, state._function_code(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value
