# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
        local_t2p_l123_b768544202_1 = local_t2p_l123_b768544202_1._value if not local_t2p_l123_b768544202_1._state else local_t2p_l123_b768544202_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888, unit_3e7029cebb62, unit_a28d0c353178, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888 = True
    try:
        value_3 = local_t2p_l123_b768544202_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l123_b768544202_1
            value_6 = local_t2p_l122_6062ad4e09_0
            value_7 = _Cell(value_6)
            def value_8(capture0):
                def invoke(argument1):
                    return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315(state, capture0, _Cell(argument1))
                def clone():
                    value_9 = capture0._value if not capture0._state else capture0.get()
                    value_10 = _Cell(value_9)
                    return value_8(value_10)
                return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315), (state, capture0,))
            value_11 = value_8(value_7)
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        else:
            value_13 = local_t2p_l123_b768544202_1
            value_14 = local_t2p_l122_6062ad4e09_0
            value_15 = _Cell(value_14)
            def value_16(capture0):
                def invoke(argument1):
                    return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b(state, capture0, _Cell(argument1))
                def clone():
                    value_17 = capture0._value if not capture0._state else capture0.get()
                    value_18 = _Cell(value_17)
                    return value_16(value_18)
                return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b), (state, capture0,))
            value_19 = value_16(value_15)
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b = True
    try:
        value_3 = local_t2p_l135_096085a258_1
        value_4 = local_t2p_l134_a802cd0be7_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95(state, local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_1 = local_t2p_l186_9ff616a9ae_1._value if not local_t2p_l186_9ff616a9ae_1._state else local_t2p_l186_9ff616a9ae_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95 = True
    try:
        value_3 = local_t2p_l186_9ff616a9ae_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d"
    if not _by_value:
        local_t2p_l274_814c01004e_1 = local_t2p_l274_814c01004e_1._value if not local_t2p_l274_814c01004e_1._state else local_t2p_l274_814c01004e_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d = True
    try:
        value_3 = local_t2p_l274_814c01004e_1
        value_4 = local_t2p_l274_814c01004e_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec(state, local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec"
    if not _by_value:
        local_t2p_l346_6915abd1f2_0 = local_t2p_l346_6915abd1f2_0._value if not local_t2p_l346_6915abd1f2_0._state else local_t2p_l346_6915abd1f2_0.get()
        local_t2p_l347_8684e3be51_1 = local_t2p_l347_8684e3be51_1._value if not local_t2p_l347_8684e3be51_1._state else local_t2p_l347_8684e3be51_1.get()
        local_t2p_l348_5ae7dcd2e8_2 = local_t2p_l348_5ae7dcd2e8_2._value if not local_t2p_l348_5ae7dcd2e8_2._state else local_t2p_l348_5ae7dcd2e8_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec, unit_0562ff66fac8, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec = True
    try:
        value_4 = local_t2p_l347_8684e3be51_1
        value_5 = local_t2p_l348_5ae7dcd2e8_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l349_5e2d6d5316_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l349_5e2d6d5316_6
                value_11 = local_t2p_l348_5ae7dcd2e8_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:5465:5498:parameterInput", value_12, True)
                value_14 = local_t2p_l349_5e2d6d5316_6
                value_15 = local_t2p_l348_5ae7dcd2e8_2
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:5500:5528:parameterInput", value_16, True)
                value_18 = local_t2p_l349_5e2d6d5316_6
                value_19 = local_t2p_l348_5ae7dcd2e8_2
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, "@t2:async:5530:5549:parameterInput", value_20, True)
                value_22 = local_t2p_l349_5e2d6d5316_6
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, "options_5465", "options", True, True)
                value_24 = local_t2p_l349_5e2d6d5316_6
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, "parent_5500", "parent", True, True)
                value_26 = local_t2p_l349_5e2d6d5316_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, "position_5530", "position", True, True)
                value_28 = local_t2p_l349_5e2d6d5316_6
                value_29 = local_t2p_l346_6915abd1f2_0
                value_30 = _Cell(value_29)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b), (state, capture0,))
                value_34 = value_31(value_30)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_28, value_34, True)
                raise _Return(value_35)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l350_8dda48208b_35 = _Cell(value_9.value)
                    value_37 = local_t2p_l349_5e2d6d5316_6
                    value_38 = local_t2p_l350_8dda48208b_35._value if not local_t2p_l350_8dda48208b_35._state else local_t2p_l350_8dda48208b_35.get()
                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_37, value_38, True)
                    value_40 = local_t2p_l349_5e2d6d5316_6
                    value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_40, True)
                    raise _Return(value_41)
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6(state, local_t2p_l425_ecf64a3b95_0, local_t2p_l426_7af04a8f4d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6"
    if not _by_value:
        local_t2p_l425_ecf64a3b95_0 = local_t2p_l425_ecf64a3b95_0._value if not local_t2p_l425_ecf64a3b95_0._state else local_t2p_l425_ecf64a3b95_0.get()
        local_t2p_l426_7af04a8f4d_1 = local_t2p_l426_7af04a8f4d_1._value if not local_t2p_l426_7af04a8f4d_1._state else local_t2p_l426_7af04a8f4d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6, unit_1aaeea0ca1e1, unit_a28d0c353178, unit_a3f5c78ce292, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6 = True
    try:
        value_3 = local_t2p_l426_7af04a8f4d_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l426_7af04a8f4d_1
            value_7 = local_t2p_l425_ecf64a3b95_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l426_7af04a8f4d_1
            value_15 = local_t2p_l425_ecf64a3b95_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a(state, local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a"
    if not _by_value:
        local_t2p_l441_8510a59661_0 = local_t2p_l441_8510a59661_0._value if not local_t2p_l441_8510a59661_0._state else local_t2p_l441_8510a59661_0.get()
        local_t2p_l442_981916214f_1 = local_t2p_l442_981916214f_1._value if not local_t2p_l442_981916214f_1._state else local_t2p_l442_981916214f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a = True
    try:
        value_3 = local_t2p_l442_981916214f_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "member_7278", "member", False, True)
        value_5 = local_t2p_l442_981916214f_1
        value_6 = local_t2p_l441_8510a59661_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46(state, local_t2p_l497_ae6655a79d_0, local_t2p_l498_469f77a78e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46"
    if not _by_value:
        local_t2p_l497_ae6655a79d_0 = local_t2p_l497_ae6655a79d_0._value if not local_t2p_l497_ae6655a79d_0._state else local_t2p_l497_ae6655a79d_0.get()
        local_t2p_l498_469f77a78e_1 = local_t2p_l498_469f77a78e_1._value if not local_t2p_l498_469f77a78e_1._state else local_t2p_l498_469f77a78e_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46 = True
    try:
        value_3 = local_t2p_l498_469f77a78e_1
        value_4 = local_t2p_l498_469f77a78e_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_5, "moved is not iterable", True)
        value_7 = local_t2p_l498_469f77a78e_1
        value_8 = local_t2p_l497_ae6655a79d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c(state, local_t2p_l571_1d9b267f7c_0, local_t2p_l572_9c6a68fa26_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c"
    if not _by_value:
        local_t2p_l571_1d9b267f7c_0 = local_t2p_l571_1d9b267f7c_0._value if not local_t2p_l571_1d9b267f7c_0._state else local_t2p_l571_1d9b267f7c_0.get()
        local_t2p_l572_9c6a68fa26_1 = local_t2p_l572_9c6a68fa26_1._value if not local_t2p_l572_9c6a68fa26_1._state else local_t2p_l572_9c6a68fa26_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c = True
    try:
        value_3 = local_t2p_l572_9c6a68fa26_1
        value_4 = local_t2p_l572_9c6a68fa26_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:6298:6340:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l572_9c6a68fa26_1
        value_8 = local_t2p_l571_1d9b267f7c_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3, local_t2p_l662_a458eb8ed8_4, local_t2p_l663_97fcd78a94_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c"
    if not _by_value:
        local_t2p_l663_97fcd78a94_5 = local_t2p_l663_97fcd78a94_5._value if not local_t2p_l663_97fcd78a94_5._state else local_t2p_l663_97fcd78a94_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c = True
    try:
        value_7 = local_t2p_l663_97fcd78a94_5
        value_8 = local_t2p_l663_97fcd78a94_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33(state, local_t2p_l872_b37558516d_0, local_t2p_l873_0f0d041dcc_1, local_t2p_l874_6b05b47c9c_2, local_t2p_l875_a1e9e482e6_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33"
    if not _by_value:
        local_t2p_l872_b37558516d_0 = local_t2p_l872_b37558516d_0._value if not local_t2p_l872_b37558516d_0._state else local_t2p_l872_b37558516d_0.get()
        local_t2p_l873_0f0d041dcc_1 = local_t2p_l873_0f0d041dcc_1._value if not local_t2p_l873_0f0d041dcc_1._state else local_t2p_l873_0f0d041dcc_1.get()
        local_t2p_l875_a1e9e482e6_3 = local_t2p_l875_a1e9e482e6_3._value if not local_t2p_l875_a1e9e482e6_3._state else local_t2p_l875_a1e9e482e6_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33, unit_11f35dc89608, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33 = True
    try:
        value_5 = local_t2p_l873_0f0d041dcc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l875_a1e9e482e6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l872_b37558516d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l875_a1e9e482e6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c = False
def fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_tree_ts_EntryTr_9c76d05a2c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda = False
def fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda"
    global _linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "EntryTree", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
