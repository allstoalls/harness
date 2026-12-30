# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663, unit_86eb62d5ffa7, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_8 as unit_86eb62d5ffa7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663 = True
    try:
        value_3 = local_t2p_l39_f5e4bdac94_1
        value_4 = local_t2p_l39_f5e4bdac94_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l38_1ba6fabe56_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037, invoke, clone, state._function_code(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994"
    if not _by_value:
        local_t2p_l217_b4ca42f6f8_0 = local_t2p_l217_b4ca42f6f8_0._value if not local_t2p_l217_b4ca42f6f8_0._state else local_t2p_l217_b4ca42f6f8_0.get()
        local_t2p_l218_d0778f7314_1 = local_t2p_l218_d0778f7314_1._value if not local_t2p_l218_d0778f7314_1._state else local_t2p_l218_d0778f7314_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994, unit_a28d0c353178, unit_de94e0138970, unit_f1f35b87b8a3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994 = True
    try:
        value_3 = local_t2p_l218_d0778f7314_1
        value_4 = local_t2p_l217_b4ca42f6f8_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_3, value_9, True)
        value_11 = local_t2p_l218_d0778f7314_1
        value_12 = local_t2p_l217_b4ca42f6f8_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9(state, local_t2p_l239_4a1fc9c484_0, local_t2p_l240_b2de68daa3_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9"
    if not _by_value:
        local_t2p_l239_4a1fc9c484_0 = local_t2p_l239_4a1fc9c484_0._value if not local_t2p_l239_4a1fc9c484_0._state else local_t2p_l239_4a1fc9c484_0.get()
        local_t2p_l240_b2de68daa3_1 = local_t2p_l240_b2de68daa3_1._value if not local_t2p_l240_b2de68daa3_1._state else local_t2p_l240_b2de68daa3_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9, unit_6dba4ea30aa8, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9 = True
    try:
        value_3 = local_t2p_l240_b2de68daa3_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "ctx_5261", "ctx", False, True)
        value_5 = local_t2p_l240_b2de68daa3_1
        value_6 = local_t2p_l239_4a1fc9c484_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db, invoke, clone, state._function_code(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value
