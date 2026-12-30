# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_c6aca5de89 = False
def fn_packages_client_web_src_boot_client_ts_t_c6aca5de89(state, local_t2p_l111_90fcc95819_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c6aca5de89"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c6aca5de89, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c6aca5de89:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_c6aca5de89 = True
    try:
        value_2 = local_t2p_l111_90fcc95819_0
        value_3 = "onEntryState"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l111_90fcc95819_0
        def value_7():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_54be9d0839(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_54be9d0839, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_54be9d0839), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c1b00f112e = False
def fn_packages_client_web_src_boot_client_ts_t_c1b00f112e(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c1b00f112e"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l192_b4c235048b_4 = local_t2p_l192_b4c235048b_4._value if not local_t2p_l192_b4c235048b_4._state else local_t2p_l192_b4c235048b_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c1b00f112e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c1b00f112e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_c1b00f112e = True
    try:
        value_6 = local_t2p_l192_b4c235048b_4
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_6, True)
        local_t2p_l193_447a231ebb_7 = value_7
        value_9 = local_t2p_l193_447a231ebb_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "name", True)
        local_t2p_l194_cfeac37c04_10 = value_10
        value_12 = local_t2p_l188_42f5e9db0d_0
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l194_cfeac37c04_10
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l195_c327a541d6_17 = _Cell(value_17)
        value_19 = local_t2p_l195_c327a541d6_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_20, "isRequired", True, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_909de7efbc = False
def fn_packages_client_web_src_boot_client_ts_t_909de7efbc(state, local_t2p_l234_99f8724dff_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_909de7efbc"
    if not _by_value:
        local_t2p_l234_99f8724dff_0 = local_t2p_l234_99f8724dff_0._value if not local_t2p_l234_99f8724dff_0._state else local_t2p_l234_99f8724dff_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_909de7efbc, unit_4bfcc7e927f9, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_909de7efbc:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_909de7efbc = True
    try:
        value_2 = local_t2p_l234_99f8724dff_0
        value_3 = local_t2p_l234_99f8724dff_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "missing_5058", value_4, True)
        value_6 = local_t2p_l234_99f8724dff_0
        def value_7():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_5f5986cffd(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_5f5986cffd, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_5f5986cffd), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_4e619acc7e = False
def fn_packages_client_web_src_boot_client_ts_t_4e619acc7e(state, local_t2p_l289_4cb4af9464_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_4e619acc7e"
    if not _by_value:
        local_t2p_l289_4cb4af9464_0 = local_t2p_l289_4cb4af9464_0._value if not local_t2p_l289_4cb4af9464_0._state else local_t2p_l289_4cb4af9464_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_4e619acc7e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d2858cf93062, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_4e619acc7e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_4e619acc7e = True
    try:
        value_2 = local_t2p_l289_4cb4af9464_0
        value_3 = local_t2p_l289_4cb4af9464_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "state_4938", True)
        value_5 = "pending"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l289_4cb4af9464_0
        def value_12():
            def invoke(argument0):
                return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_e879f88207 = False
def fn_packages_client_web_src_boot_client_ts_t_e879f88207(state, local_t2p_l313_f74b5ddcdd_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_e879f88207"
    if not _by_value:
        local_t2p_l313_f74b5ddcdd_0 = local_t2p_l313_f74b5ddcdd_0._value if not local_t2p_l313_f74b5ddcdd_0._state else local_t2p_l313_f74b5ddcdd_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_e879f88207, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_e879f88207:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_e879f88207 = True
    try:
        value_2 = local_t2p_l313_f74b5ddcdd_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "name_4589", "name", False, True)
        value_4 = local_t2p_l313_f74b5ddcdd_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "state_4938", "state", False, True)
        value_6 = local_t2p_l313_f74b5ddcdd_0
        def value_7():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_fbe6000940(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_fbe6000940, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_fbe6000940), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_766168294d = False
def fn_packages_client_web_src_boot_client_ts_t_766168294d(state, local_t2p_l348_5ae7dcd2e8_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_766168294d"
    if not _by_value:
        local_t2p_l348_5ae7dcd2e8_0 = local_t2p_l348_5ae7dcd2e8_0._value if not local_t2p_l348_5ae7dcd2e8_0._state else local_t2p_l348_5ae7dcd2e8_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_766168294d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_766168294d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_766168294d = True
    try:
        value_2 = local_t2p_l348_5ae7dcd2e8_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_374d1dfc07 = False
def fn_packages_client_web_src_boot_client_ts_t_374d1dfc07(state, local_t2p_l357_942e417ea2_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_374d1dfc07"
    if not _by_value:
        local_t2p_l357_942e417ea2_0 = local_t2p_l357_942e417ea2_0._value if not local_t2p_l357_942e417ea2_0._state else local_t2p_l357_942e417ea2_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_374d1dfc07, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_374d1dfc07:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_374d1dfc07 = True
    try:
        value_2 = local_t2p_l357_942e417ea2_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "error_6523", "error", True, True)
        value_4 = local_t2p_l357_942e417ea2_0
        def value_5():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_9849b2fa99(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_9849b2fa99, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_9849b2fa99), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value
