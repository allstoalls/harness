# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282 = False
def fn_packages_client_web_src_boot_client_ts_t_1a37e55282(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1a37e55282"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282, unit_73e301235121, unit_9cf40e83cb9a, unit_b302c8ce0eaa, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_boot_client_ts_r_e278dab6be.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Set")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_7 = "@deepseek-ai/dsh-client-modules"
                                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                                value_9 = _Cell(value_8)
                                value_10 = "@deepseek-ai/dsh-api-session-controller"
                                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                                value_12 = _Cell(value_11)
                                value_13 = "@deepseek-ai/dsh-client-ui-renderer"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                value_15 = _Cell(value_14)
                                value_16 = "@deepseek-ai/dsh-client-ui-layout"
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                                value_18 = _Cell(value_17)
                                value_19 = "@deepseek-ai/dsh-client-ui-session"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                value_21 = _Cell(value_20)
                                value_22 = "@deepseek-ai/dsh-client-ui-session-status"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                value_24 = _Cell(value_23)
                                value_25 = "@deepseek-ai/dsh-client-ui-chat"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                value_27 = _Cell(value_26)
                                value_28 = "@deepseek-ai/dsh-client-ui-sidebar"
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                value_30 = _Cell(value_29)
                                value_31 = _Vector([value_9, value_12, value_15, value_18, value_21, value_24, value_27, value_30], 8)
                                local_t2p_l17_abcbcd630c_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l17_abcbcd630c_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _roots.keep(_Vector([value_37], 1))
                        local_t2p_l18_8601e4b9fd_38 = _roots.bind(_Cell(value_38))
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
                    value_40 = _roots.keep(local_t2p_l18_8601e4b9fd_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_6, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_44)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899 = False
def fn_packages_client_web_src_boot_client_ts_t_b533ddb899(state, local_t2p_l35_b2aa569bbd_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b533ddb899"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899, unit_978244ecfe9e, unit_a28d0c353178, unit_e1a6172a35cc, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_8b20f8030c(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_8b20f8030c, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_8b20f8030c), (state, ))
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
                        value_13 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e = False
def fn_packages_client_web_src_boot_client_ts_t_1028a8da5e(state, local_t2p_l42_cf6373f4d7_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1028a8da5e"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e, unit_38893bb4b46f, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l42_cf6373f4d7_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l42_cf6373f4d7_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("loader_2560")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l43_afdf41e8b9_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_7)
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
                        value_9 = local_t2p_l43_afdf41e8b9_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "entries"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l44_98e87f3811_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_14)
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
                        value_16 = local_t2p_l43_afdf41e8b9_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l44_98e87f3811_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l45_43479e4ff3_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_20)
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
                    value_22 = local_t2p_l45_43479e4ff3_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l43_afdf41e8b9_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l44_98e87f3811_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l46_1d7e83e9bb_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l46_1d7e83e9bb_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_35)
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
                value_37 = local_t2p_l42_cf6373f4d7_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39():
                    def invoke(argument0):
                        return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1(state, _Cell(argument0))
                    def clone():
                        return value_39()
                    return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1), (state, ))
                value_40 = _roots.keep(value_39())
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_41)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5 = False
def fn_packages_client_web_src_boot_client_ts_t_250babc1f5(state, local_t2p_l60_9f8a8b22eb_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_250babc1f5"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5 = True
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
                        return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb = False
def fn_packages_client_web_src_boot_client_ts_t_06af1e8beb(state, local_t2p_l103_c6600a5705_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_06af1e8beb"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb, unit_5f1acd6a945c, unit_67d294ad5d03, unit_a28d0c353178, unit_a3f5c78ce292, unit_cd5b24ca1017, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src import index_b5ef427193 as unit_67d294ad5d03
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb = True
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l103_c6600a5705_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l103_c6600a5705_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("ctx_2488")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l104_7e36effbcb_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_7)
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
                        value_9 = local_t2p_l104_7e36effbcb_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "use"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l105_94afa48e74_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_14)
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
                        value_16 = local_t2p_l104_7e36effbcb_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l105_94afa48e74_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l106_ce297db04e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l106_ce297db04e_20)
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
                    value_22 = local_t2p_l106_ce297db04e_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l104_7e36effbcb_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l105_94afa48e74_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("default")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("Loader")
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_29, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _roots.keep(_Vector([value_33], 1))
                            local_t2p_l107_4e12ac27c8_34 = _roots.bind(_Cell(value_34))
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
                        value_36 = _roots.keep(local_t2p_l107_4e12ac27c8_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_41)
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
                value_43 = local_t2p_l103_c6600a5705_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke(argument0):
                        return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_89bfc314b7(state, _Cell(argument0))
                    def clone():
                        return value_45()
                    return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_89bfc314b7, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_89bfc314b7), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_47)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff = False
def fn_packages_client_web_src_boot_client_ts_t_0849b87eff(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0849b87eff"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff, unit_93e4950c2289, unit_c5fed1039dd5
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff = True
    with state._heap.frame(state, (local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l149_a3697c3e83_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l147_f90dc91665_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l149_a3697c3e83_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_fce7c254f9(state, value_6, value_8, value_10, value_15)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb = False
def fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb(state, local_t2p_l293_f687b2b006_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb = True
    with state._heap.frame(state, (local_t2p_l293_f687b2b006_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l293_f687b2b006_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("state_4938")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l293_f687b2b006_0.get()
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
                value_10 = local_t2p_l293_f687b2b006_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_dcf804126b(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_dcf804126b, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_dcf804126b), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_239230b551 = False
def fn_packages_client_web_src_boot_client_ts_t_239230b551(state, local_t2p_l309_1a90556cb8_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_239230b551"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_239230b551, unit_5235196eaa86, unit_978244ecfe9e, unit_a28d0c353178, unit_cd5b24ca1017
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_239230b551:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        _linked_fn_packages_client_web_src_boot_client_ts_t_239230b551 = True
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
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l309_1a90556cb8_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_31db5428c7(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_31db5428c7, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_31db5428c7), (state, ))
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
                                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_d0989a899a(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_d0989a899a, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_d0989a899a), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_661857332d = False
def fn_packages_client_web_src_boot_client_ts_t_661857332d(state, local_t2p_l316_152145f1e3_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_661857332d"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_661857332d, unit_a28d0c353178, unit_ea5f73aae547, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_661857332d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_661857332d = True
    with state._heap.frame(state, (local_t2p_l316_152145f1e3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l316_152145f1e3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3)
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l316_152145f1e3_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        def value_7():
                            def invoke(argument0):
                                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_9)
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
                        value_11 = local_t2p_l316_152145f1e3_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13():
                            def invoke(argument0):
                                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd(state, _Cell(argument0))
                            def clone():
                                return value_13()
                            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_15)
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
