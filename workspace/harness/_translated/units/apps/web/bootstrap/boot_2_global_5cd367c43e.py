# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e = False
def fn_boot_2_global_mjs_t2p_top_0____a923f6238e(state) -> None:
    "Generated function: fn_boot_2_global_mjs_t2p_top_0____a923f6238e"
    global _linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("globalThis")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(True)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l1_135d58562b_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_3)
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
                        value_5 = "__DSH_BOOT__"
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_5,))
                        local_t2p_l2_2f5406a576_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_8 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = _Cell(True)
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_8, value_9)
                                    _stmt_stack[-1].append(value_10)
                                    local_t2p_l3_4724bf89c3_10 = value_10
                                    _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_10)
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
                                    value_12 = local_t2p_l3_4724bf89c3_10
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = "parse"
                                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_13, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l4_683efe3e44_17 = value_17
                                    _roots.scopes[-1].append(local_t2p_l4_683efe3e44_17)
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
                                    value_19 = local_t2p_l3_4724bf89c3_10
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = local_t2p_l4_683efe3e44_17
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                                    _stmt_stack[-1].append(value_23)
                                    local_t2p_l5_b0cb50bf84_23 = value_23
                                    _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_23)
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
                                value_25 = local_t2p_l5_b0cb50bf84_23
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l3_4724bf89c3_10
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l4_683efe3e44_17
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    try:
                                        value_31 = "{\"rev\":\"dc15700f8544\",\"release\":{\"version\":\"0.3.0-rc.2\"},\"entries\":[{\"id\":\"@deepseek-ai/dsh-client-modules\",\"url\":\"plugins/??@deepseek-ai/dsh-client-modules/client.js&rev=432f0c05a570\",\"rev\":\"432f0c05a570\",\"inject\":[],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-script-realm\",\"url\":\"plugins/??@deepseek-ai/dsh-client-script-realm/client.js&rev=c2acf8e72c47\",\"rev\":\"c2acf8e72c47\"},{\"id\":\"@deepseek-ai/dsh-client-script-realm-iframe\",\"url\":\"plugins/??@deepseek-ai/dsh-client-script-realm-iframe/client.js&rev=df4f935a2a14\",\"rev\":\"df4f935a2a14\",\"external\":[\"@deepseek-ai/dsh-client-script-realm/client\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-layout\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-layout/client.js&rev=885f370f23b9\",\"rev\":\"885f370f23b9\",\"inject\":[\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-session\",\"@deepseek-ai/dsh-client-ui-theme\",\"@deepseek-ai/dsh-client-shortcuts\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-react\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-react/client.js&rev=4c5398d6298f\",\"rev\":\"4c5398d6298f\",\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-slots\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-slots/client.js&rev=43a7efc74f47\",\"rev\":\"43a7efc74f47\",\"inject\":[],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-renderer\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-renderer/client.js&rev=254326aacfe2\",\"rev\":\"254326aacfe2\",\"inject\":[\"@deepseek-ai/dsh-client-modules\"],\"immediately\":true}],\"batches\":[{\"phase\":\"bootstrap\",\"url\":\"plugins/??@deepseek-ai/dsh-client-modules/client.js&rev=f40ffbdb89b3\",\"rev\":\"f40ffbdb89b3\",\"entries\":[\"@deepseek-ai/dsh-client-modules\"]},{\"phase\":\"application\",\"url\":\"plugins/??@deepseek-ai/dsh-client-script-realm/client.js,@deepseek-ai/dsh-client-script-realm-iframe/client.js,@deepseek-ai/dsh-client-ui-layout/client.js,@deepseek-ai/dsh-client-ui-react/client.js,@deepseek-ai/dsh-client-ui-slots/client.js,@deepseek-ai/dsh-client-ui-renderer/client.js&rev=2d498f4ecff4\",\"rev\":\"2d498f4ecff4\",\"entries\":[\"@deepseek-ai/dsh-client-script-realm\",\"@deepseek-ai/dsh-client-script-realm-iframe\",\"@deepseek-ai/dsh-client-ui-layout\",\"@deepseek-ai/dsh-client-ui-react\",\"@deepseek-ai/dsh-client-ui-slots\",\"@deepseek-ai/dsh-client-ui-renderer\"]}]}"
                                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_31,))
                                        value_33 = _Cell(value_32)
                                        value_34 = _Vector([value_33], 1)
                                        local_t2p_l6_67104717c4_34 = _roots.bind(_Cell(value_34))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_36 = _roots.keep(local_t2p_l6_67104717c4_34)
                                    value_37 = value_36
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_26, value_28, value_30, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = value_39
                            local_t2p_l7_cf2c831fd4_40 = value_40
                            _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_40)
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
                            value_42 = local_t2p_l1_135d58562b_3
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l2_2f5406a576_6
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l7_cf2c831fd4_40
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(True)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_43, value_45, value_47, value_48)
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
                        value_50 = local_t2p_l7_cf2c831fd4_40
                        value_51 = value_50
                    value_52 = _roots.keep(value_51)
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

def fn_boot_2_global_mjs_t2p_module_body____0b714e3abe(state) -> None:
    "Generated function: fn_boot_2_global_mjs_t2p_module_body____0b714e3abe"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_boot_2_global_mjs_t2p_top_0____a923f6238e(state)
                local_t2p_l8_73d7c64049_1 = value_1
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

def fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l9_48b1474cb7_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l9_48b1474cb7_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45 = False
def fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45(state) -> None:
    "Generated function: fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45"
    global _linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
                value_4 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

def fn_boot_2_global_mjs_t2p_module_exports____406743add4(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_exports____406743add4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l10_bfb1783f2d_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l10_bfb1783f2d_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l11_3de17e38ad_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l11_3de17e38ad_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_boot_2_global_mjs_t2p_module_reference_b_3feb45c994(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_reference_b_3feb45c994"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_boot_2_global_mjs__initialization_____8487d0d35c = False
def fn_boot_2_global_mjs__initialization_____8487d0d35c(state) -> None:
    "Generated function: fn_boot_2_global_mjs__initialization_____8487d0d35c"
    global _linked_fn_boot_2_global_mjs__initialization_____8487d0d35c, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_2_global_mjs__initialization_____8487d0d35c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_2_global_mjs__initialization_____8487d0d35c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8(state)
                    def clone():
                        return value_3()
                    return _Function(fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_boot_2_global_mjs_t2p_module_body____0b714e3abe(state)
                    def clone():
                        return value_6()
                    return _Function(fn_boot_2_global_mjs_t2p_module_body____0b714e3abe, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_body____0b714e3abe), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_boot_2_global_mjs_t2p_module_exports____406743add4(state)
                    def clone():
                        return value_12()
                    return _Function(fn_boot_2_global_mjs_t2p_module_exports____406743add4, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_exports____406743add4), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1(state)
                    def clone():
                        return value_15()
                    return _Function(fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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

_linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5 = False
def fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5"
    global _linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5, unit_fa6768f26563
    if not _linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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

def fn_boot_2_global_mjs__initialization_cell___e307542d8d(state) -> None:
    "Generated function: fn_boot_2_global_mjs__initialization_cell___e307542d8d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_boot_2_global_mjs__initialization_____8487d0d35c(state)
                return value_1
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
