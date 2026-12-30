# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc, unit_4ff413ae5149
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc = True
    try:
        value_4 = local_t2p_l93_bae8f70828_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l94_457d2acd90_1
        value_7 = unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0(state, local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0"
    if not _by_value:
        local_t2p_l324_b4cf9a5979_0 = local_t2p_l324_b4cf9a5979_0._value if not local_t2p_l324_b4cf9a5979_0._state else local_t2p_l324_b4cf9a5979_0.get()
        local_t2p_l325_70cef00322_1 = local_t2p_l325_70cef00322_1._value if not local_t2p_l325_70cef00322_1._state else local_t2p_l325_70cef00322_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0, unit_0562ff66fac8, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0 = True
    try:
        value_3 = local_t2p_l325_70cef00322_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "group_5563", "group", False, True)
        value_5 = local_t2p_l325_70cef00322_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "issues_5607", "issues", False, True)
        value_7 = local_t2p_l325_70cef00322_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "id_5734", "id", False, True)
        value_9 = local_t2p_l325_70cef00322_1
        value_10 = local_t2p_l324_b4cf9a5979_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1):
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4(state, capture0, _Cell(argument1))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9(state, local_t2p_l393_684f42a4bb_0, local_t2p_l394_ee865972b1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9"
    if not _by_value:
        local_t2p_l393_684f42a4bb_0 = local_t2p_l393_684f42a4bb_0._value if not local_t2p_l393_684f42a4bb_0._state else local_t2p_l393_684f42a4bb_0.get()
        local_t2p_l394_ee865972b1_1 = local_t2p_l394_ee865972b1_1._value if not local_t2p_l394_ee865972b1_1._state else local_t2p_l394_ee865972b1_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9 = True
    try:
        value_3 = local_t2p_l394_ee865972b1_1
        value_4 = local_t2p_l393_684f42a4bb_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d(state, local_t2p_l489_42336b02b8_0, local_t2p_l490_58e23165ad_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d"
    if not _by_value:
        local_t2p_l489_42336b02b8_0 = local_t2p_l489_42336b02b8_0._value if not local_t2p_l489_42336b02b8_0._state else local_t2p_l489_42336b02b8_0.get()
        local_t2p_l490_58e23165ad_1 = local_t2p_l490_58e23165ad_1._value if not local_t2p_l490_58e23165ad_1._state else local_t2p_l490_58e23165ad_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d = True
    try:
        value_3 = local_t2p_l490_58e23165ad_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "id_6850", "id", False, True)
        value_5 = local_t2p_l490_58e23165ad_1
        value_6 = local_t2p_l489_42336b02b8_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf"
    if not _by_value:
        local_t2p_l530_ba9203539e_0 = local_t2p_l530_ba9203539e_0._value if not local_t2p_l530_ba9203539e_0._state else local_t2p_l530_ba9203539e_0.get()
        local_t2p_l531_fc838e851f_1 = local_t2p_l531_fc838e851f_1._value if not local_t2p_l531_fc838e851f_1._state else local_t2p_l531_fc838e851f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf, unit_76d469c7caf5, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf = True
    try:
        value_3 = local_t2p_l531_fc838e851f_1
        value_4 = local_t2p_l531_fc838e851f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "issues_6504", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "length", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l531_fc838e851f_1
        value_9 = local_t2p_l530_ba9203539e_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3(state, local_t2p_l563_4270d02cdb_0, local_t2p_l564_efa1141083_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3"
    if not _by_value:
        local_t2p_l563_4270d02cdb_0 = local_t2p_l563_4270d02cdb_0._value if not local_t2p_l563_4270d02cdb_0._state else local_t2p_l563_4270d02cdb_0.get()
        local_t2p_l564_efa1141083_1 = local_t2p_l564_efa1141083_1._value if not local_t2p_l564_efa1141083_1._state else local_t2p_l564_efa1141083_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3, unit_3e7029cebb62, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3 = True
    try:
        value_3 = local_t2p_l564_efa1141083_1
        value_4 = local_t2p_l564_efa1141083_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:6366:6383:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l564_efa1141083_1
        value_8 = local_t2p_l563_4270d02cdb_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8(state, local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3, local_t2p_l604_5c73495b6a_4, local_t2p_l605_f3210bc4db_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8"
    if not _by_value:
        local_t2p_l600_fe6a3b0fe8_0 = local_t2p_l600_fe6a3b0fe8_0._value if not local_t2p_l600_fe6a3b0fe8_0._state else local_t2p_l600_fe6a3b0fe8_0.get()
        local_t2p_l601_17bd24895f_1 = local_t2p_l601_17bd24895f_1._value if not local_t2p_l601_17bd24895f_1._state else local_t2p_l601_17bd24895f_1.get()
        local_t2p_l602_35ad8f350d_2 = local_t2p_l602_35ad8f350d_2._value if not local_t2p_l602_35ad8f350d_2._state else local_t2p_l602_35ad8f350d_2.get()
        local_t2p_l603_659002e41b_3 = local_t2p_l603_659002e41b_3._value if not local_t2p_l603_659002e41b_3._state else local_t2p_l603_659002e41b_3.get()
        local_t2p_l604_5c73495b6a_4 = local_t2p_l604_5c73495b6a_4._value if not local_t2p_l604_5c73495b6a_4._state else local_t2p_l604_5c73495b6a_4.get()
        local_t2p_l605_f3210bc4db_5 = local_t2p_l605_f3210bc4db_5._value if not local_t2p_l605_f3210bc4db_5._state else local_t2p_l605_f3210bc4db_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8, unit_232313f05355, unit_285ef597c7ac, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8 = True
    try:
        value_7 = local_t2p_l605_f3210bc4db_5
        value_8 = local_t2p_l605_f3210bc4db_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "ctx", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "loader", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "internal", True)
        local_t2p_l606_548bfca67e_12 = value_12
        value_14 = local_t2p_l606_548bfca67e_12
        value_15 = "import"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l607_d1388aeabe_17 = value_17
        value_19 = local_t2p_l606_548bfca67e_12
        value_20 = local_t2p_l607_d1388aeabe_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l608_0813a5c274_21 = value_21
        value_23 = local_t2p_l608_0813a5c274_21
        value_24 = local_t2p_l606_548bfca67e_12
        value_25 = local_t2p_l607_d1388aeabe_17
        value_26 = local_t2p_l601_17bd24895f_1
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l602_35ad8f350d_2
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l609_8eb6f84026_32 = value_32
        value_34 = local_t2p_l609_8eb6f84026_32
        value_35 = value_34
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_28, value_31, value_36], 3)
        local_t2p_l610_8fcb7e5587_37 = _Cell(value_37)
        value_39 = local_t2p_l610_8fcb7e5587_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_40, True)
        value_42 = value_41
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_42, True)
        value_44 = local_t2p_l605_f3210bc4db_5
        value_45 = local_t2p_l600_fe6a3b0fe8_0
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l601_17bd24895f_1
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l602_35ad8f350d_2
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l603_659002e41b_3
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l604_5c73495b6a_4
        value_54 = _Cell(value_53)
        def value_55(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                value_59 = capture1._value if not capture1._state else capture1.get()
                value_60 = _Cell(value_59)
                value_61 = capture2._value if not capture2._state else capture2.get()
                value_62 = _Cell(value_61)
                value_63 = capture3._value if not capture3._state else capture3.get()
                value_64 = _Cell(value_63)
                value_65 = capture4._value if not capture4._state else capture4.get()
                value_66 = _Cell(value_65)
                return value_55(value_58, value_60, value_62, value_64, value_66)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e), (state, capture0, capture1, capture2, capture3, capture4,))
        value_67 = value_55(value_46, value_48, value_50, value_52, value_54)
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_67, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe(state, local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1, local_t2p_l712_bf83713cf2_2, local_t2p_l713_5ca124dbfe_3, local_t2p_l714_8cfc59fefb_4, local_t2p_l715_cfe8407563_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe"
    if not _by_value:
        local_t2p_l710_4392852b6a_0 = local_t2p_l710_4392852b6a_0._value if not local_t2p_l710_4392852b6a_0._state else local_t2p_l710_4392852b6a_0.get()
        local_t2p_l711_e6ca9a797e_1 = local_t2p_l711_e6ca9a797e_1._value if not local_t2p_l711_e6ca9a797e_1._state else local_t2p_l711_e6ca9a797e_1.get()
        local_t2p_l712_bf83713cf2_2 = local_t2p_l712_bf83713cf2_2._value if not local_t2p_l712_bf83713cf2_2._state else local_t2p_l712_bf83713cf2_2.get()
        local_t2p_l713_5ca124dbfe_3 = local_t2p_l713_5ca124dbfe_3._value if not local_t2p_l713_5ca124dbfe_3._state else local_t2p_l713_5ca124dbfe_3.get()
        local_t2p_l714_8cfc59fefb_4 = local_t2p_l714_8cfc59fefb_4._value if not local_t2p_l714_8cfc59fefb_4._state else local_t2p_l714_8cfc59fefb_4.get()
        local_t2p_l715_cfe8407563_5 = local_t2p_l715_cfe8407563_5._value if not local_t2p_l715_cfe8407563_5._state else local_t2p_l715_cfe8407563_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe = True
    try:
        value_7 = local_t2p_l715_cfe8407563_5
        value_8 = local_t2p_l710_4392852b6a_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l711_e6ca9a797e_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l712_bf83713cf2_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l713_5ca124dbfe_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l714_8cfc59fefb_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380(state, local_t2p_l728_caa1846780_0, local_t2p_l729_b24802e782_1, local_t2p_l730_a369769739_2, local_t2p_l731_e461b371ea_3, local_t2p_l732_e28acc78b3_4, local_t2p_l733_6213e045f8_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380"
    if not _by_value:
        local_t2p_l728_caa1846780_0 = local_t2p_l728_caa1846780_0._value if not local_t2p_l728_caa1846780_0._state else local_t2p_l728_caa1846780_0.get()
        local_t2p_l729_b24802e782_1 = local_t2p_l729_b24802e782_1._value if not local_t2p_l729_b24802e782_1._state else local_t2p_l729_b24802e782_1.get()
        local_t2p_l730_a369769739_2 = local_t2p_l730_a369769739_2._value if not local_t2p_l730_a369769739_2._state else local_t2p_l730_a369769739_2.get()
        local_t2p_l731_e461b371ea_3 = local_t2p_l731_e461b371ea_3._value if not local_t2p_l731_e461b371ea_3._state else local_t2p_l731_e461b371ea_3.get()
        local_t2p_l732_e28acc78b3_4 = local_t2p_l732_e28acc78b3_4._value if not local_t2p_l732_e28acc78b3_4._state else local_t2p_l732_e28acc78b3_4.get()
        local_t2p_l733_6213e045f8_5 = local_t2p_l733_6213e045f8_5._value if not local_t2p_l733_6213e045f8_5._state else local_t2p_l733_6213e045f8_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380, unit_4ff413ae5149, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380 = True
    try:
        value_7 = local_t2p_l733_6213e045f8_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "resolve_9476", True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l729_b24802e782_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l734_5594816b35_13 = _Cell(value_13)
        value_15 = local_t2p_l734_5594816b35_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_16, "resolve", True, True)
        local_t2p_l735_f2e3b34d93_17 = value_17
        value_19 = local_t2p_l733_6213e045f8_5
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_19, "url_9536", True)
        value_21 = local_t2p_l735_f2e3b34d93_17
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_20, value_21, True)
        value_23 = local_t2p_l735_f2e3b34d93_17
        value_24 = value_23
        value_25 = value_24
        value_26 = local_t2p_l733_6213e045f8_5
        value_27 = local_t2p_l728_caa1846780_0
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l729_b24802e782_1
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l730_a369769739_2
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l731_e461b371ea_3
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l732_e28acc78b3_4
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                value_45 = capture3._value if not capture3._state else capture3.get()
                value_46 = _Cell(value_45)
                value_47 = capture4._value if not capture4._state else capture4.get()
                value_48 = _Cell(value_47)
                return value_37(value_40, value_42, value_44, value_46, value_48)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793), (state, capture0, capture1, capture2, capture3, capture4,))
        value_49 = value_37(value_28, value_30, value_32, value_34, value_36)
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_49, True)
        return None
    except _Return as returned:
        return returned.value
