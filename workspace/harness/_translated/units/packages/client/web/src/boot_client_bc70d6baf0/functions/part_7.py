# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6 = False
def fn_packages_client_web_src_boot_client_ts_t_df98dd95a6(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_df98dd95a6"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6, unit_67d294ad5d03, unit_680ca2b4839a
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6:
        from harness._translated.units.vendor.loader.src import index_b5ef427193 as unit_67d294ad5d03
        from harness._translated.units.packages.client.web.src import loader_status_0425777b31 as unit_680ca2b4839a
        _linked_fn_packages_client_web_src_boot_client_ts_t_df98dd95a6 = True
    try:
        value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l19_4c1a73dcb3_5 = _Cell(value_5)
        value_7 = local_t2p_l19_4c1a73dcb3_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39 = False
def fn_packages_client_web_src_boot_client_ts_t_7eaa129b39(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_7eaa129b39"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39, unit_5f1acd6a945c, unit_6c5cccf173a0, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_7eaa129b39 = True
    try:
        def value_1():
            def invoke():
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_45b1a10d05(state)
            def clone():
                return value_1()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_45b1a10d05, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_45b1a10d05), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "@deepseek-ai/cordis-plugin-loader", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ffc436665e(state)
            def clone():
                return value_5()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ffc436665e, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ffc436665e), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "STATE_LABELS", "./loader-status.ts", value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_8], 2)
        local_t2p_l21_5df930dc86_9 = _Cell(value_9)
        value_11 = local_t2p_l21_5df930dc86_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8 = False
def fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8(state, local_t2p_l23_70c7383ef8_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8, unit_a28d0c353178, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8 = True
    try:
        value_2 = local_t2p_l23_70c7383ef8_0
        value_3 = local_t2p_l23_70c7383ef8_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_8addfc982f(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_8addfc982f, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_8addfc982f), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_13dfadf3af = False
def fn_packages_client_web_src_boot_client_ts_t_13dfadf3af(state, local_t2p_l40_8779ef86a9_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_13dfadf3af"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_13dfadf3af, unit_71f191ac0b89, unit_a28d0c353178, unit_cd5b24ca1017
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_13dfadf3af:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        _linked_fn_packages_client_web_src_boot_client_ts_t_13dfadf3af = True
    try:
        value_2 = local_t2p_l40_8779ef86a9_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_2, True)
        if value_3:
            value_4 = local_t2p_l40_8779ef86a9_0
            def value_5():
                def invoke(argument0):
                    return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_3725c6d27a(state, _Cell(argument0))
                def clone():
                    return value_5()
                return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_3725c6d27a, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_3725c6d27a), (state, ))
            value_6 = value_5()
            value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        else:
            value_8 = local_t2p_l40_8779ef86a9_0
            def value_9():
                def invoke(argument0):
                    return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_3fbb36c620(state, _Cell(argument0))
                def clone():
                    return value_9()
                return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_3fbb36c620, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_3fbb36c620), (state, ))
            value_10 = value_9()
            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_032f19edb8 = False
def fn_packages_client_web_src_boot_client_ts_t_032f19edb8(state, local_t2p_l59_1390630493_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_032f19edb8"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_032f19edb8, unit_71f191ac0b89, unit_a28d0c353178, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_032f19edb8:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_032f19edb8 = True
    try:
        value_2 = local_t2p_l59_1390630493_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_2, True)
        if value_3:
            value_4 = local_t2p_l59_1390630493_0
            def value_5():
                def invoke(argument0):
                    return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_29086e335a(state, _Cell(argument0))
                def clone():
                    return value_5()
                return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_29086e335a, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_29086e335a), (state, ))
            value_6 = value_5()
            value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        else:
            value_8 = local_t2p_l59_1390630493_0
            def value_9():
                def invoke(argument0):
                    return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda(state, _Cell(argument0))
                def clone():
                    return value_9()
                return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda), (state, ))
            value_10 = value_9()
            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_875522ec5f = False
def fn_packages_client_web_src_boot_client_ts_t_875522ec5f(state, local_t2p_l62_b3013a9588_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_875522ec5f"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_875522ec5f, unit_a28d0c353178, unit_cab6e4404491
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_875522ec5f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        _linked_fn_packages_client_web_src_boot_client_ts_t_875522ec5f = True
    try:
        value_2 = local_t2p_l62_b3013a9588_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "name_2904", "name", False, True)
        value_4 = local_t2p_l62_b3013a9588_0
        def value_5():
            def invoke(argument0):
                return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_9bad13de9f = False
def fn_packages_client_web_src_boot_client_ts_t_9bad13de9f(state, local_t2p_l120_83e9545801_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_9bad13de9f"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_9bad13de9f, unit_73e301235121, unit_a28d0c353178, unit_cd5b24ca1017
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_9bad13de9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        _linked_fn_packages_client_web_src_boot_client_ts_t_9bad13de9f = True
    try:
        value_2 = local_t2p_l120_83e9545801_0
        value_3 = local_t2p_l120_83e9545801_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:2486:2517:objectPattern", value_5, True)
        value_7 = local_t2p_l120_83e9545801_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_7, "@t2:async:2486:2517:excludedKeys", True)
        value_9 = local_t2p_l120_83e9545801_0
        def value_10():
            def invoke(argument0):
                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73(state, _Cell(argument0))
            def clone():
                return value_10()
            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73), (state, ))
        value_11 = value_10()
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_e2c57b259b = False
def fn_packages_client_web_src_boot_client_ts_t_e2c57b259b(state, local_t2p_l123_b768544202_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_e2c57b259b"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_e2c57b259b, unit_38893bb4b46f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_e2c57b259b:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_e2c57b259b = True
    try:
        value_2 = local_t2p_l123_b768544202_0
        value_3 = local_t2p_l123_b768544202_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "options_2433", value_4, True)
        value_6 = local_t2p_l123_b768544202_0
        def value_7():
            def invoke(argument0):
                return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_92234da84a(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_92234da84a, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_92234da84a), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e = False
def fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e(state, local_t2p_l179_3f91bb9e57_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e, unit_38893bb4b46f, unit_51fda80c043a, unit_71f191ac0b89, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e = True
    try:
        value_2 = local_t2p_l179_3f91bb9e57_0
        value_3 = local_t2p_l179_3f91bb9e57_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "failures_4483", True)
        local_t2p_l180_1b5db7117d_4 = value_4
        value_6 = local_t2p_l180_1b5db7117d_4
        value_7 = "map"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l181_d33c509333_9 = value_9
        value_11 = local_t2p_l180_1b5db7117d_4
        value_12 = local_t2p_l181_d33c509333_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l182_cadb927072_13 = value_13
        value_15 = local_t2p_l182_cadb927072_13
        value_16 = local_t2p_l180_1b5db7117d_4
        value_17 = local_t2p_l181_d33c509333_9
        value_18 = local_t2p_l179_3f91bb9e57_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_18, "isRequired_5516", True)
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_8a06483d5e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_8a06483d5e, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_8a06483d5e), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l183_c8ce4b4dfb_27 = _Cell(value_27)
        value_29 = local_t2p_l183_c8ce4b4dfb_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_30, True)
        value_32 = value_31
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_32, True)
        value_34 = local_t2p_l179_3f91bb9e57_0
        def value_35():
            def invoke(argument0):
                return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_127c9d179d(state, _Cell(argument0))
            def clone():
                return value_35()
            return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_127c9d179d, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_127c9d179d), (state, ))
        value_36 = value_35()
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_a8b852a04d = False
def fn_packages_client_web_src_boot_client_ts_t_a8b852a04d(state, local_t2p_l185_cf50a3ed13_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_a8b852a04d"
    if not _by_value:
        local_t2p_l185_cf50a3ed13_0 = local_t2p_l185_cf50a3ed13_0._value if not local_t2p_l185_cf50a3ed13_0._state else local_t2p_l185_cf50a3ed13_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_a8b852a04d, unit_a28d0c353178, unit_a3f5c78ce292, unit_cab6e4404491, unit_d2858cf93062
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_a8b852a04d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        _linked_fn_packages_client_web_src_boot_client_ts_t_a8b852a04d = True
    try:
        value_2 = local_t2p_l185_cf50a3ed13_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l185_cf50a3ed13_0
            def value_6():
                def invoke(argument0):
                    return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_52e4130fcf(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_52e4130fcf, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_52e4130fcf), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l185_cf50a3ed13_0
            def value_10():
                def invoke(argument0):
                    return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_219dc02c4a(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_219dc02c4a, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_219dc02c4a), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_994bbe8413 = False
def fn_packages_client_web_src_boot_client_ts_t_994bbe8413(state, local_t2p_l187_a8ac76b31e_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_994bbe8413"
    if not _by_value:
        local_t2p_l187_a8ac76b31e_0 = local_t2p_l187_a8ac76b31e_0._value if not local_t2p_l187_a8ac76b31e_0._state else local_t2p_l187_a8ac76b31e_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_994bbe8413, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_994bbe8413:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_994bbe8413 = True
    try:
        value_2 = local_t2p_l187_a8ac76b31e_0
        value_3 = local_t2p_l187_a8ac76b31e_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "required_5599", value_4, True)
        value_6 = local_t2p_l187_a8ac76b31e_0
        def value_7():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_f98a009c03(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_f98a009c03, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_f98a009c03), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_e4db393d31 = False
def fn_packages_client_web_src_boot_client_ts_t_e4db393d31(state, local_t2p_l259_a965fa378c_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_e4db393d31"
    if not _by_value:
        local_t2p_l259_a965fa378c_0 = local_t2p_l259_a965fa378c_0._value if not local_t2p_l259_a965fa378c_0._state else local_t2p_l259_a965fa378c_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_e4db393d31, unit_a28d0c353178, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_e4db393d31:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_e4db393d31 = True
    try:
        value_2 = local_t2p_l259_a965fa378c_0
        value_3 = local_t2p_l259_a965fa378c_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:5347:5403:result", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l259_a965fa378c_0
        def value_7():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_a7e8c92581 = False
def fn_packages_client_web_src_boot_client_ts_t_a7e8c92581(state, local_t2p_l273_599ca134c8_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_a7e8c92581"
    if not _by_value:
        local_t2p_l273_599ca134c8_0 = local_t2p_l273_599ca134c8_0._value if not local_t2p_l273_599ca134c8_0._state else local_t2p_l273_599ca134c8_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_a7e8c92581, unit_7b3fe7ddb961, unit_93e4950c2289, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_a7e8c92581:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_a7e8c92581 = True
    try:
        value_2 = local_t2p_l273_599ca134c8_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "@t2:async:5334:5342:head", True)
        local_t2p_l274_814c01004e_3 = value_3
        value_5 = local_t2p_l274_814c01004e_3
        value_6 = "push"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l275_13f950b6f8_8 = value_8
        value_10 = local_t2p_l274_814c01004e_3
        value_11 = local_t2p_l275_13f950b6f8_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l276_55f02fefb6_12 = value_12
        value_14 = local_t2p_l273_599ca134c8_0
        value_15 = local_t2p_l275_13f950b6f8_8
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:5342:5347:property", value_15, True)
        value_17 = local_t2p_l273_599ca134c8_0
        value_18 = local_t2p_l276_55f02fefb6_12
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_17, "@t2:async:5342:5347:result", value_18, True)
        value_20 = local_t2p_l273_599ca134c8_0
        def value_21():
            def invoke(argument0):
                return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e(state, _Cell(argument0))
            def clone():
                return value_21()
            return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e), (state, ))
        value_22 = value_21()
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_70b6b05534 = False
def fn_packages_client_web_src_boot_client_ts_t_70b6b05534(state, local_t2p_l279_6d31a1df08_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_70b6b05534"
    if not _by_value:
        local_t2p_l279_6d31a1df08_0 = local_t2p_l279_6d31a1df08_0._value if not local_t2p_l279_6d31a1df08_0._state else local_t2p_l279_6d31a1df08_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_70b6b05534, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_cfff9b7372dd, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_70b6b05534:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_70b6b05534 = True
    try:
        value_2 = local_t2p_l279_6d31a1df08_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "failures_4483", True)
        local_t2p_l280_ccb2842d97_3 = value_3
        value_5 = local_t2p_l280_ccb2842d97_3
        value_6 = "push"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l281_864fd093f5_8 = value_8
        value_10 = local_t2p_l280_ccb2842d97_3
        value_11 = local_t2p_l281_864fd093f5_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l282_eccd916f33_12 = value_12
        value_14 = local_t2p_l282_eccd916f33_12
        value_15 = local_t2p_l280_ccb2842d97_3
        value_16 = local_t2p_l281_864fd093f5_8
        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l283_a60f7df81f_17 = value_17
        value_19 = local_t2p_l283_a60f7df81f_17
        value_20 = local_t2p_l279_6d31a1df08_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "name_4589", True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "name", value_21, True)
        value_23 = local_t2p_l283_a60f7df81f_17
        value_24 = local_t2p_l279_6d31a1df08_0
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, "state_4938", True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "reason", value_25, True)
        value_27 = local_t2p_l283_a60f7df81f_17
        value_28 = value_27
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l284_dfa7d30a39_30 = _Cell(value_30)
        value_32 = local_t2p_l284_dfa7d30a39_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l279_6d31a1df08_0
        def value_37():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d(state, _Cell(argument0))
            def clone():
                return value_37()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d), (state, ))
        value_38 = value_37()
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_dcf804126b = False
def fn_packages_client_web_src_boot_client_ts_t_dcf804126b(state, local_t2p_l292_88a9b18506_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_dcf804126b"
    if not _by_value:
        local_t2p_l292_88a9b18506_0 = local_t2p_l292_88a9b18506_0._value if not local_t2p_l292_88a9b18506_0._state else local_t2p_l292_88a9b18506_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_dcf804126b, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_dcf804126b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_dcf804126b = True
    try:
        value_2 = local_t2p_l292_88a9b18506_0
        value_3 = local_t2p_l292_88a9b18506_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "state_4938", True)
        value_5 = "active"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l292_88a9b18506_0
        def value_12():
            def invoke(argument0):
                return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_2576016061(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_2576016061, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_2576016061), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4 = False
def fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4(state, local_t2p_l302_10e8864d93_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4"
    if not _by_value:
        local_t2p_l302_10e8864d93_0 = local_t2p_l302_10e8864d93_0._value if not local_t2p_l302_10e8864d93_0._state else local_t2p_l302_10e8864d93_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4, unit_a28d0c353178, unit_cab6e4404491
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        _linked_fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4 = True
    try:
        value_2 = local_t2p_l302_10e8864d93_0
        value_3 = local_t2p_l302_10e8864d93_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "importError_4664", value_4, True)
        value_6 = local_t2p_l302_10e8864d93_0
        def value_7():
            def invoke(argument0):
                return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_485e6be4b8(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_485e6be4b8, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_485e6be4b8), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_d99a62d205 = False
def fn_packages_client_web_src_boot_client_ts_t_d99a62d205(state, local_t2p_l311_53ad2dc0e0_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_d99a62d205"
    if not _by_value:
        local_t2p_l311_53ad2dc0e0_0 = local_t2p_l311_53ad2dc0e0_0._value if not local_t2p_l311_53ad2dc0e0_0._state else local_t2p_l311_53ad2dc0e0_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_d99a62d205, unit_a28d0c353178, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_d99a62d205:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_d99a62d205 = True
    try:
        value_2 = local_t2p_l311_53ad2dc0e0_0
        value_3 = local_t2p_l311_53ad2dc0e0_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "name_4589", value_4, True)
        value_6 = local_t2p_l311_53ad2dc0e0_0
        def value_7():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_cdde4e386f(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_cdde4e386f, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_cdde4e386f), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a = False
def fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a(state, local_t2p_l355_f589554cb5_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a"
    if not _by_value:
        local_t2p_l355_f589554cb5_0 = local_t2p_l355_f589554cb5_0._value if not local_t2p_l355_f589554cb5_0._state else local_t2p_l355_f589554cb5_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a = True
    try:
        value_2 = local_t2p_l355_f589554cb5_0
        def value_3():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_25047411db(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_25047411db, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_25047411db), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_9d8417f592 = False
def fn_packages_client_web_src_boot_client_ts_t_9d8417f592(state, local_t2p_l367_14d9630820_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_9d8417f592"
    if not _by_value:
        local_t2p_l367_14d9630820_0 = local_t2p_l367_14d9630820_0._value if not local_t2p_l367_14d9630820_0._state else local_t2p_l367_14d9630820_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_9d8417f592, unit_71f191ac0b89, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_9d8417f592:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_9d8417f592 = True
    try:
        value_2 = local_t2p_l367_14d9630820_0
        value_3 = local_t2p_l367_14d9630820_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "fiber_6432", value_4, True)
        value_6 = local_t2p_l367_14d9630820_0
        def value_7():
            def invoke(argument0):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_4142c1cefe(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_4142c1cefe, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_4142c1cefe), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts___c28d82013e = False
def fn_packages_client_web_src_boot_client_ts___c28d82013e(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts___c28d82013e"
    global _linked_fn_packages_client_web_src_boot_client_ts___c28d82013e, unit_71f191ac0b89
    if not _linked_fn_packages_client_web_src_boot_client_ts___c28d82013e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        _linked_fn_packages_client_web_src_boot_client_ts___c28d82013e = True
    try:
        value_1 = unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts___e7b840355e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
