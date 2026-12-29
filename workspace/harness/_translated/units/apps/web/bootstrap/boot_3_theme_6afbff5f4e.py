# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6 = False
def fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6(state) -> None:
    "Generated function: fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6"
    global _linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(0.0)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("() => {\n  const preference = \"system\"\n  const systemDark = preference === 'system'\n    && typeof matchMedia !== 'undefined'\n    && matchMedia('(prefers-color-scheme: dark)').matches\n  const dark = preference === 'dark' || systemDark\n  document.documentElement.dataset.dsThemeSource = preference\n  document.body.toggleAttribute('data-ds-dark-theme', dark)\n  document.body.style.setProperty(\"--dsh-content-font-size\", \"14px\")\n  document.body.style.setProperty(\"--dsh-code-font-size\", \"11px\")\n  document.body.style.setProperty(\"--dsh-terminal-font-size\", \"13px\")\n}")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_boot_3_theme_mjs_t2p_call_1____1471f7a433(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_6()
                    return _Function(fn_boot_3_theme_mjs_t2p_call_1____1471f7a433, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_call_1____1471f7a433), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1, value_2, value_3, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l1_135d58562b_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l1_135d58562b_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_10, value_12, value_17, value_18, value_19)
                _stmt_stack[-1].append(value_20)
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

def fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4(state) -> None:
    "Generated function: fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6(state)
                local_t2p_l2_2f5406a576_1 = value_1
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

def fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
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

_linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf = False
def fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf(state) -> None:
    "Generated function: fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf"
    global _linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.get()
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
                value_4 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.get()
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
                value_7 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.get()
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

def fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l4_683efe3e44_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l4_683efe3e44_1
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

def fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l5_b0cb50bf84_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l5_b0cb50bf84_1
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

_linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16 = False
def fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2):
    "Generated function: fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16"
    global _linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16, unit_51fda80c043a, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("preference")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l9_48b1474cb7_6 = value_6
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_6)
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
                value_8 = _Cell("systemDark")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l10_bfb1783f2d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_10)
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
                value_12 = _Cell("dark")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l11_3de17e38ad_14 = value_14
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_14)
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
                value_16 = local_t2p_l9_48b1474cb7_6
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = "system"
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_20)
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
            with _roots.heap.statement_context:
                value_22 = local_t2p_l10_bfb1783f2d_10
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l9_48b1474cb7_6
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "system"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_27, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l12_ce5cecb714_33 = _roots.bind(_Cell(value_33))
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
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_35 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_35:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l12_ce5cecb714_33.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_37)
                                    if value_38:
                                        def value_39():
                                            _stmt_stack.append([])
                                            try:
                                                value_40 = _Cell("matchMedia")
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = _Cell(True)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_40, value_41)
                                                value_43 = value_42
                                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = "undefined"
                                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_45, value_48)
                                                value_50 = not (value_49)
                                                value_51 = value_50
                                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                                                _stmt_stack[-1].append(value_52)
                                                local_t2p_l12_ce5cecb714_33.value = value_52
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
                                        value_39()
                                    else:
                                        def value_53():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_53()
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
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l12_ce5cecb714_33.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_55)
                                    if value_56:
                                        def value_57():
                                            with _roots.heap.statement_context:
                                                value_58 = _Cell("matchMedia")
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(True)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_64 = "(prefers-color-scheme: dark)"
                                                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                        value_66 = _Cell(value_65)
                                                        value_67 = _Vector([value_66], 1)
                                                        local_t2p_l13_7c5e0b83ce_67 = _roots.bind(_Cell(value_67))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_69 = _roots.keep(local_t2p_l13_7c5e0b83ce_67)
                                                    value_70 = value_69
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell("matchMedia")
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(True)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_61, value_63, value_71, value_72, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell("matches")
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_75, value_76)
                                                _stmt_stack[-1].append(value_77)
                                                local_t2p_l12_ce5cecb714_33.value = value_77
                                        value_57()
                                    else:
                                        def value_78():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_78()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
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
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_79 = local_t2p_l12_ce5cecb714_33.get()
                    _stmt_stack[-1].append(value_79)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_81)
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l11_3de17e38ad_14
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l9_48b1474cb7_6
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = "dark"
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_88, value_91)
                        value_93 = value_92
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l14_1e0578a88a_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_94)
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
                    value_96 = local_t2p_l14_1e0578a88a_94
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_97)
                    if value_98:
                        value_100 = local_t2p_l14_1e0578a88a_94
                        value_99 = value_100
                    else:
                        value_101 = local_t2p_l10_bfb1783f2d_10
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_99 = value_103
                    value_104 = _roots.keep(value_99)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_105)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_107 = _Cell("document")
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(True)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("documentElement")
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_110, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("dataset")
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_113, value_114)
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l15_c11a0aeb31_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_115)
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
                        value_117 = "dsThemeSource"
                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                        local_t2p_l16_0ee134e0ea_118 = value_118
                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_118)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_120 = local_t2p_l9_48b1474cb7_6
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                            _stmt_stack[-1].append(value_122)
                            local_t2p_l17_abcbcd630c_122 = value_122
                            _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_122)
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
                            value_124 = local_t2p_l15_c11a0aeb31_115
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l16_0ee134e0ea_118
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l17_abcbcd630c_122
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(True)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_125, value_127, value_129, value_130)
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
                        value_132 = local_t2p_l17_abcbcd630c_122
                        value_133 = value_132
                    value_134 = _roots.keep(value_133)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_135 = _Cell("document")
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(True)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_135, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("body")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l18_8601e4b9fd_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_140)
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
                        value_142 = local_t2p_l18_8601e4b9fd_140
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = "toggleAttribute"
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_143, value_146)
                        _stmt_stack[-1].append(value_147)
                        local_t2p_l19_4c1a73dcb3_147 = value_147
                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_147)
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
                        value_149 = local_t2p_l18_8601e4b9fd_140
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l19_4c1a73dcb3_147
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_150, value_152)
                        _stmt_stack[-1].append(value_153)
                        local_t2p_l20_414de710bd_153 = value_153
                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_153)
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
                    value_155 = local_t2p_l20_414de710bd_153
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = local_t2p_l18_8601e4b9fd_140
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = local_t2p_l19_4c1a73dcb3_147
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_161 = "data-ds-dark-theme"
                            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l11_3de17e38ad_14
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _roots.keep(_Vector([value_163, value_167], 2))
                            local_t2p_l21_5df930dc86_168 = _roots.bind(_Cell(value_168))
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
                        value_170 = _roots.keep(local_t2p_l21_5df930dc86_168)
                        value_171 = value_170
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_156, value_158, value_160, value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = value_173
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_175 = _Cell("document")
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(True)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_175, value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("body")
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_178, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell("style")
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_181, value_182)
                        _stmt_stack[-1].append(value_183)
                        local_t2p_l22_ac72df1520_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l22_ac72df1520_183)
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
                        value_185 = local_t2p_l22_ac72df1520_183
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = "setProperty"
                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_186, value_189)
                        _stmt_stack[-1].append(value_190)
                        local_t2p_l23_70c7383ef8_190 = value_190
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_190)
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
                        value_192 = local_t2p_l22_ac72df1520_183
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l23_70c7383ef8_190
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_193, value_195)
                        _stmt_stack[-1].append(value_196)
                        local_t2p_l24_80c640f929_196 = value_196
                        _roots.scopes[-1].append(local_t2p_l24_80c640f929_196)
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
                    value_198 = local_t2p_l24_80c640f929_196
                    value_199 = _Cell(value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = local_t2p_l22_ac72df1520_183
                    value_201 = _Cell(value_200)
                    _stmt_stack[-1].append(value_201)
                    value_202 = local_t2p_l23_70c7383ef8_190
                    value_203 = _Cell(value_202)
                    _stmt_stack[-1].append(value_203)
                    with _roots.heap.scope_context:
                        try:
                            value_204 = "--dsh-content-font-size"
                            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                            value_206 = _Cell(value_205)
                            value_207 = "14px"
                            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                            value_209 = _Cell(value_208)
                            value_210 = _Vector([value_206, value_209], 2)
                            local_t2p_l25_e68f9c066f_210 = _roots.bind(_Cell(value_210))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_212 = _roots.keep(local_t2p_l25_e68f9c066f_210)
                        value_213 = value_212
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_199, value_201, value_203, value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = value_215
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_217 = _Cell("document")
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(True)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_217, value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell("body")
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_220, value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell("style")
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_223, value_224)
                        _stmt_stack[-1].append(value_225)
                        local_t2p_l26_3953cfda15_225 = value_225
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_225)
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
                        value_227 = local_t2p_l26_3953cfda15_225
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = "setProperty"
                        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_229,))
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_228, value_231)
                        _stmt_stack[-1].append(value_232)
                        local_t2p_l27_bbe1d21ecf_232 = value_232
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_232)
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
                        value_234 = local_t2p_l26_3953cfda15_225
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = local_t2p_l27_bbe1d21ecf_232
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_235, value_237)
                        _stmt_stack[-1].append(value_238)
                        local_t2p_l28_fa5f01525c_238 = value_238
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_238)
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
                    value_240 = local_t2p_l28_fa5f01525c_238
                    value_241 = _Cell(value_240)
                    _stmt_stack[-1].append(value_241)
                    value_242 = local_t2p_l26_3953cfda15_225
                    value_243 = _Cell(value_242)
                    _stmt_stack[-1].append(value_243)
                    value_244 = local_t2p_l27_bbe1d21ecf_232
                    value_245 = _Cell(value_244)
                    _stmt_stack[-1].append(value_245)
                    with _roots.heap.scope_context:
                        try:
                            value_246 = "--dsh-code-font-size"
                            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                            value_248 = _Cell(value_247)
                            value_249 = "11px"
                            value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                            value_251 = _Cell(value_250)
                            value_252 = _Vector([value_248, value_251], 2)
                            local_t2p_l29_4c5d1997b2_252 = _roots.bind(_Cell(value_252))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_254 = _roots.keep(local_t2p_l29_4c5d1997b2_252)
                        value_255 = value_254
                    value_256 = _Cell(value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_241, value_243, value_245, value_256)
                    _stmt_stack[-1].append(value_257)
                    value_258 = value_257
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_259 = _Cell("document")
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(True)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_259, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell("body")
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_262, value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell("style")
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_265, value_266)
                        _stmt_stack[-1].append(value_267)
                        local_t2p_l30_f4b3324412_267 = value_267
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_267)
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
                        value_269 = local_t2p_l30_f4b3324412_267
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = "setProperty"
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_270, value_273)
                        _stmt_stack[-1].append(value_274)
                        local_t2p_l31_c45a39a612_274 = value_274
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_274)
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
                        value_276 = local_t2p_l30_f4b3324412_267
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = local_t2p_l31_c45a39a612_274
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_277, value_279)
                        _stmt_stack[-1].append(value_280)
                        local_t2p_l32_adacdc6612_280 = value_280
                        _roots.scopes[-1].append(local_t2p_l32_adacdc6612_280)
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
                    value_282 = local_t2p_l32_adacdc6612_280
                    value_283 = _Cell(value_282)
                    _stmt_stack[-1].append(value_283)
                    value_284 = local_t2p_l30_f4b3324412_267
                    value_285 = _Cell(value_284)
                    _stmt_stack[-1].append(value_285)
                    value_286 = local_t2p_l31_c45a39a612_274
                    value_287 = _Cell(value_286)
                    _stmt_stack[-1].append(value_287)
                    with _roots.heap.scope_context:
                        try:
                            value_288 = "--dsh-terminal-font-size"
                            value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                            value_290 = _Cell(value_289)
                            value_291 = "13px"
                            value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                            value_293 = _Cell(value_292)
                            value_294 = _Vector([value_290, value_293], 2)
                            local_t2p_l33_2273933e52_294 = _roots.bind(_Cell(value_294))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_296 = _roots.keep(local_t2p_l33_2273933e52_294)
                        value_297 = value_296
                    value_298 = _Cell(value_297)
                    _stmt_stack[-1].append(value_298)
                    value_299 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_283, value_285, value_287, value_298)
                    _stmt_stack[-1].append(value_299)
                    value_300 = value_299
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
                value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_301)
                return value_301
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_boot_3_theme_mjs_t2p_call_1____1471f7a433(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3):
    "Generated function: fn_boot_3_theme_mjs_t2p_call_1____1471f7a433"
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37_91a9f6584d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

def fn_boot_3_theme_mjs_t2p_module_reference_bo_1287c5a4d9(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_reference_bo_1287c5a4d9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7 = False
def fn_boot_3_theme_mjs__initialization_____a80db9f5c7(state) -> None:
    "Generated function: fn_boot_3_theme_mjs__initialization_____a80db9f5c7"
    global _linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175(state)
                    def clone():
                        return value_3()
                    return _Function(fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4(state)
                    def clone():
                        return value_6()
                    return _Function(fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4), (state, ))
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
                value_10 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f(state)
                    def clone():
                        return value_12()
                    return _Function(fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5(state)
                    def clone():
                        return value_15()
                    return _Function(fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5), (state, ))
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

_linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67 = False
def fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67"
    global _linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67 = True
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

def fn_boot_3_theme_mjs__initialization_cell____2641d1e730(state) -> None:
    "Generated function: fn_boot_3_theme_mjs__initialization_cell____2641d1e730"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_boot_3_theme_mjs__initialization_____a80db9f5c7(state)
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
