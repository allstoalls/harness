# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, local_t2p_l298_485020c907_2, local_t2p_l299_75376850f1_3, local_t2p_l300_5837fcac6d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99"
    if not _by_value:
        local_t2p_l296_e9b6d1fa5b_0 = local_t2p_l296_e9b6d1fa5b_0._value if not local_t2p_l296_e9b6d1fa5b_0._state else local_t2p_l296_e9b6d1fa5b_0.get()
        local_t2p_l297_2848b409cc_1 = local_t2p_l297_2848b409cc_1._value if not local_t2p_l297_2848b409cc_1._state else local_t2p_l297_2848b409cc_1.get()
        local_t2p_l298_485020c907_2 = local_t2p_l298_485020c907_2._value if not local_t2p_l298_485020c907_2._state else local_t2p_l298_485020c907_2.get()
        local_t2p_l300_5837fcac6d_4 = local_t2p_l300_5837fcac6d_4._value if not local_t2p_l300_5837fcac6d_4._state else local_t2p_l300_5837fcac6d_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99, unit_486a33170457, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99 = True
    try:
        value_6 = local_t2p_l296_e9b6d1fa5b_0
        value_7 = local_t2p_l300_5837fcac6d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l297_2848b409cc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l298_485020c907_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l300_5837fcac6d_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l300_5837fcac6d_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l300_5837fcac6d_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = local_t2p_l300_5837fcac6d_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 3.0, True)
        value_21 = unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163(state, local_t2p_l432_a407c87dff_0, local_t2p_l433_9754cc4ce1_1, local_t2p_l434_82ee72bd7a_2, local_t2p_l435_db9aa165d2_3, local_t2p_l436_f9299e6a57_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163"
    if not _by_value:
        local_t2p_l432_a407c87dff_0 = local_t2p_l432_a407c87dff_0._value if not local_t2p_l432_a407c87dff_0._state else local_t2p_l432_a407c87dff_0.get()
        local_t2p_l433_9754cc4ce1_1 = local_t2p_l433_9754cc4ce1_1._value if not local_t2p_l433_9754cc4ce1_1._state else local_t2p_l433_9754cc4ce1_1.get()
        local_t2p_l434_82ee72bd7a_2 = local_t2p_l434_82ee72bd7a_2._value if not local_t2p_l434_82ee72bd7a_2._state else local_t2p_l434_82ee72bd7a_2.get()
        local_t2p_l435_db9aa165d2_3 = local_t2p_l435_db9aa165d2_3._value if not local_t2p_l435_db9aa165d2_3._state else local_t2p_l435_db9aa165d2_3.get()
        local_t2p_l436_f9299e6a57_4 = local_t2p_l436_f9299e6a57_4._value if not local_t2p_l436_f9299e6a57_4._state else local_t2p_l436_f9299e6a57_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163, unit_17c2fe8cd71e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163 = True
    try:
        value_6 = local_t2p_l436_f9299e6a57_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "store", True)
        value_9 = local_t2p_l434_82ee72bd7a_2
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "isolate", True)
        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_8, value_11, True, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = local_t2p_l436_f9299e6a57_4
        value_16 = local_t2p_l432_a407c87dff_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l433_9754cc4ce1_1
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l434_82ee72bd7a_2
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l435_db9aa165d2_3
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                value_27 = _Cell(value_26)
                value_28 = capture1._value if not capture1._state else capture1.get()
                value_29 = _Cell(value_28)
                value_30 = capture2._value if not capture2._state else capture2.get()
                value_31 = _Cell(value_30)
                value_32 = capture3._value if not capture3._state else capture3.get()
                value_33 = _Cell(value_32)
                return value_24(value_27, value_29, value_31, value_33)
            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372), (state, capture0, capture1, capture2, capture3,))
        value_34 = value_24(value_17, value_19, value_21, value_23)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3, local_t2p_l446_a340583acc_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864"
    if not _by_value:
        local_t2p_l442_981916214f_0 = local_t2p_l442_981916214f_0._value if not local_t2p_l442_981916214f_0._state else local_t2p_l442_981916214f_0.get()
        local_t2p_l443_7cdff1acde_1 = local_t2p_l443_7cdff1acde_1._value if not local_t2p_l443_7cdff1acde_1._state else local_t2p_l443_7cdff1acde_1.get()
        local_t2p_l444_0c7325cf67_2 = local_t2p_l444_0c7325cf67_2._value if not local_t2p_l444_0c7325cf67_2._state else local_t2p_l444_0c7325cf67_2.get()
        local_t2p_l445_8af2c7bced_3 = local_t2p_l445_8af2c7bced_3._value if not local_t2p_l445_8af2c7bced_3._state else local_t2p_l445_8af2c7bced_3.get()
        local_t2p_l446_a340583acc_4 = local_t2p_l446_a340583acc_4._value if not local_t2p_l446_a340583acc_4._state else local_t2p_l446_a340583acc_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_af5f5a333bcf, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864 = True
    try:
        value_6 = local_t2p_l446_a340583acc_4
        value_7 = local_t2p_l446_a340583acc_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "store", True)
        value_10 = local_t2p_l444_0c7325cf67_2
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "isolate", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_12, True)
        value_14 = local_t2p_l444_0c7325cf67_2
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_18, True)
        value_20 = local_t2p_l446_a340583acc_4
        value_21 = local_t2p_l442_981916214f_0
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l443_7cdff1acde_1
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l444_0c7325cf67_2
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l445_8af2c7bced_3
        value_28 = _Cell(value_27)
        def value_29(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                value_32 = _Cell(value_31)
                value_33 = capture1._value if not capture1._state else capture1.get()
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _Cell(value_35)
                value_37 = capture3._value if not capture3._state else capture3.get()
                value_38 = _Cell(value_37)
                return value_29(value_32, value_34, value_36, value_38)
            return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065), (state, capture0, capture1, capture2, capture3,))
        value_39 = value_29(value_22, value_24, value_26, value_28)
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce(state, local_t2p_l546_a6850d7b55_0, local_t2p_l547_9596fa1b52_1, local_t2p_l548_ea772ff224_2, local_t2p_l549_ee579b0f4e_3, local_t2p_l550_f2642d36b1_4, local_t2p_l551_4aa9d21e64_5, local_t2p_l552_26016538c9_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce"
    if not _by_value:
        local_t2p_l547_9596fa1b52_1 = local_t2p_l547_9596fa1b52_1._value if not local_t2p_l547_9596fa1b52_1._state else local_t2p_l547_9596fa1b52_1.get()
        local_t2p_l551_4aa9d21e64_5 = local_t2p_l551_4aa9d21e64_5._value if not local_t2p_l551_4aa9d21e64_5._state else local_t2p_l551_4aa9d21e64_5.get()
        local_t2p_l552_26016538c9_6 = local_t2p_l552_26016538c9_6._value if not local_t2p_l552_26016538c9_6._state else local_t2p_l552_26016538c9_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce = True
    try:
        value_8 = local_t2p_l551_4aa9d21e64_5
        value_9 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, "symbols", "symbols", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "isolate", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_11, True)
        value_13 = local_t2p_l552_26016538c9_6
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_12, value_13, True)
        value_15 = local_t2p_l547_9596fa1b52_1
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "ctx", True)
        value_17 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_17, "symbols", "symbols", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "isolate", True)
        value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_16, value_19, True)
        value_21 = local_t2p_l552_26016538c9_6
        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd(state, local_t2p_l553_2a47907632_0, local_t2p_l554_0f472eb6b2_1, local_t2p_l555_dfdcbc3755_2, local_t2p_l556_15b400df29_3, local_t2p_l557_e2803761bd_4, local_t2p_l558_a50ee4c0e6_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd"
    if not _by_value:
        local_t2p_l553_2a47907632_0 = local_t2p_l553_2a47907632_0._value if not local_t2p_l553_2a47907632_0._state else local_t2p_l553_2a47907632_0.get()
        local_t2p_l554_0f472eb6b2_1 = local_t2p_l554_0f472eb6b2_1._value if not local_t2p_l554_0f472eb6b2_1._state else local_t2p_l554_0f472eb6b2_1.get()
        local_t2p_l555_dfdcbc3755_2 = local_t2p_l555_dfdcbc3755_2._value if not local_t2p_l555_dfdcbc3755_2._state else local_t2p_l555_dfdcbc3755_2.get()
        local_t2p_l556_15b400df29_3 = local_t2p_l556_15b400df29_3._value if not local_t2p_l556_15b400df29_3._state else local_t2p_l556_15b400df29_3.get()
        local_t2p_l558_a50ee4c0e6_5 = local_t2p_l558_a50ee4c0e6_5._value if not local_t2p_l558_a50ee4c0e6_5._state else local_t2p_l558_a50ee4c0e6_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd = True
    try:
        value_7 = local_t2p_l553_2a47907632_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l554_0f472eb6b2_1
        value_10 = local_t2p_l558_a50ee4c0e6_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l555_dfdcbc3755_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l556_15b400df29_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l558_a50ee4c0e6_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l558_a50ee4c0e6_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = fn_vendor_cordis_src_reflect_ts_t2p_fn_1551_47f3dbc9ce(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27(state, local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27"
    if not _by_value:
        local_t2p_l559_2c535902bc_0 = local_t2p_l559_2c535902bc_0._value if not local_t2p_l559_2c535902bc_0._state else local_t2p_l559_2c535902bc_0.get()
        local_t2p_l560_5d6fc149fa_1 = local_t2p_l560_5d6fc149fa_1._value if not local_t2p_l560_5d6fc149fa_1._state else local_t2p_l560_5d6fc149fa_1.get()
        local_t2p_l562_5ff29ab6b7_3 = local_t2p_l562_5ff29ab6b7_3._value if not local_t2p_l562_5ff29ab6b7_3._state else local_t2p_l562_5ff29ab6b7_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27, unit_3d0c4d3b503e, unit_486a33170457, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27 = True
    try:
        value_5 = local_t2p_l562_5ff29ab6b7_3
        local_t2p_l563_4270d02cdb_5 = value_5
        value_7 = local_t2p_l563_4270d02cdb_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = local_t2p_l559_2c535902bc_0
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l560_5d6fc149fa_1
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                    value_20 = _Cell(value_19)
                    return value_15(value_17, value_20)
                return _Function(fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd, invoke, clone, state._function_code(fn_vendor_cordis_src_reflect_ts_t2p_call_15_7aa411e9fd), (state, capture0, capture1,))
            value_21 = value_15(value_12, value_14)
            value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_21, True)
            value_10 = value_22
        else:
            value_23 = local_t2p_l563_4270d02cdb_5
            value_10 = value_23
        value_24 = value_10
        local_t2p_l564_efa1141083_24 = value_24
        value_26 = local_t2p_l561_b018810c9d_2._value if not local_t2p_l561_b018810c9d_2._state else local_t2p_l561_b018810c9d_2.get()
        local_t2p_l565_579a05e406_26 = value_26
        value_28 = local_t2p_l565_579a05e406_26
        value_29 = "map"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l566_9f1d9cc683_31 = value_31
        value_33 = local_t2p_l565_579a05e406_26
        value_34 = local_t2p_l566_9f1d9cc683_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l567_87123bd059_35 = value_35
        value_37 = local_t2p_l567_87123bd059_35
        value_38 = local_t2p_l565_579a05e406_26
        value_39 = local_t2p_l566_9f1d9cc683_31
        value_40 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_40, "normalizeServiceName", "normalizeServiceName", True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l568_4d938ee070_43 = _Cell(value_43)
        value_45 = local_t2p_l568_4d938ee070_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_46, True)
        value_48 = value_47
        local_t2p_l569_e4066fede4_48 = value_48
        value_50 = local_t2p_l569_e4066fede4_48
        local_t2p_l561_b018810c9d_2._value = value_50
        local_t2p_l561_b018810c9d_2._state = 0
        value_51 = local_t2p_l569_e4066fede4_48
        value_52 = value_51
        value_53 = value_52
        value_54 = local_t2p_l560_5d6fc149fa_1
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "ctx", True)
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "registry", True)
        local_t2p_l570_031a6232cd_56 = value_56
        value_58 = local_t2p_l570_031a6232cd_56
        value_59 = "values"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l571_1d9b267f7c_61 = value_61
        value_63 = local_t2p_l570_031a6232cd_56
        value_64 = local_t2p_l571_1d9b267f7c_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l572_9c6a68fa26_65 = value_65
        value_67 = local_t2p_l572_9c6a68fa26_65
        value_68 = local_t2p_l570_031a6232cd_56
        value_69 = local_t2p_l571_1d9b267f7c_61
        value_70 = _Vector([], 0)
        local_t2p_l573_faea95a5e7_70 = _Cell(value_70)
        value_72 = local_t2p_l573_faea95a5e7_70
        value_73 = value_72
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_73, True)
        value_75 = value_74
        value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_75, True)
        local_t2p_l574_0796ad2be3_76 = value_76
        value_78 = local_t2p_l574_0796ad2be3_76
        value_79 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_78, 0.0, True)
        local_t2p_l575_47f4bb310b_79 = value_79
        value_81 = None
        try:
            try:
                while True:
                    value_83 = local_t2p_l575_47f4bb310b_79
                    value_84 = value_83 >= 0.0
                    value_85 = value_84
                    if not value_85:
                        break
                    try:
                        def value_86():
                            nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l575_47f4bb310b_79
                            value_87 = local_t2p_l574_0796ad2be3_76
                            value_88 = local_t2p_l575_47f4bb310b_79
                            value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_87, value_88, True)
                            local_t2p_l576_40d0b7954d_89 = value_89
                            value_91 = local_t2p_l576_40d0b7954d_89
                            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "fibers", True)
                            value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_92, True)
                            local_t2p_l577_ad277bd12b_93 = value_93
                            value_95 = local_t2p_l577_ad277bd12b_93
                            value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_95, 0.0, True)
                            local_t2p_l578_3cf192e1e4_96 = value_96
                            value_98 = None
                            try:
                                try:
                                    while True:
                                        value_100 = local_t2p_l578_3cf192e1e4_96
                                        value_101 = value_100 >= 0.0
                                        value_102 = value_101
                                        if not value_102:
                                            break
                                        try:
                                            value_103 = local_t2p_l577_ad277bd12b_93
                                            value_104 = local_t2p_l578_3cf192e1e4_96
                                            value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_103, value_104, True)
                                            local_t2p_l579_5663c96628_105 = value_105
                                            value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hasUpdate", True, True)
                                            local_t2p_l580_2e3b90f1e5_107 = value_107
                                            value_109 = local_t2p_l580_2e3b90f1e5_107
                                            value_110 = False
                                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                                            value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_111, True)
                                            def value_113():
                                                nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l575_47f4bb310b_79, local_t2p_l578_3cf192e1e4_96
                                                value_114 = local_t2p_l561_b018810c9d_2._value if not local_t2p_l561_b018810c9d_2._state else local_t2p_l561_b018810c9d_2.get()
                                                value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_114, True)
                                                local_t2p_l581_a21ccbd132_115 = value_115
                                                value_117 = local_t2p_l581_a21ccbd132_115
                                                value_118 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_117, 0.0, True)
                                                local_t2p_l582_9d7e92cd4c_118 = value_118
                                                value_120 = None
                                                try:
                                                    try:
                                                        while True:
                                                            value_122 = local_t2p_l582_9d7e92cd4c_118
                                                            value_123 = value_122 >= 0.0
                                                            value_124 = value_123
                                                            if not value_124:
                                                                break
                                                            try:
                                                                value_125 = local_t2p_l581_a21ccbd132_115
                                                                value_126 = local_t2p_l582_9d7e92cd4c_118
                                                                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_125, value_126, True)
                                                                value_128 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_127, True)
                                                                local_t2p_l583_86a49d153c_128 = value_128
                                                                value_130 = local_t2p_l579_5663c96628_105
                                                                value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "inject", True)
                                                                value_132 = local_t2p_l583_86a49d153c_128
                                                                value_133 = value_132
                                                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                                                                value_135 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_131, value_134, True)
                                                                value_136 = value_135
                                                                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                                                                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_137, True)
                                                                value_139 = not (value_138)
                                                                value_140 = value_139
                                                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
                                                                value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_141, True)
                                                                if value_142:
                                                                    raise _Continue()
                                                                else:
                                                                    pass
                                                                value_143 = local_t2p_l564_efa1141083_24
                                                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                value_145 = local_t2p_l579_5663c96628_105
                                                                value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_145, "ctx", True)
                                                                value_147 = _Cell(value_146)
                                                                value_148 = local_t2p_l583_86a49d153c_128
                                                                value_149 = value_148
                                                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                                                value_151 = _Cell(value_150)
                                                                value_152 = _Vector([value_147, value_151], 2)
                                                                local_t2p_l584_57f02854f9_152 = _Cell(value_152)
                                                                value_154 = local_t2p_l584_57f02854f9_152
                                                                value_155 = value_154
                                                                value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_143, value_144, value_155, "filter", True, True)
                                                                value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_156, True)
                                                                value_158 = not (value_157)
                                                                value_159 = value_158
                                                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                                                                value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
                                                                if value_161:
                                                                    raise _Continue()
                                                                else:
                                                                    pass
                                                                value_162 = True
                                                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                                                                local_t2p_l585_ac66cdd81c_163 = value_163
                                                                value_165 = local_t2p_l580_2e3b90f1e5_107
                                                                value_166 = local_t2p_l585_ac66cdd81c_163
                                                                value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_165, value_166, True)
                                                                value_168 = local_t2p_l585_ac66cdd81c_163
                                                                value_169 = value_168
                                                                value_170 = value_169
                                                                value_171 = local_t2p_l579_5663c96628_105
                                                                local_t2p_l586_d888c7611e_171 = value_171
                                                                value_173 = local_t2p_l586_d888c7611e_171
                                                                value_174 = "_checkImpl"
                                                                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                                                value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_173, value_175, True)
                                                                local_t2p_l587_ef53ba7415_176 = value_176
                                                                value_178 = local_t2p_l586_d888c7611e_171
                                                                value_179 = local_t2p_l587_ef53ba7415_176
                                                                value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_178, value_179, True)
                                                                local_t2p_l588_bc059e6636_180 = value_180
                                                                value_182 = local_t2p_l588_bc059e6636_180
                                                                value_183 = local_t2p_l586_d888c7611e_171
                                                                value_184 = local_t2p_l587_ef53ba7415_176
                                                                value_185 = local_t2p_l583_86a49d153c_128
                                                                value_186 = value_185
                                                                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                                                value_188 = _Cell(value_187)
                                                                value_189 = _Vector([value_188], 1)
                                                                local_t2p_l589_4a5b73129b_189 = _Cell(value_189)
                                                                value_191 = local_t2p_l589_4a5b73129b_189
                                                                value_192 = value_191
                                                                value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_182, value_183, value_184, value_192, True)
                                                                value_194 = value_193
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                value_195 = local_t2p_l581_a21ccbd132_115
                                                                value_196 = local_t2p_l582_9d7e92cd4c_118
                                                                value_197 = value_196 + 1.0
                                                                value_198 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_195, value_197, True)
                                                                local_t2p_l582_9d7e92cd4c_118 = value_198
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                    except _Thrown as value_121:
                                                        if value_121.type_key == "_exception_e18b50ad06c684":
                                                            local_t2p_l590_c8a82b8591_198 = _Cell(value_121.value)
                                                            value_200 = None
                                                            try:
                                                                try:
                                                                    value_202 = local_t2p_l581_a21ccbd132_115
                                                                    value_203 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_202, True)
                                                                except _Thrown as value_201:
                                                                    if value_201.type_key == "_exception_e18b50ad06c684":
                                                                        local_t2p_l591_f4ccb114d8_203 = _Cell(value_201.value)
                                                                    else:
                                                                        raise
                                                            except BaseException as value_201:
                                                                value_200 = value_201
                                                            if not isinstance(value_200, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_200):
                                                                        pass
                                                                except BaseException as value_201:
                                                                    value_200 = value_201
                                                            if value_200 is not None:
                                                                raise value_200
                                                            value_205 = local_t2p_l590_c8a82b8591_198._value if not local_t2p_l590_c8a82b8591_198._state else local_t2p_l590_c8a82b8591_198.get()
                                                            raise _Thrown("_exception_e18b50ad06c684", value_205, True)
                                                        else:
                                                            raise
                                                except BaseException as value_121:
                                                    value_120 = value_121
                                                if not isinstance(value_120, (_Exit, _Abort)):
                                                    try:
                                                        with _Unwinding(state, value_120):
                                                            value_206 = local_t2p_l581_a21ccbd132_115
                                                            value_207 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_206, True)
                                                    except BaseException as value_121:
                                                        value_120 = value_121
                                                if value_120 is not None:
                                                    raise value_120
                                            value_113()
                                            value_208 = local_t2p_l580_2e3b90f1e5_107
                                            value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208, True)
                                            value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_209, True)
                                            value_211 = not (value_210)
                                            value_212 = value_211
                                            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_212,))
                                            value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_213, True)
                                            if value_214:
                                                def value_215():
                                                    nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l575_47f4bb310b_79, local_t2p_l578_3cf192e1e4_96
                                                    raise _Continue()
                                                value_215()
                                            else:
                                                pass
                                            def value_216():
                                                nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l575_47f4bb310b_79, local_t2p_l578_3cf192e1e4_96
                                                value_217 = local_t2p_l579_5663c96628_105
                                                local_t2p_l592_8741627745_217 = value_217
                                                value_219 = local_t2p_l592_8741627745_217
                                                value_220 = "_refresh"
                                                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                                                value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_219, value_221, True)
                                                local_t2p_l593_49880a0aff_222 = value_222
                                                value_224 = local_t2p_l592_8741627745_217
                                                value_225 = local_t2p_l593_49880a0aff_222
                                                value_226 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_224, value_225, True)
                                                local_t2p_l594_2eb9e74e20_226 = value_226
                                                value_228 = local_t2p_l594_2eb9e74e20_226
                                                value_229 = local_t2p_l592_8741627745_217
                                                value_230 = local_t2p_l593_49880a0aff_222
                                                value_231 = _Vector([], 0)
                                                local_t2p_l595_702cd2a90c_231 = _Cell(value_231)
                                                value_233 = local_t2p_l595_702cd2a90c_231
                                                value_234 = value_233
                                                value_235 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_228, value_229, value_230, value_234, True)
                                                value_236 = value_235
                                                return value_236
                                            value_237 = value_216()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_238 = local_t2p_l577_ad277bd12b_93
                                            value_239 = local_t2p_l578_3cf192e1e4_96
                                            value_240 = value_239 + 1.0
                                            value_241 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_238, value_240, True)
                                            local_t2p_l578_3cf192e1e4_96 = value_241
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                except _Thrown as value_99:
                                    if value_99.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l596_a29b823e1a_241 = _Cell(value_99.value)
                                        value_243 = None
                                        try:
                                            try:
                                                def value_245():
                                                    nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l575_47f4bb310b_79, local_t2p_l578_3cf192e1e4_96
                                                    value_246 = local_t2p_l577_ad277bd12b_93
                                                    value_247 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_246, True)
                                                value_245()
                                            except _Thrown as value_244:
                                                if value_244.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l597_1c17ea01e4_247 = _Cell(value_244.value)
                                                else:
                                                    raise
                                        except BaseException as value_244:
                                            value_243 = value_244
                                        if not isinstance(value_243, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_243):
                                                    pass
                                            except BaseException as value_244:
                                                value_243 = value_244
                                        if value_243 is not None:
                                            raise value_243
                                        value_249 = local_t2p_l596_a29b823e1a_241._value if not local_t2p_l596_a29b823e1a_241._state else local_t2p_l596_a29b823e1a_241.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_249, True)
                                    else:
                                        raise
                            except BaseException as value_99:
                                value_98 = value_99
                            if not isinstance(value_98, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_98):
                                        value_250 = local_t2p_l577_ad277bd12b_93
                                        value_251 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_250, True)
                                except BaseException as value_99:
                                    value_98 = value_99
                            if value_98 is not None:
                                raise value_98
                        value_86()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_252():
                            nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l575_47f4bb310b_79
                            value_253 = local_t2p_l574_0796ad2be3_76
                            value_254 = local_t2p_l575_47f4bb310b_79
                            value_255 = value_254 + 1.0
                            value_256 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_253, value_255, True)
                            local_t2p_l575_47f4bb310b_79 = value_256
                        value_252()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_82:
                if value_82.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l598_9c43c683aa_256 = _Cell(value_82.value)
                    value_258 = None
                    try:
                        try:
                            def value_260():
                                nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l575_47f4bb310b_79
                                value_261 = local_t2p_l574_0796ad2be3_76
                                value_262 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_261, True)
                            value_260()
                        except _Thrown as value_259:
                            if value_259.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l599_5709d435a3_262 = _Cell(value_259.value)
                            else:
                                raise
                    except BaseException as value_259:
                        value_258 = value_259
                    if not isinstance(value_258, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_258):
                                pass
                        except BaseException as value_259:
                            value_258 = value_259
                    if value_258 is not None:
                        raise value_258
                    value_264 = local_t2p_l598_9c43c683aa_256._value if not local_t2p_l598_9c43c683aa_256._state else local_t2p_l598_9c43c683aa_256.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_264, True)
                else:
                    raise
        except BaseException as value_82:
            value_81 = value_82
        if not isinstance(value_81, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_81):
                    value_265 = local_t2p_l574_0796ad2be3_76
                    value_266 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_265, True)
            except BaseException as value_82:
                value_81 = value_82
        if value_81 is not None:
            raise value_81
        value_267 = local_t2p_l561_b018810c9d_2._value if not local_t2p_l561_b018810c9d_2._state else local_t2p_l561_b018810c9d_2.get()
        value_268 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_267, True)
        local_t2p_l600_fe6a3b0fe8_268 = value_268
        value_270 = local_t2p_l600_fe6a3b0fe8_268
        value_271 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_270, 0.0, True)
        local_t2p_l601_17bd24895f_271 = value_271
        value_273 = None
        try:
            try:
                while True:
                    value_275 = local_t2p_l601_17bd24895f_271
                    value_276 = value_275 >= 0.0
                    value_277 = value_276
                    if not value_277:
                        break
                    try:
                        def value_278():
                            nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l601_17bd24895f_271
                            value_279 = local_t2p_l600_fe6a3b0fe8_268
                            value_280 = local_t2p_l601_17bd24895f_271
                            value_281 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_279, value_280, True)
                            value_282 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_281, True)
                            local_t2p_l602_35ad8f350d_282 = value_282
                            value_284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
                            local_t2p_l603_659002e41b_284 = value_284
                            value_286 = local_t2p_l603_659002e41b_284
                            value_287 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l604_5c73495b6a_287 = value_287
                            value_289 = local_t2p_l604_5c73495b6a_287
                            value_290 = "create"
                            value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                            value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_289, value_291, True)
                            local_t2p_l605_f3210bc4db_292 = value_292
                            value_294 = local_t2p_l604_5c73495b6a_287
                            value_295 = local_t2p_l605_f3210bc4db_292
                            value_296 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_294, value_295, True)
                            local_t2p_l606_548bfca67e_296 = value_296
                            value_298 = local_t2p_l606_548bfca67e_296
                            value_299 = local_t2p_l604_5c73495b6a_287
                            value_300 = local_t2p_l605_f3210bc4db_292
                            value_301 = local_t2p_l560_5d6fc149fa_1
                            value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_301, "ctx", True)
                            value_303 = _Cell(value_302)
                            value_304 = _Vector([value_303], 1)
                            local_t2p_l607_d1388aeabe_304 = _Cell(value_304)
                            value_306 = local_t2p_l607_d1388aeabe_304
                            value_307 = value_306
                            value_308 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_298, value_299, value_300, value_307, True)
                            value_309 = value_308
                            value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_286, value_309, True)
                            value_311 = local_t2p_l603_659002e41b_284
                            value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311, True)
                            local_t2p_l608_0813a5c274_312 = value_312
                            value_314 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                            value_314 = value_314._value if not value_314._state else value_314.get()
                            value_315 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_314, "symbols", "symbols", True)
                            value_316 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_315, "filter", True)
                            local_t2p_l609_8eb6f84026_316 = value_316
                            value_318 = local_t2p_l559_2c535902bc_0
                            value_319 = _Cell(value_318)
                            value_320 = local_t2p_l564_efa1141083_24
                            value_321 = _Cell(value_320)
                            value_322 = local_t2p_l602_35ad8f350d_282
                            value_323 = _Cell(value_322)
                            def value_324(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_325 = capture0._value if not capture0._state else capture0.get()
                                    value_326 = _Cell(value_325)
                                    value_327 = capture1._value if not capture1._state else capture1.get()
                                    value_328 = _storage._copy_e18b50ad06c684(value_327, True)
                                    value_329 = _Cell(value_328)
                                    value_330 = capture2._value if not capture2._state else capture2.get()
                                    value_331 = _Cell(value_330)
                                    return value_324(value_326, value_329, value_331)
                                return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c), (state, capture0, capture1, capture2,))
                            value_332 = value_324(value_319, value_321, value_323)
                            value_333 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_332, True)
                            local_t2p_l610_8fcb7e5587_333 = value_333
                            value_335 = local_t2p_l608_0813a5c274_312
                            value_336 = local_t2p_l609_8eb6f84026_316
                            value_337 = local_t2p_l610_8fcb7e5587_333
                            value_338 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_335, value_336, value_337, True, True)
                            value_339 = local_t2p_l610_8fcb7e5587_333
                            value_340 = value_339
                            value_341 = value_340
                            value_342 = local_t2p_l560_5d6fc149fa_1
                            value_343 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_342, "ctx", True)
                            value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_343, "events", True)
                            local_t2p_l611_023b6f0a0f_344 = value_344
                            value_346 = local_t2p_l611_023b6f0a0f_344
                            value_347 = "emit"
                            value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                            value_349 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_346, value_348, True)
                            local_t2p_l612_762577214f_349 = value_349
                            value_351 = local_t2p_l611_023b6f0a0f_344
                            value_352 = local_t2p_l612_762577214f_349
                            value_353 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_351, value_352, True)
                            local_t2p_l613_d8b1291d46_353 = value_353
                            value_355 = local_t2p_l613_d8b1291d46_353
                            value_356 = local_t2p_l611_023b6f0a0f_344
                            value_357 = local_t2p_l612_762577214f_349
                            value_358 = local_t2p_l603_659002e41b_284
                            value_359 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_358, True)
                            value_360 = _Cell(value_359)
                            value_361 = "internal/service"
                            value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                            value_363 = _Cell(value_362)
                            value_364 = local_t2p_l602_35ad8f350d_282
                            value_365 = value_364
                            value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_365,))
                            value_367 = _Cell(value_366)
                            value_368 = local_t2p_l560_5d6fc149fa_1
                            local_t2p_l614_a15f3c9119_368 = value_368
                            value_370 = local_t2p_l614_a15f3c9119_368
                            value_371 = "_getImpl"
                            value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                            value_373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_370, value_372, True)
                            local_t2p_l615_35d3ad9da5_373 = value_373
                            value_375 = local_t2p_l614_a15f3c9119_368
                            value_376 = local_t2p_l615_35d3ad9da5_373
                            value_377 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_375, value_376, True)
                            local_t2p_l616_95e6760c10_377 = value_377
                            value_379 = local_t2p_l616_95e6760c10_377
                            value_380 = local_t2p_l614_a15f3c9119_368
                            value_381 = local_t2p_l615_35d3ad9da5_373
                            value_382 = local_t2p_l602_35ad8f350d_282
                            value_383 = value_382
                            value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
                            value_385 = _Cell(value_384)
                            value_386 = False
                            value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_386,))
                            value_388 = _Cell(value_387)
                            value_389 = _Vector([value_385, value_388], 2)
                            local_t2p_l617_d121c3d9aa_389 = _Cell(value_389)
                            value_391 = local_t2p_l617_d121c3d9aa_389
                            value_392 = value_391
                            value_393 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_379, value_380, value_381, value_392, True)
                            value_394 = value_393
                            local_t2p_l618_d76d2823e2_394 = value_394
                            value_396 = local_t2p_l618_d76d2823e2_394
                            value_397 = value_396.tag
                            value_398 = value_397 == 0
                            value_399 = value_398
                            if not value_398:
                                value_400 = local_t2p_l618_d76d2823e2_394
                                value_401 = value_400.tag
                                value_402 = value_401 == 1
                                value_399 = value_402
                            if value_399:
                                value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_403 = value_404
                            else:
                                value_405 = local_t2p_l618_d76d2823e2_394
                                value_406 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_405, "value", True)
                                value_403 = value_406
                            value_407 = value_403
                            value_408 = _Cell(value_407)
                            value_409 = _Vector([value_360, value_363, value_367, value_408], 4)
                            local_t2p_l619_1075a75d17_409 = _Cell(value_409)
                            value_411 = local_t2p_l619_1075a75d17_409
                            value_412 = value_411
                            value_413 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_355, value_356, value_357, value_412, True)
                            value_414 = value_413
                        value_278()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_415():
                            nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l601_17bd24895f_271
                            value_416 = local_t2p_l600_fe6a3b0fe8_268
                            value_417 = local_t2p_l601_17bd24895f_271
                            value_418 = value_417 + 1.0
                            value_419 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_416, value_418, True)
                            local_t2p_l601_17bd24895f_271 = value_419
                        value_415()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_274:
                if value_274.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l620_e3a4465859_419 = _Cell(value_274.value)
                    value_421 = None
                    try:
                        try:
                            def value_423():
                                nonlocal local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l562_5ff29ab6b7_3, local_t2p_l601_17bd24895f_271
                                value_424 = local_t2p_l600_fe6a3b0fe8_268
                                value_425 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_424, True)
                            value_423()
                        except _Thrown as value_422:
                            if value_422.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l621_978a7447ec_425 = _Cell(value_422.value)
                            else:
                                raise
                    except BaseException as value_422:
                        value_421 = value_422
                    if not isinstance(value_421, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_421):
                                pass
                        except BaseException as value_422:
                            value_421 = value_422
                    if value_421 is not None:
                        raise value_421
                    value_427 = local_t2p_l620_e3a4465859_419._value if not local_t2p_l620_e3a4465859_419._state else local_t2p_l620_e3a4465859_419.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_427, True)
                else:
                    raise
        except BaseException as value_274:
            value_273 = value_274
        if not isinstance(value_273, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_273):
                    value_428 = local_t2p_l600_fe6a3b0fe8_268
                    value_429 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_428, True)
            except BaseException as value_274:
                value_273 = value_274
        if value_273 is not None:
            raise value_273
        value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_430)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652(state, local_t2p_l672_cebd02ed0f_0, local_t2p_l673_c96414d41c_1, local_t2p_l674_d1ce2788bf_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652"
    if not _by_value:
        local_t2p_l672_cebd02ed0f_0 = local_t2p_l672_cebd02ed0f_0._value if not local_t2p_l672_cebd02ed0f_0._state else local_t2p_l672_cebd02ed0f_0.get()
        local_t2p_l673_c96414d41c_1 = local_t2p_l673_c96414d41c_1._value if not local_t2p_l673_c96414d41c_1._state else local_t2p_l673_c96414d41c_1.get()
        local_t2p_l674_d1ce2788bf_2 = local_t2p_l674_d1ce2788bf_2._value if not local_t2p_l674_d1ce2788bf_2._state else local_t2p_l674_d1ce2788bf_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652, unit_51fda80c043a, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652 = True
    try:
        value_4 = local_t2p_l672_cebd02ed0f_0
        value_5 = local_t2p_l673_c96414d41c_1
        value_6 = local_t2p_l674_d1ce2788bf_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l674_d1ce2788bf_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb(state, value_4, value_5, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d"
    if not _by_value:
        local_t2p_l822_2e65f76d5d_4 = local_t2p_l822_2e65f76d5d_4._value if not local_t2p_l822_2e65f76d5d_4._state else local_t2p_l822_2e65f76d5d_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d = True
    try:
        value_6 = local_t2p_l822_2e65f76d5d_4
        value_7 = local_t2p_l822_2e65f76d5d_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "@t2:async:18151:18163:arrayPattern", True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_6, value_8, True)
        value_10 = local_t2p_l822_2e65f76d5d_4
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3, local_t2p_l857_d26d744a14_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1"
    if not _by_value:
        local_t2p_l853_a16b08583d_0 = local_t2p_l853_a16b08583d_0._value if not local_t2p_l853_a16b08583d_0._state else local_t2p_l853_a16b08583d_0.get()
        local_t2p_l854_15d1a88b43_1 = local_t2p_l854_15d1a88b43_1._value if not local_t2p_l854_15d1a88b43_1._state else local_t2p_l854_15d1a88b43_1.get()
        local_t2p_l855_9448e4b991_2 = local_t2p_l855_9448e4b991_2._value if not local_t2p_l855_9448e4b991_2._state else local_t2p_l855_9448e4b991_2.get()
        local_t2p_l856_5b0935ece8_3 = local_t2p_l856_5b0935ece8_3._value if not local_t2p_l856_5b0935ece8_3._state else local_t2p_l856_5b0935ece8_3.get()
        local_t2p_l857_d26d744a14_4 = local_t2p_l857_d26d744a14_4._value if not local_t2p_l857_d26d744a14_4._state else local_t2p_l857_d26d744a14_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1, unit_486a33170457, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1 = True
    try:
        value_6 = local_t2p_l857_d26d744a14_4
        value_7 = local_t2p_l857_d26d744a14_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, "getTarget_18015", value_8, True)
        value_10 = local_t2p_l857_d26d744a14_4
        value_11 = local_t2p_l853_a16b08583d_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l854_15d1a88b43_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l855_9448e4b991_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l856_5b0935ece8_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                return value_19(value_22, value_25, value_27, value_29)
            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8(state, local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2, local_t2p_l917_2f1829726b_3, local_t2p_l918_0317907e44_4, local_t2p_l919_656cf0cafa_5, local_t2p_l920_69fd72e8f7_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8"
    if not _by_value:
        local_t2p_l914_cc39e8f058_0 = local_t2p_l914_cc39e8f058_0._value if not local_t2p_l914_cc39e8f058_0._state else local_t2p_l914_cc39e8f058_0.get()
        local_t2p_l915_8f4ac80bf9_1 = local_t2p_l915_8f4ac80bf9_1._value if not local_t2p_l915_8f4ac80bf9_1._state else local_t2p_l915_8f4ac80bf9_1.get()
        local_t2p_l916_39a91f0ae6_2 = local_t2p_l916_39a91f0ae6_2._value if not local_t2p_l916_39a91f0ae6_2._state else local_t2p_l916_39a91f0ae6_2.get()
        local_t2p_l917_2f1829726b_3 = local_t2p_l917_2f1829726b_3._value if not local_t2p_l917_2f1829726b_3._state else local_t2p_l917_2f1829726b_3.get()
        local_t2p_l918_0317907e44_4 = local_t2p_l918_0317907e44_4._value if not local_t2p_l918_0317907e44_4._state else local_t2p_l918_0317907e44_4.get()
        local_t2p_l919_656cf0cafa_5 = local_t2p_l919_656cf0cafa_5._value if not local_t2p_l919_656cf0cafa_5._state else local_t2p_l919_656cf0cafa_5.get()
        local_t2p_l920_69fd72e8f7_6 = local_t2p_l920_69fd72e8f7_6._value if not local_t2p_l920_69fd72e8f7_6._state else local_t2p_l920_69fd72e8f7_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8, unit_9c1b629d12e9, unit_c99dae8318a7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8:
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8 = True
    try:
        value_8 = local_t2p_l918_0317907e44_4
        value_9 = local_t2p_l919_656cf0cafa_5
        value_10 = local_t2p_l920_69fd72e8f7_6
        value_11 = local_t2p_l914_cc39e8f058_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l915_8f4ac80bf9_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l916_39a91f0ae6_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l917_2f1829726b_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                return value_19(value_22, value_25, value_27, value_29)
            return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, value_8, value_9, value_10, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe = False
def fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe(state) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe"
    global _linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe, unit_238e0cd6cc14, unit_5f1acd6a945c, unit_7e146a847f0c, unit_b692c8740207, unit_c99dae8318a7, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe = True
    try:
        value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207(state)
            def clone():
                return value_2()
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693(state)
            def clone():
                return value_4()
            return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3(state)
            def clone():
                return value_8()
            return _Function(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3, invoke, clone, state._function_code(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3(state)
            def clone():
                return value_10()
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/reflect.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b = True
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
