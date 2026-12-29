# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981 = False
def fn_packages_client_web_src_boot_client_ts_t_18126a3981(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_18126a3981"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981, unit_5f1acd6a945c, unit_6c5cccf173a0, unit_b302c8ce0eaa, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("bootClient")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("bootClient_2843")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_4b0446d136(state)
                    def clone():
                        return value_5()
                    return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_4b0446d136, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_4b0446d136), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("assertEntriesActive")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("assertEntriesActive_4715")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_7d2f3cba06(state)
                    def clone():
                        return value_14()
                    return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_7d2f3cba06, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_7d2f3cba06), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l20_414de710bd_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = local_t2p_l20_414de710bd_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_48dec88ec6 = False
def fn_packages_client_web_src_boot_client_ts_t_48dec88ec6(state, local_t2p_l60_9f8a8b22eb_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_48dec88ec6"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_48dec88ec6, unit_a28d0c353178, unit_cab6e4404491
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_48dec88ec6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        _linked_fn_packages_client_web_src_boot_client_ts_t_48dec88ec6 = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("rows is not iterable")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_7d47a86aee(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_7d47a86aee, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_7d47a86aee), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_3470b47e7c = False
def fn_packages_client_web_src_boot_client_ts_t_3470b47e7c(state, local_t2p_l63_db453540ac_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_3470b47e7c"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_3470b47e7c, unit_6c5cccf173a0, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_3470b47e7c:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_3470b47e7c = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("rows_3272")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_5a7c0b3951(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_5a7c0b3951, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_5a7c0b3951), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_08f3b4c255 = False
def fn_packages_client_web_src_boot_client_ts_t_08f3b4c255(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_08f3b4c255"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_08f3b4c255, unit_4d89f1d7a209, unit_93e4950c2289
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_08f3b4c255:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        _linked_fn_packages_client_web_src_boot_client_ts_t_08f3b4c255 = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l71_410ee583b3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l69_b7c6e616fa_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l71_410ee583b3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_c7df8d3c65(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_fd0b87fa04 = False
def fn_packages_client_web_src_boot_client_ts_t_fd0b87fa04(state, local_t2p_l150_e87f8ce08f_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_fd0b87fa04"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_fd0b87fa04, unit_6c5cccf173a0, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d2858cf93062, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_fd0b87fa04:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_packages_client_web_src_boot_client_ts_t_fd0b87fa04 = True
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l150_e87f8ce08f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l150_e87f8ce08f_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("failures_4907")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l151_9fc4f6207a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l151_9fc4f6207a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "map"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l152_3241db987f_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l151_9fc4f6207a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l152_3241db987f_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l153_32630c5be0_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l153_32630c5be0_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l153_32630c5be0_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l151_9fc4f6207a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l152_3241db987f_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = _Cell("")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(1.0)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(True)
                            _stmt_stack[-1].append(value_32)
                            def value_33():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_bcdc202ddd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_33()
                                return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_bcdc202ddd, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_bcdc202ddd), (state, ))
                            value_34 = _roots.keep(value_33())
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_28, value_29, value_30, value_31, value_32, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l154_d6377fcd0c_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l154_d6377fcd0c_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_23, value_25, value_27, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l150_e87f8ce08f_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49():
                    def invoke(argument0):
                        return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_06c427c8d8(state, _Cell(argument0))
                    def clone():
                        return value_49()
                    return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_06c427c8d8, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_06c427c8d8), (state, ))
                value_50 = _roots.keep(value_49())
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_afe5809de0 = False
def fn_packages_client_web_src_boot_client_ts_t_afe5809de0(state, local_t2p_l272_de3e04135b_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_afe5809de0"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_afe5809de0, unit_a28d0c353178, unit_d2858cf93062
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_afe5809de0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        _linked_fn_packages_client_web_src_boot_client_ts_t_afe5809de0 = True
    with state._heap.frame(state, (local_t2p_l272_de3e04135b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l272_de3e04135b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("@t2:async:5771:5827:arguments")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_3, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l272_de3e04135b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_01eacf8e01(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_01eacf8e01, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_01eacf8e01), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_0eee2cce28 = False
def fn_packages_client_web_src_boot_client_ts_t_0eee2cce28(state, local_t2p_l279_6d31a1df08_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0eee2cce28"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0eee2cce28, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_cab6e4404491, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0eee2cce28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_packages_client_web_src_boot_client_ts_t_0eee2cce28 = True
    with state._heap.frame(state, (local_t2p_l279_6d31a1df08_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l279_6d31a1df08_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("failures_4907")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l280_ccb2842d97_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l280_ccb2842d97_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "push"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l281_864fd093f5_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l281_864fd093f5_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l280_ccb2842d97_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l281_864fd093f5_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l282_eccd916f33_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l282_eccd916f33_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l282_eccd916f33_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l280_ccb2842d97_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l281_864fd093f5_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_26)
                                    local_t2p_l283_a60f7df81f_26 = value_26
                                    _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l283_a60f7df81f_26
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("name")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l279_6d31a1df08_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("name_5013")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_29, value_30, value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l283_a60f7df81f_26
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("reason")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l279_6d31a1df08_0.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("state_5362")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_38, value_39, value_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l283_a60f7df81f_26
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l284_dfa7d30a39_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l284_dfa7d30a39_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_21, value_23, value_25, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l279_6d31a1df08_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                def value_58():
                    def invoke(argument0):
                        return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2(state, _Cell(argument0))
                    def clone():
                        return value_58()
                    return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2), (state, ))
                value_59 = _roots.keep(value_58())
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_757e8763bb = False
def fn_packages_client_web_src_boot_client_ts_t_757e8763bb(state, local_t2p_l294_45012bf809_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_757e8763bb"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_757e8763bb, unit_5f1acd6a945c, unit_680ca2b4839a, unit_93e4950c2289, unit_a28d0c353178, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_757e8763bb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import loader_status_0425777b31 as unit_680ca2b4839a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_web_src_boot_client_ts_t_757e8763bb = True
    with state._heap.frame(state, (local_t2p_l294_45012bf809_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l294_45012bf809_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_packages_client_web_src_loader_status_ts_e4659bac62.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("STATE_LABELS")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("STATE_LABELS")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l294_45012bf809_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("entry_4970")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("fiber")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("state")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_9, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l294_45012bf809_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_9242609251(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_9242609251, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_9242609251), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_828fa5190c = False
def fn_packages_client_web_src_boot_client_ts_t_828fa5190c(state, local_t2p_l309_1a90556cb8_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_828fa5190c"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_828fa5190c, unit_a28d0c353178, unit_a3f5c78ce292, unit_cd5b24ca1017
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_828fa5190c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        _linked_fn_packages_client_web_src_boot_client_ts_t_828fa5190c = True
    with state._heap.frame(state, (local_t2p_l309_1a90556cb8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l309_1a90556cb8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l309_1a90556cb8_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_e2ef5ab73f(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_e2ef5ab73f, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_e2ef5ab73f), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l309_1a90556cb8_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return fn_packages_client_web_src_boot_client_ts_t_757e8763bb(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(fn_packages_client_web_src_boot_client_ts_t_757e8763bb, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_757e8763bb), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b06003393e = False
def fn_packages_client_web_src_boot_client_ts_t_b06003393e(state, local_t2p_l358_0a0b7adb78_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b06003393e"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b06003393e, unit_4bfcc7e927f9, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b06003393e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_b06003393e = True
    with state._heap.frame(state, (local_t2p_l358_0a0b7adb78_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l358_0a0b7adb78_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l358_0a0b7adb78_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_2573759268(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_2573759268, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_2573759268), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
