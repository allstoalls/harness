# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2(state, local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2"
    if not _by_value:
        local_t2p_l170_ee05324780_0 = local_t2p_l170_ee05324780_0._value if not local_t2p_l170_ee05324780_0._state else local_t2p_l170_ee05324780_0.get()
        local_t2p_l171_a234491217_1 = local_t2p_l171_a234491217_1._value if not local_t2p_l171_a234491217_1._state else local_t2p_l171_a234491217_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2 = True
    try:
        value_3 = local_t2p_l171_a234491217_1
        value_4 = local_t2p_l171_a234491217_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l170_ee05324780_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_0 = local_t2p_l398_6356d2a8f4_0._value if not local_t2p_l398_6356d2a8f4_0._state else local_t2p_l398_6356d2a8f4_0.get()
        local_t2p_l399_3667e9a70a_1 = local_t2p_l399_3667e9a70a_1._value if not local_t2p_l399_3667e9a70a_1._state else local_t2p_l399_3667e9a70a_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc, unit_a28d0c353178, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc = True
    try:
        value_3 = local_t2p_l399_3667e9a70a_1
        value_4 = local_t2p_l399_3667e9a70a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l398_6356d2a8f4_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185(state, local_t2p_l400_502dc902b0_0, local_t2p_l401_708029a851_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185"
    if not _by_value:
        local_t2p_l400_502dc902b0_0 = local_t2p_l400_502dc902b0_0._value if not local_t2p_l400_502dc902b0_0._state else local_t2p_l400_502dc902b0_0.get()
        local_t2p_l401_708029a851_1 = local_t2p_l401_708029a851_1._value if not local_t2p_l401_708029a851_1._state else local_t2p_l401_708029a851_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185 = True
    try:
        value_3 = local_t2p_l401_708029a851_1
        value_4 = local_t2p_l401_708029a851_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l402_f15f260e94_5 = value_5
        value_7 = local_t2p_l402_f15f260e94_5
        value_8 = "init"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l403_6b35d8057f_10 = value_10
        value_12 = local_t2p_l402_f15f260e94_5
        value_13 = local_t2p_l403_6b35d8057f_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l404_5f22ac6c13_14 = value_14
        value_16 = local_t2p_l404_5f22ac6c13_14
        value_17 = local_t2p_l402_f15f260e94_5
        value_18 = local_t2p_l403_6b35d8057f_10
        value_19 = _Vector([], 0)
        local_t2p_l405_1e5446f27f_19 = _Cell(value_19)
        value_21 = local_t2p_l405_1e5446f27f_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_24, True)
        value_26 = local_t2p_l401_708029a851_1
        value_27 = local_t2p_l400_502dc902b0_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc(state, capture0, _Cell(argument1))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_2fe9dae8fc), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc(state, local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc"
    if not _by_value:
        local_t2p_l793_344a959441_0 = local_t2p_l793_344a959441_0._value if not local_t2p_l793_344a959441_0._state else local_t2p_l793_344a959441_0.get()
        local_t2p_l794_27b0d47a26_1 = local_t2p_l794_27b0d47a26_1._value if not local_t2p_l794_27b0d47a26_1._state else local_t2p_l794_27b0d47a26_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc, unit_02bafc4f24fa, unit_5050791fda55, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc = True
    try:
        value_3 = local_t2p_l794_27b0d47a26_1
        value_4 = local_t2p_l793_344a959441_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_29eadc7dad), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_3, value_9, True)
        value_11 = local_t2p_l794_27b0d47a26_1
        value_12 = local_t2p_l793_344a959441_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd(state, local_t2p_l802_ff0ab0d4d6_0, local_t2p_l803_d977491218_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd"
    if not _by_value:
        local_t2p_l803_d977491218_1 = local_t2p_l803_d977491218_1._value if not local_t2p_l803_d977491218_1._state else local_t2p_l803_d977491218_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd = True
    try:
        value_3 = local_t2p_l803_d977491218_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3"
    if not _by_value:
        local_t2p_l818_9c61db4393_0 = local_t2p_l818_9c61db4393_0._value if not local_t2p_l818_9c61db4393_0._state else local_t2p_l818_9c61db4393_0.get()
        local_t2p_l819_ac1b72ef0e_1 = local_t2p_l819_ac1b72ef0e_1._value if not local_t2p_l819_ac1b72ef0e_1._state else local_t2p_l819_ac1b72ef0e_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3, unit_5050791fda55, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3 = True
    try:
        value_3 = local_t2p_l819_ac1b72ef0e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "loader", True)
        local_t2p_l820_155c17c366_5 = value_5
        value_7 = local_t2p_l820_155c17c366_5
        value_8 = "showLog"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l821_1fd1a58e33_10 = value_10
        value_12 = local_t2p_l820_155c17c366_5
        value_13 = local_t2p_l821_1fd1a58e33_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l822_2e65f76d5d_14 = value_14
        value_16 = local_t2p_l822_2e65f76d5d_14
        value_17 = local_t2p_l820_155c17c366_5
        value_18 = local_t2p_l821_1fd1a58e33_10
        value_19 = local_t2p_l819_ac1b72ef0e_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = "apply"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_21, value_24], 2)
        local_t2p_l823_f61a35aebc_25 = _Cell(value_25)
        value_27 = local_t2p_l823_f61a35aebc_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l819_ac1b72ef0e_1
        value_32 = local_t2p_l818_9c61db4393_0
        value_33 = _Cell(value_32)
        def value_34(capture0):
            def invoke(argument1):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9(state, capture0, _Cell(argument1))
            def clone():
                value_35 = capture0._value if not capture0._state else capture0.get()
                value_36 = _Cell(value_35)
                return value_34(value_36)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_6e89c280f9), (state, capture0,))
        value_37 = value_34(value_33)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c(state, local_t2p_l841_64d3f155f0_0, local_t2p_l842_6642327029_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c"
    if not _by_value:
        local_t2p_l841_64d3f155f0_0 = local_t2p_l841_64d3f155f0_0._value if not local_t2p_l841_64d3f155f0_0._state else local_t2p_l841_64d3f155f0_0.get()
        local_t2p_l842_6642327029_1 = local_t2p_l842_6642327029_1._value if not local_t2p_l842_6642327029_1._state else local_t2p_l842_6642327029_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c = True
    try:
        value_3 = local_t2p_l842_6642327029_1
        value_4 = local_t2p_l841_64d3f155f0_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 0.0, True)
        return None
    except _Return as returned:
        return returned.value
