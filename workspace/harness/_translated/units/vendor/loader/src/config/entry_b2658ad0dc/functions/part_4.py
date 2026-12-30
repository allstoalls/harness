# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
        local_t2p_l206_5d7f623191_2 = local_t2p_l206_5d7f623191_2._value if not local_t2p_l206_5d7f623191_2._state else local_t2p_l206_5d7f623191_2.get()
        local_t2p_l207_f203ca8f52_3 = local_t2p_l207_f203ca8f52_3._value if not local_t2p_l207_f203ca8f52_3._state else local_t2p_l207_f203ca8f52_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1, unit_73fb79184e9a, unit_a28d0c353178, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1 = True
    try:
        value_5 = local_t2p_l207_f203ca8f52_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l207_f203ca8f52_3
            value_8 = local_t2p_l204_5d2babe075_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l205_1523613f66_1
            value_11 = _Cell(value_10)
            value_12 = local_t2p_l206_5d7f623191_2
            value_13 = _Cell(value_12)
            def value_14(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_15 = capture0._value if not capture0._state else capture0.get()
                    value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _Cell(value_18)
                    value_20 = capture2._value if not capture2._state else capture2.get()
                    value_21 = _Cell(value_20)
                    return value_14(value_17, value_19, value_21)
                return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304), (state, capture0, capture1, capture2,))
            value_22 = value_14(value_9, value_11, value_13)
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        else:
            value_24 = local_t2p_l207_f203ca8f52_3
            value_25 = local_t2p_l204_5d2babe075_0
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l205_1523613f66_1
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l206_5d7f623191_2
            value_30 = _Cell(value_29)
            def value_31(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_32 = capture0._value if not capture0._state else capture0.get()
                    value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                    value_34 = _Cell(value_33)
                    value_35 = capture1._value if not capture1._state else capture1.get()
                    value_36 = _Cell(value_35)
                    value_37 = capture2._value if not capture2._state else capture2.get()
                    value_38 = _Cell(value_37)
                    return value_31(value_34, value_36, value_38)
                return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7), (state, capture0, capture1, capture2,))
            value_39 = value_31(value_26, value_28, value_30)
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b"
    if not _by_value:
        local_t2p_l224_cf6aece5de_0 = local_t2p_l224_cf6aece5de_0._value if not local_t2p_l224_cf6aece5de_0._state else local_t2p_l224_cf6aece5de_0.get()
        local_t2p_l225_a8efe57cb0_1 = local_t2p_l225_a8efe57cb0_1._value if not local_t2p_l225_a8efe57cb0_1._state else local_t2p_l225_a8efe57cb0_1.get()
        local_t2p_l226_6c9e9c148d_2 = local_t2p_l226_6c9e9c148d_2._value if not local_t2p_l226_6c9e9c148d_2._state else local_t2p_l226_6c9e9c148d_2.get()
        local_t2p_l227_2d4d13c241_3 = local_t2p_l227_2d4d13c241_3._value if not local_t2p_l227_2d4d13c241_3._state else local_t2p_l227_2d4d13c241_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b, unit_a28d0c353178, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b = True
    try:
        value_5 = local_t2p_l227_2d4d13c241_3
        value_6 = local_t2p_l227_2d4d13c241_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "fiber_4182", value_7, True)
        value_9 = local_t2p_l227_2d4d13c241_3
        value_10 = local_t2p_l224_cf6aece5de_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l225_a8efe57cb0_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l226_6c9e9c148d_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8(state, local_t2p_l262_1a84a42345_0, local_t2p_l263_8a9df07565_1, local_t2p_l264_f5e4a8caf5_2, local_t2p_l265_b22032509d_3, local_t2p_l266_fee92970db_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8"
    if not _by_value:
        local_t2p_l262_1a84a42345_0 = local_t2p_l262_1a84a42345_0._value if not local_t2p_l262_1a84a42345_0._state else local_t2p_l262_1a84a42345_0.get()
        local_t2p_l263_8a9df07565_1 = local_t2p_l263_8a9df07565_1._value if not local_t2p_l263_8a9df07565_1._state else local_t2p_l263_8a9df07565_1.get()
        local_t2p_l264_f5e4a8caf5_2 = local_t2p_l264_f5e4a8caf5_2._value if not local_t2p_l264_f5e4a8caf5_2._state else local_t2p_l264_f5e4a8caf5_2.get()
        local_t2p_l266_fee92970db_4 = local_t2p_l266_fee92970db_4._value if not local_t2p_l266_fee92970db_4._state else local_t2p_l266_fee92970db_4.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8 = True
    try:
        value_6 = local_t2p_l262_1a84a42345_0
        value_7 = local_t2p_l266_fee92970db_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_7, True)
        local_t2p_l267_652bd99482_8 = value_8
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l267_652bd99482_8
                value_13 = local_t2p_l262_1a84a42345_0
                value_14 = _Cell(value_13)
                value_15 = local_t2p_l263_8a9df07565_1
                value_16 = _Cell(value_15)
                value_17 = local_t2p_l264_f5e4a8caf5_2
                value_18 = _Cell(value_17)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1._value if not capture1._state else capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2._value if not capture2._state else capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368), (state, capture0, capture1, capture2,))
                value_27 = value_19(value_14, value_16, value_18)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_12, value_27, True)
                raise _Return(value_28)
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l268_7121389634_28 = _Cell(value_11.value)
                    value_30 = local_t2p_l267_652bd99482_8
                    value_31 = local_t2p_l268_7121389634_28._value if not local_t2p_l268_7121389634_28._state else local_t2p_l268_7121389634_28.get()
                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_30, value_31, True)
                    value_33 = local_t2p_l267_652bd99482_8
                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_33, True)
                    raise _Return(value_34)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    pass
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d"
    if not _by_value:
        local_t2p_l290_3751000242_0 = local_t2p_l290_3751000242_0._value if not local_t2p_l290_3751000242_0._state else local_t2p_l290_3751000242_0.get()
        local_t2p_l291_5809a249c8_1 = local_t2p_l291_5809a249c8_1._value if not local_t2p_l291_5809a249c8_1._state else local_t2p_l291_5809a249c8_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d, unit_51fda80c043a, unit_61a42b034eaa, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d = True
    try:
        value_3 = local_t2p_l291_5809a249c8_1
        value_4 = local_t2p_l291_5809a249c8_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l292_88a9b18506_5 = value_5
        value_7 = local_t2p_l292_88a9b18506_5
        value_8 = "init"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l293_f687b2b006_10 = value_10
        value_12 = local_t2p_l292_88a9b18506_5
        value_13 = local_t2p_l293_f687b2b006_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l294_45012bf809_14 = value_14
        value_16 = local_t2p_l294_45012bf809_14
        value_17 = local_t2p_l292_88a9b18506_5
        value_18 = local_t2p_l293_f687b2b006_10
        value_19 = _Vector([], 0)
        local_t2p_l295_2000fa4f39_19 = _Cell(value_19)
        value_21 = local_t2p_l295_2000fa4f39_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_24, True)
        value_26 = local_t2p_l291_5809a249c8_1
        value_27 = local_t2p_l290_3751000242_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255(state, capture0, _Cell(argument1))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470"
    if not _by_value:
        local_t2p_l298_485020c907_0 = local_t2p_l298_485020c907_0._value if not local_t2p_l298_485020c907_0._state else local_t2p_l298_485020c907_0.get()
        local_t2p_l299_75376850f1_1 = local_t2p_l299_75376850f1_1._value if not local_t2p_l299_75376850f1_1._state else local_t2p_l299_75376850f1_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470, unit_02bafc4f24fa, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470 = True
    try:
        value_3 = local_t2p_l299_75376850f1_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l299_75376850f1_1
            value_7 = local_t2p_l298_485020c907_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l299_75376850f1_1
            value_15 = local_t2p_l298_485020c907_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_dcb102895d), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a"
    if not _by_value:
        local_t2p_l310_3975a271aa_0 = local_t2p_l310_3975a271aa_0._value if not local_t2p_l310_3975a271aa_0._state else local_t2p_l310_3975a271aa_0.get()
        local_t2p_l311_53ad2dc0e0_1 = local_t2p_l311_53ad2dc0e0_1._value if not local_t2p_l311_53ad2dc0e0_1._state else local_t2p_l311_53ad2dc0e0_1.get()
        local_t2p_l312_ab6f8b126c_2 = local_t2p_l312_ab6f8b126c_2._value if not local_t2p_l312_ab6f8b126c_2._state else local_t2p_l312_ab6f8b126c_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a, unit_a28d0c353178, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a = True
    try:
        value_4 = local_t2p_l311_53ad2dc0e0_1
        value_5 = local_t2p_l312_ab6f8b126c_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l313_f74b5ddcdd_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l313_f74b5ddcdd_6
                value_11 = local_t2p_l310_3975a271aa_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l314_1c638b37ab_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l313_f74b5ddcdd_6
                    value_20 = local_t2p_l314_1c638b37ab_17._value if not local_t2p_l314_1c638b37ab_17._state else local_t2p_l314_1c638b37ab_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l313_f74b5ddcdd_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73(state, local_t2p_l333_c4a0bbdee7_0, local_t2p_l334_b526001ead_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73"
    if not _by_value:
        local_t2p_l333_c4a0bbdee7_0 = local_t2p_l333_c4a0bbdee7_0._value if not local_t2p_l333_c4a0bbdee7_0._state else local_t2p_l333_c4a0bbdee7_0.get()
        local_t2p_l334_b526001ead_1 = local_t2p_l334_b526001ead_1._value if not local_t2p_l334_b526001ead_1._state else local_t2p_l334_b526001ead_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73, unit_2ba5cc3acfc5, unit_a28d0c353178, unit_a3f5c78ce292, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73 = True
    try:
        value_3 = local_t2p_l334_b526001ead_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l334_b526001ead_1
            value_7 = local_t2p_l333_c4a0bbdee7_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l334_b526001ead_1
            value_15 = local_t2p_l333_c4a0bbdee7_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_5a1e4d48bb = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_5a1e4d48bb(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, local_t2p_l374_9ec5c4477e_4, local_t2p_l375_d66d67585e_5, local_t2p_l376_fb16f85676_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_5a1e4d48bb"
    if not _by_value:
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
        local_t2p_l372_e9c71ca793_2 = local_t2p_l372_e9c71ca793_2._value if not local_t2p_l372_e9c71ca793_2._state else local_t2p_l372_e9c71ca793_2.get()
        local_t2p_l376_fb16f85676_6 = local_t2p_l376_fb16f85676_6._value if not local_t2p_l376_fb16f85676_6._state else local_t2p_l376_fb16f85676_6.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_5a1e4d48bb, unit_3d0c4d3b503e, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_5a1e4d48bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_5a1e4d48bb = True
    try:
        value_8 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "deepEqual", "deepEqual", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l371_6ecd3c440e_1
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "options", True)
        value_13 = local_t2p_l376_fb16f85676_6
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_12, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l372_e9c71ca793_2
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = local_t2p_l376_fb16f85676_6
        value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_17, value_18, True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l376_fb16f85676_6
        value_22 = "config"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_15, value_20, value_27], 3)
        local_t2p_l377_3c3776ac74_28 = _Cell(value_28)
        value_30 = local_t2p_l377_3c3776ac74_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_31, "deepEqual", True, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        value_34 = not (value_33)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad(state, local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad"
    if not _by_value:
        local_t2p_l777_73013fae5a_0 = local_t2p_l777_73013fae5a_0._value if not local_t2p_l777_73013fae5a_0._state else local_t2p_l777_73013fae5a_0.get()
        local_t2p_l778_53aa33fb10_1 = local_t2p_l778_53aa33fb10_1._value if not local_t2p_l778_53aa33fb10_1._state else local_t2p_l778_53aa33fb10_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad, unit_5286cd2fb179, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad = True
    try:
        value_3 = local_t2p_l778_53aa33fb10_1
        value_4 = local_t2p_l777_73013fae5a_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9(state, local_t2p_l809_89e6ac0d34_0, local_t2p_l810_81e3dd0f30_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9"
    if not _by_value:
        local_t2p_l809_89e6ac0d34_0 = local_t2p_l809_89e6ac0d34_0._value if not local_t2p_l809_89e6ac0d34_0._state else local_t2p_l809_89e6ac0d34_0.get()
        local_t2p_l810_81e3dd0f30_1 = local_t2p_l810_81e3dd0f30_1._value if not local_t2p_l810_81e3dd0f30_1._state else local_t2p_l810_81e3dd0f30_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9 = True
    try:
        value_3 = local_t2p_l810_81e3dd0f30_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l811_dbc73851c1_4 = value_4
        value_6 = "fiber"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l812_8be75d12a9_7 = value_7
        value_9 = local_t2p_l810_81e3dd0f30_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "ctx", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "registry", True)
        local_t2p_l813_c80be2be52_12 = value_12
        value_14 = local_t2p_l813_c80be2be52_12
        value_15 = "use"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l814_96e50a172b_17 = value_17
        value_19 = local_t2p_l813_c80be2be52_12
        value_20 = local_t2p_l814_96e50a172b_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l815_2b5c5f8886_21 = value_21
        value_23 = local_t2p_l815_2b5c5f8886_21
        value_24 = local_t2p_l813_c80be2be52_12
        value_25 = local_t2p_l814_96e50a172b_17
        value_26 = local_t2p_l810_81e3dd0f30_1
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, "plugin_9844", True)
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l810_81e3dd0f30_1
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_29, True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "options", True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "config", True)
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l810_81e3dd0f30_1
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "getOuterStack", True)
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_28, value_33, value_37], 3)
        local_t2p_l816_7a38bb7514_38 = _Cell(value_38)
        value_40 = local_t2p_l816_7a38bb7514_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_41, True)
        value_43 = value_42
        local_t2p_l817_3c945fe32a_43 = value_43
        value_45 = local_t2p_l811_dbc73851c1_4
        value_46 = local_t2p_l812_8be75d12a9_7
        value_47 = local_t2p_l817_3c945fe32a_43
        value_48 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_45, value_46, value_47, True, True)
        value_49 = local_t2p_l817_3c945fe32a_43
        value_50 = value_49
        value_51 = value_50
        value_52 = local_t2p_l810_81e3dd0f30_1
        value_53 = local_t2p_l809_89e6ac0d34_0
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062(state, capture0, _Cell(argument1))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _Cell(value_56)
                return value_55(value_57)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062), (state, capture0,))
        value_58 = value_55(value_54)
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_58, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1(state, local_t2p_l826_eb84f48600_0, local_t2p_l827_cb9fe9de61_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1"
    if not _by_value:
        local_t2p_l826_eb84f48600_0 = local_t2p_l826_eb84f48600_0._value if not local_t2p_l826_eb84f48600_0._state else local_t2p_l826_eb84f48600_0.get()
        local_t2p_l827_cb9fe9de61_1 = local_t2p_l827_cb9fe9de61_1._value if not local_t2p_l827_cb9fe9de61_1._state else local_t2p_l827_cb9fe9de61_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1, unit_02bafc4f24fa, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1 = True
    try:
        value_3 = local_t2p_l827_cb9fe9de61_1
        value_4 = local_t2p_l827_cb9fe9de61_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l828_23cbb029ff_5 = value_5
        value_7 = local_t2p_l828_23cbb029ff_5
        value_8 = "_patchContext"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l829_99e41982d7_10 = value_10
        value_12 = local_t2p_l828_23cbb029ff_5
        value_13 = local_t2p_l829_99e41982d7_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l830_503ec3ddf1_14 = value_14
        value_16 = local_t2p_l830_503ec3ddf1_14
        value_17 = local_t2p_l828_23cbb029ff_5
        value_18 = local_t2p_l829_99e41982d7_10
        value_19 = _Vector([], 0)
        local_t2p_l831_ccd751c3fb_19 = _Cell(value_19)
        value_21 = local_t2p_l831_ccd751c3fb_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l832_11000a4a39_25 = _Cell(value_25)
        value_27 = local_t2p_l832_11000a4a39_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_28, True)
        value_30 = value_29
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_30, True)
        value_32 = local_t2p_l827_cb9fe9de61_1
        value_33 = local_t2p_l826_eb84f48600_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb(state, capture0, _Cell(argument1))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d(state, local_t2p_l872_b37558516d_0, local_t2p_l873_0f0d041dcc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d"
    if not _by_value:
        local_t2p_l872_b37558516d_0 = local_t2p_l872_b37558516d_0._value if not local_t2p_l872_b37558516d_0._state else local_t2p_l872_b37558516d_0.get()
        local_t2p_l873_0f0d041dcc_1 = local_t2p_l873_0f0d041dcc_1._value if not local_t2p_l873_0f0d041dcc_1._state else local_t2p_l873_0f0d041dcc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d = True
    try:
        value_3 = local_t2p_l873_0f0d041dcc_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "moduleNamespace_9633", value_4, True)
        value_6 = local_t2p_l873_0f0d041dcc_1
        value_7 = local_t2p_l872_b37558516d_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629 = False
def fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629(state, local_t2p_l898_3a443874b5_0, local_t2p_l899_4fde799f57_1, local_t2p_l900_89fe1ccc52_2, local_t2p_l901_5009d65922_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629"
    if not _by_value:
        local_t2p_l898_3a443874b5_0 = local_t2p_l898_3a443874b5_0._value if not local_t2p_l898_3a443874b5_0._state else local_t2p_l898_3a443874b5_0.get()
        local_t2p_l899_4fde799f57_1 = local_t2p_l899_4fde799f57_1._value if not local_t2p_l899_4fde799f57_1._state else local_t2p_l899_4fde799f57_1.get()
        local_t2p_l900_89fe1ccc52_2 = local_t2p_l900_89fe1ccc52_2._value if not local_t2p_l900_89fe1ccc52_2._state else local_t2p_l900_89fe1ccc52_2.get()
        local_t2p_l901_5009d65922_3 = local_t2p_l901_5009d65922_3._value if not local_t2p_l901_5009d65922_3._state else local_t2p_l901_5009d65922_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629, unit_51fda80c043a, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629 = True
    try:
        value_5 = local_t2p_l898_3a443874b5_0
        value_6 = local_t2p_l899_4fde799f57_1
        value_7 = local_t2p_l900_89fe1ccc52_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l901_5009d65922_3
        value_10 = _Cell(value_9)
        value_11 = unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_ct_538f97e4e8(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_490120d1ca = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_490120d1ca(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_490120d1ca"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_490120d1ca, unit_74c57addc6ff
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_490120d1ca:
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_490120d1ca = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
