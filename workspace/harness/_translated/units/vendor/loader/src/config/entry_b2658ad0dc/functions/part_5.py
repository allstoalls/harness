# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a"
    if not _by_value:
        local_t2p_l162_8080691cd2_1 = local_t2p_l162_8080691cd2_1._value if not local_t2p_l162_8080691cd2_1._state else local_t2p_l162_8080691cd2_1.get()
        local_t2p_l163_2b47db7f96_2 = local_t2p_l163_2b47db7f96_2._value if not local_t2p_l163_2b47db7f96_2._state else local_t2p_l163_2b47db7f96_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a = True
    try:
        value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "evaluate", "evaluate", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l162_8080691cd2_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l163_2b47db7f96_2
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_9, value_11], 2)
        local_t2p_l164_eedf7b2887_12 = _Cell(value_12)
        value_14 = local_t2p_l164_eedf7b2887_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_15, "evaluate", True, True)
        return value_16
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2, local_t2p_l175_9a4619eb6b_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_3 = local_t2p_l175_9a4619eb6b_3._value if not local_t2p_l175_9a4619eb6b_3._state else local_t2p_l175_9a4619eb6b_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85 = True
    try:
        value_5 = local_t2p_l175_9a4619eb6b_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449(state, local_t2p_l300_5837fcac6d_0, local_t2p_l301_ffbfeb1fe0_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449"
    if not _by_value:
        local_t2p_l300_5837fcac6d_0 = local_t2p_l300_5837fcac6d_0._value if not local_t2p_l300_5837fcac6d_0._state else local_t2p_l300_5837fcac6d_0.get()
        local_t2p_l301_ffbfeb1fe0_1 = local_t2p_l301_ffbfeb1fe0_1._value if not local_t2p_l301_ffbfeb1fe0_1._state else local_t2p_l301_ffbfeb1fe0_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449, unit_5050791fda55, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449 = True
    try:
        value_3 = local_t2p_l301_ffbfeb1fe0_1
        value_4 = local_t2p_l301_ffbfeb1fe0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "disabled", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l301_ffbfeb1fe0_1
        value_9 = local_t2p_l300_5837fcac6d_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_65bfc73470), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c"
    if not _by_value:
        local_t2p_l316_152145f1e3_1 = local_t2p_l316_152145f1e3_1._value if not local_t2p_l316_152145f1e3_1._state else local_t2p_l316_152145f1e3_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c = True
    try:
        value_3 = local_t2p_l316_152145f1e3_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127(state, local_t2p_l408_0278637f05_0, local_t2p_l409_9f61996219_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127"
    if not _by_value:
        local_t2p_l408_0278637f05_0 = local_t2p_l408_0278637f05_0._value if not local_t2p_l408_0278637f05_0._state else local_t2p_l408_0278637f05_0.get()
        local_t2p_l409_9f61996219_1 = local_t2p_l409_9f61996219_1._value if not local_t2p_l409_9f61996219_1._state else local_t2p_l409_9f61996219_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127, unit_61a42b034eaa, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127 = True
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
                    return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l409_9f61996219_1
            value_15 = local_t2p_l408_0278637f05_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
        local_t2p_l459_f025a8fe43_1 = local_t2p_l459_f025a8fe43_1._value if not local_t2p_l459_f025a8fe43_1._state else local_t2p_l459_f025a8fe43_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f, unit_232313f05355, unit_5286cd2fb179, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f = True
    try:
        value_3 = local_t2p_l459_f025a8fe43_1
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l460_9b507ad7c4_4 = value_4
        value_6 = local_t2p_l460_9b507ad7c4_4
        value_7 = local_t2p_l459_f025a8fe43_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "options", True)
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_6, value_9, True)
        value_11 = local_t2p_l460_9b507ad7c4_4
        value_12 = value_11
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l459_f025a8fe43_1
        value_15 = local_t2p_l458_738c2d6f83_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be(state, local_t2p_l677_94601467aa_0, local_t2p_l678_6c87c6a3ff_1, local_t2p_l679_59386d15de_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be"
    if not _by_value:
        local_t2p_l677_94601467aa_0 = local_t2p_l677_94601467aa_0._value if not local_t2p_l677_94601467aa_0._state else local_t2p_l677_94601467aa_0.get()
        local_t2p_l678_6c87c6a3ff_1 = local_t2p_l678_6c87c6a3ff_1._value if not local_t2p_l678_6c87c6a3ff_1._state else local_t2p_l678_6c87c6a3ff_1.get()
        local_t2p_l679_59386d15de_2 = local_t2p_l679_59386d15de_2._value if not local_t2p_l679_59386d15de_2._state else local_t2p_l679_59386d15de_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be, unit_2ba5cc3acfc5, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be = True
    try:
        value_4 = local_t2p_l677_94601467aa_0
        value_5 = local_t2p_l678_6c87c6a3ff_1
        value_6 = local_t2p_l679_59386d15de_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_me_84da873b20(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649 = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649(state, local_t2p_l733_6213e045f8_0, local_t2p_l734_5594816b35_1, local_t2p_l735_f2e3b34d93_2, local_t2p_l736_ceda6febf0_3, local_t2p_l737_ae3796d40f_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649"
    if not _by_value:
        local_t2p_l734_5594816b35_1 = local_t2p_l734_5594816b35_1._value if not local_t2p_l734_5594816b35_1._state else local_t2p_l734_5594816b35_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649 = True
    try:
        value_6 = local_t2p_l734_5594816b35_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "loader", True)
        local_t2p_l738_fd51c84d26_7 = value_7
        value_9 = local_t2p_l738_fd51c84d26_7
        value_10 = "getTasks"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l739_4aee615c49_12 = value_12
        value_14 = local_t2p_l738_fd51c84d26_7
        value_15 = local_t2p_l739_4aee615c49_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l740_230f100a43_16 = value_16
        value_18 = local_t2p_l740_230f100a43_16
        value_19 = local_t2p_l738_fd51c84d26_7
        value_20 = local_t2p_l739_4aee615c49_12
        value_21 = _Vector([], 0)
        local_t2p_l741_e8080ec6eb_21 = _Cell(value_21)
        value_23 = local_t2p_l741_e8080ec6eb_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_24, True)
        value_26 = value_25
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "length", True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_29
        else:
            pass
        value_30 = local_t2p_l734_5594816b35_1
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "ctx", True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "reflect", True)
        local_t2p_l742_10aee942ea_32 = value_32
        value_34 = local_t2p_l742_10aee942ea_32
        value_35 = "notify"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l743_aba8945b7f_37 = value_37
        value_39 = local_t2p_l742_10aee942ea_32
        value_40 = local_t2p_l743_aba8945b7f_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l744_2ee26dfba0_41 = value_41
        value_43 = local_t2p_l744_2ee26dfba0_41
        value_44 = local_t2p_l742_10aee942ea_32
        value_45 = local_t2p_l743_aba8945b7f_37
        value_46 = "loader"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l745_f8b0d923a9_49 = _Cell(value_49)
        value_51 = local_t2p_l745_f8b0d923a9_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_52, True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l746_59fb67cb5d_55 = _Cell(value_55)
        value_57 = local_t2p_l746_59fb67cb5d_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_58, True)
        value_60 = value_59
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b(state, local_t2p_l855_9448e4b991_0, local_t2p_l856_5b0935ece8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b"
    if not _by_value:
        local_t2p_l855_9448e4b991_0 = local_t2p_l855_9448e4b991_0._value if not local_t2p_l855_9448e4b991_0._state else local_t2p_l855_9448e4b991_0.get()
        local_t2p_l856_5b0935ece8_1 = local_t2p_l856_5b0935ece8_1._value if not local_t2p_l856_5b0935ece8_1._state else local_t2p_l856_5b0935ece8_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b, unit_40369aa6799f, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b = True
    try:
        value_3 = local_t2p_l856_5b0935ece8_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "error_9774", "error", True, True)
        value_5 = local_t2p_l856_5b0935ece8_1
        value_6 = local_t2p_l855_9448e4b991_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ct_538f97e4e8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ct_538f97e4e8(state, local_t2p_l881_b4a7eb71be_0, local_t2p_l882_9d551eadc5_1, local_t2p_l883_04753322ef_2, local_t2p_l884_c044311f5f_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ct_538f97e4e8"
    if not _by_value:
        local_t2p_l881_b4a7eb71be_0 = local_t2p_l881_b4a7eb71be_0._value if not local_t2p_l881_b4a7eb71be_0._state else local_t2p_l881_b4a7eb71be_0.get()
        local_t2p_l882_9d551eadc5_1 = local_t2p_l882_9d551eadc5_1._value if not local_t2p_l882_9d551eadc5_1._state else local_t2p_l882_9d551eadc5_1.get()
        local_t2p_l883_04753322ef_2 = local_t2p_l883_04753322ef_2._value if not local_t2p_l883_04753322ef_2._state else local_t2p_l883_04753322ef_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ct_538f97e4e8, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_61a42b034eaa, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ct_538f97e4e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ct_538f97e4e8 = True
    try:
        value_5 = local_t2p_l882_9d551eadc5_1
        value_6 = local_t2p_l883_04753322ef_2
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_5, "loader", value_6, True)
        value_8 = local_t2p_l882_9d551eadc5_1
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_8, "ctx", value_9, True)
        value_11 = local_t2p_l882_9d551eadc5_1
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_11, "fiber", value_12, True)
        value_14 = local_t2p_l882_9d551eadc5_1
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_14, "moduleNamespace", value_15, True)
        value_17 = local_t2p_l882_9d551eadc5_1
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_17, "parent", value_18, True)
        value_20 = local_t2p_l882_9d551eadc5_1
        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l885_4a798794b6_21 = value_21
        value_23 = local_t2p_l885_4a798794b6_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_20, "options", value_24, True)
        value_26 = local_t2p_l882_9d551eadc5_1
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_26, "subgroup", value_27, True)
        value_29 = local_t2p_l882_9d551eadc5_1
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_29, "subtree", value_30, True)
        value_32 = local_t2p_l882_9d551eadc5_1
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_32, "_initTask", value_33, True)
        value_35 = local_t2p_l882_9d551eadc5_1
        value_36 = local_t2p_l881_b4a7eb71be_0
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l882_9d551eadc5_1
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                value_43 = capture1._value if not capture1._state else capture1.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                return value_40(value_42, value_45)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797), (state, capture0, capture1,))
        value_46 = value_40(value_37, value_39)
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_35, "getOuterStack", value_47, True)
        value_49 = local_t2p_l882_9d551eadc5_1
        local_t2p_l886_1e2d09f06c_49 = value_49
        value_51 = "ctx"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        local_t2p_l887_cde8f3ad78_52 = value_52
        value_54 = local_t2p_l883_04753322ef_2
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "ctx", True)
        local_t2p_l888_2e85d73c00_55 = value_55
        value_57 = local_t2p_l888_2e85d73c00_55
        value_58 = "extend"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
        local_t2p_l889_49782b2e23_60 = value_60
        value_62 = local_t2p_l888_2e85d73c00_55
        value_63 = local_t2p_l889_49782b2e23_60
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
        local_t2p_l890_81eec5714b_64 = value_64
        value_66 = local_t2p_l890_81eec5714b_64
        value_67 = local_t2p_l888_2e85d73c00_55
        value_68 = local_t2p_l889_49782b2e23_60
        value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l891_d1382abcb2_69 = value_69
        value_71 = local_t2p_l891_d1382abcb2_69
        value_72 = local_t2p_l881_b4a7eb71be_0
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "Entry", True)
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "key", True)
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_74, True)
        value_76 = local_t2p_l882_9d551eadc5_1
        value_77 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_71, value_75, value_76, True)
        value_78 = local_t2p_l891_d1382abcb2_69
        value_79 = value_78
        value_80 = _Cell(value_79)
        value_81 = _Vector([value_80], 1)
        local_t2p_l892_9fa616feda_81 = _Cell(value_81)
        value_83 = local_t2p_l892_9fa616feda_81
        value_84 = value_83
        value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_84, True)
        value_86 = value_85
        local_t2p_l893_e4f1de5e53_86 = value_86
        value_88 = local_t2p_l886_1e2d09f06c_49
        value_89 = local_t2p_l887_cde8f3ad78_52
        value_90 = local_t2p_l893_e4f1de5e53_86
        value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_88, value_89, value_90, True, True)
        value_92 = local_t2p_l893_e4f1de5e53_86
        value_93 = value_92
        value_94 = value_93
        value_95 = local_t2p_l882_9d551eadc5_1
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "context", True)
        local_t2p_l894_2801a66eb1_96 = value_96
        value_98 = local_t2p_l894_2801a66eb1_96
        value_99 = "emit"
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
        value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_100, True)
        local_t2p_l895_a5e669fba9_101 = value_101
        value_103 = local_t2p_l894_2801a66eb1_96
        value_104 = local_t2p_l895_a5e669fba9_101
        value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_103, value_104, True)
        local_t2p_l896_cb333022e9_105 = value_105
        value_107 = local_t2p_l896_cb333022e9_105
        value_108 = local_t2p_l894_2801a66eb1_96
        value_109 = local_t2p_l895_a5e669fba9_101
        value_110 = "loader/entry-init"
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = _Cell(value_111)
        value_113 = local_t2p_l882_9d551eadc5_1
        value_114 = _Cell(value_113)
        value_115 = _Vector([value_112, value_114], 2)
        local_t2p_l897_3dd52b6d85_115 = _Cell(value_115)
        value_117 = local_t2p_l897_3dd52b6d85_115
        value_118 = value_117
        value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_107, value_108, value_109, value_118, True)
        value_120 = value_119
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_121
        return None
    except _Return as returned:
        return returned.value
