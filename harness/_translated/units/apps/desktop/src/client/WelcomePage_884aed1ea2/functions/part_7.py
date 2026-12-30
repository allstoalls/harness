# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176, unit_54c15ed27d95, unit_612020e31128, unit_a11802fd0268, unit_c0be01d7a087
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176:
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from harness._translated.units.packages.client.ui_primitives.src.client import Toast_5f63fe5c59 as unit_612020e31128
        from harness._translated.units.packages.client.ui_primitives.src.client import StateDot_65be7c39fe as unit_a11802fd0268
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
                value_8 = _Cell(value_7)
                value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
                local_t2p_l33760_6ed3bf65e1_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l33760_6ed3bf65e1_9
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9, unit_17812333fffb, unit_4db93d484f69, unit_5f1acd6a945c, unit_967f0af1c07f
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("jsx")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("react/jsx-runtime")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8(state)
                    def clone():
                        return value_3()
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("jsxs")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("react/jsx-runtime")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8(state)
                    def clone():
                        return value_10()
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Fragment")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("react/jsx-runtime")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8(state)
                    def clone():
                        return value_17()
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("useCallback")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("react")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d(state)
                    def clone():
                        return value_24()
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("useEffect")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("react")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d(state)
                    def clone():
                        return value_31()
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("useRef")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("react")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d(state)
                    def clone():
                        return value_38()
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("useState")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("react")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d(state)
                    def clone():
                        return value_45()
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("Toast")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("@deepseek-ai/dsh-client-ui-primitives/src/client/Toast.tsx")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__dcda59f030(state)
                    def clone():
                        return value_52()
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__dcda59f030, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__dcda59f030), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("StateDot")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("@deepseek-ai/dsh-client-ui-primitives/src/client/StateDot.tsx")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289(state)
                    def clone():
                        return value_59()
                    return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__057e7da289), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56, value_63], 9))
                local_t2p_l33762_7626eca1d0_64 = _roots.bind(_Cell(value_64))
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
                value_66 = local_t2p_l33762_7626eca1d0_64
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d, unit_c0be01d7a087
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d:
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1b354a0a9d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7(state, local_t2p_l33989_a699127580_0, local_t2p_l33990_3fed7cd3f3_1, local_t2p_l33991_6c2c0caa69_2, local_t2p_l33992_486c90dddd_3, local_t2p_l33993_52cdf5bd7c_4, local_t2p_l33994_2ccad250bc_5, local_t2p_l33995_6c1886fc98_6, local_t2p_l33996_1d45562f9e_7, local_t2p_l33997_77aaf1a1c2_8, local_t2p_l33998_3445b682a5_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7, unit_44f49a8c197a, unit_740b8e740103, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_5 as unit_44f49a8c197a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7 = True
    with state._heap.frame(state, (local_t2p_l33989_a699127580_0, local_t2p_l33990_3fed7cd3f3_1, local_t2p_l33991_6c2c0caa69_2, local_t2p_l33992_486c90dddd_3, local_t2p_l33993_52cdf5bd7c_4, local_t2p_l33994_2ccad250bc_5, local_t2p_l33995_6c1886fc98_6, local_t2p_l33996_1d45562f9e_7, local_t2p_l33997_77aaf1a1c2_8, local_t2p_l33998_3445b682a5_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33998_3445b682a5_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l33998_3445b682a5_9.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l33989_a699127580_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l33990_3fed7cd3f3_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l33991_6c2c0caa69_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l33992_486c90dddd_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l33993_52cdf5bd7c_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l33994_2ccad250bc_5.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l33995_6c1886fc98_6.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l33996_1d45562f9e_7.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l33997_77aaf1a1c2_8.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_722c8d56560652(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture3.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture4.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture5.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture6.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture7.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture8.get()
                                value_56 = _Cell(value_55)
                                return value_37(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56)
                            return _Function(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347, invoke, clone, state._function_code(unit_44f49a8c197a.fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_57 = _roots.keep(value_37(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_58)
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
                        value_60 = local_t2p_l33998_3445b682a5_9.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l33989_a699127580_0.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l33990_3fed7cd3f3_1.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l33991_6c2c0caa69_2.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l33992_486c90dddd_3.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l33993_52cdf5bd7c_4.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l33994_2ccad250bc_5.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l33995_6c1886fc98_6.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l33996_1d45562f9e_7.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l33997_77aaf1a1c2_8.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                            def clone():
                                value_82 = capture0.get()
                                value_83 = _storage._copy_722c8d56560652(value_82, True)
                                value_84 = _Cell(value_83)
                                value_85 = capture1.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture2.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture3.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture4.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture5.get()
                                value_94 = _Cell(value_93)
                                value_95 = capture6.get()
                                value_96 = _Cell(value_95)
                                value_97 = capture7.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture8.get()
                                value_100 = _Cell(value_99)
                                return value_81(value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
                            return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_101 = _roots.keep(value_81(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_61, value_102)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__980cf80ec7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__980cf80ec7(state, local_t2p_l34427_206ec73f8f_0, local_t2p_l34428_826340af89_1, local_t2p_l34429_ba5f05375b_2, local_t2p_l34430_6a17b59bf8_3, local_t2p_l34431_6ddd927718_4, local_t2p_l34432_936ae91b54_5, local_t2p_l34433_cd08ab722f_6, local_t2p_l34434_9421021831_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__980cf80ec7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__980cf80ec7, unit_6722b0d80339, unit_6e84211e0868, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__980cf80ec7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__980cf80ec7 = True
    with state._heap.frame(state, (local_t2p_l34427_206ec73f8f_0, local_t2p_l34428_826340af89_1, local_t2p_l34429_ba5f05375b_2, local_t2p_l34430_6a17b59bf8_3, local_t2p_l34431_6ddd927718_4, local_t2p_l34432_936ae91b54_5, local_t2p_l34433_cd08ab722f_6, local_t2p_l34434_9421021831_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34434_9421021831_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l34434_9421021831_7.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l34427_206ec73f8f_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l34428_826340af89_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l34429_ba5f05375b_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l34430_6a17b59bf8_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l34431_6ddd927718_4.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l34432_936ae91b54_5.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l34433_cd08ab722f_6.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_722c8d56560652(value_32, True)
                                value_34 = _Cell(value_33)
                                value_35 = capture1.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture2.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture3.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture4.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture5.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture6.get()
                                value_46 = _Cell(value_45)
                                return value_31(value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                            return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__efce0c9e22), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_48)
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
                        value_50 = local_t2p_l34434_9421021831_7.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l34427_206ec73f8f_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l34428_826340af89_1.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l34429_ba5f05375b_2.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l34430_6a17b59bf8_3.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l34431_6ddd927718_4.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l34432_936ae91b54_5.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l34433_cd08ab722f_6.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_68 = capture0.get()
                                value_69 = _storage._copy_722c8d56560652(value_68, True)
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture3.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture4.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture5.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture6.get()
                                value_82 = _Cell(value_81)
                                return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82)
                            return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_84)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690(state, local_t2p_l34579_a25a819112_0, local_t2p_l34580_803327a8eb_1, local_t2p_l34581_c8a14e9200_2, local_t2p_l34582_53d584398a_3, local_t2p_l34583_e115c6a6f1_4, local_t2p_l34584_59c37f9a0d_5, local_t2p_l34585_fadc8a9a37_6, local_t2p_l34586_d6f331d76a_7, local_t2p_l34587_c5bf3be376_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690, unit_47c3e1db9f26, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690 = True
    with state._heap.frame(state, (local_t2p_l34579_a25a819112_0, local_t2p_l34580_803327a8eb_1, local_t2p_l34581_c8a14e9200_2, local_t2p_l34582_53d584398a_3, local_t2p_l34583_e115c6a6f1_4, local_t2p_l34584_59c37f9a0d_5, local_t2p_l34585_fadc8a9a37_6, local_t2p_l34586_d6f331d76a_7, local_t2p_l34587_c5bf3be376_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34587_c5bf3be376_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l34583_e115c6a6f1_4.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("current")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l34588_bb1f4c3cf2_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l34588_bb1f4c3cf2_17)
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
                    value_19 = local_t2p_l34588_bb1f4c3cf2_17
                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21)
                    if value_22:
                        value_24 = local_t2p_l34584_59c37f9a0d_5.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("current")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l34587_c5bf3be376_8.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("current_4977")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_35)
                        value_37 = value_36
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        value_23 = value_38
                    else:
                        value_39 = local_t2p_l34588_bb1f4c3cf2_17
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_23 = value_40
                    value_41 = _roots.keep(value_23)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_11, value_42)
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
                value_44 = local_t2p_l34587_c5bf3be376_8.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l34579_a25a819112_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l34580_803327a8eb_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l34581_c8a14e9200_2.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l34582_53d584398a_3.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l34583_e115c6a6f1_4.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34584_59c37f9a0d_5.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l34585_fadc8a9a37_6.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l34586_d6f331d76a_7.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _storage._copy_722c8d56560652(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture1.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture2.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture3.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture4.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture5.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture6.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture7.get()
                        value_80 = _Cell(value_79)
                        return value_63(value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80)
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_81 = _roots.keep(value_63(value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_82)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120(state, local_t2p_l34698_06e0644be3_0, local_t2p_l34699_b3c8b939d9_1, local_t2p_l34700_3a42fd246a_2, local_t2p_l34701_5be17d980a_3, local_t2p_l34702_08e5ce4c84_4, local_t2p_l34703_65e3b0fecb_5, local_t2p_l34704_d47aefae2a_6, local_t2p_l34705_1e0971fd46_7, local_t2p_l34706_43aef689f9_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120, unit_4d89f1d7a209, unit_967f0af1c07f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__02b0481120 = True
    with state._heap.frame(state, (local_t2p_l34698_06e0644be3_0, local_t2p_l34699_b3c8b939d9_1, local_t2p_l34700_3a42fd246a_2, local_t2p_l34701_5be17d980a_3, local_t2p_l34702_08e5ce4c84_4, local_t2p_l34703_65e3b0fecb_5, local_t2p_l34704_d47aefae2a_6, local_t2p_l34705_1e0971fd46_7, local_t2p_l34706_43aef689f9_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l34700_3a42fd246a_2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l34707_a4c11d7f88_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l34707_a4c11d7f88_12)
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
                        value_14 = "current"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        local_t2p_l34708_404780060a_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l34708_404780060a_15)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l34709_489569e643_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l34709_489569e643_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l34707_a4c11d7f88_12
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l34708_404780060a_15
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l34709_489569e643_17
                            value_26 = _storage._copy_722c8d56560652(value_25, False)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_21, value_24, value_27, value_28)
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
                        value_30 = local_t2p_l34709_489569e643_17
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = value_31
                    value_33 = _roots.keep(value_32)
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
                value_34 = local_t2p_l34706_43aef689f9_8.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34698_06e0644be3_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34699_b3c8b939d9_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34700_3a42fd246a_2.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34701_5be17d980a_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l34702_08e5ce4c84_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l34703_65e3b0fecb_5.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l34704_d47aefae2a_6.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l34705_1e0971fd46_7.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                def value_53(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__84305ba83f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _storage._copy_722c8d56560652(value_54, True)
                        value_56 = _Cell(value_55)
                        value_57 = capture1.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture3.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture4.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture5.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture6.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture7.get()
                        value_70 = _Cell(value_69)
                        return value_53(value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70)
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__84305ba83f, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__84305ba83f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_71 = _roots.keep(value_53(value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_72)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d(state, local_t2p_l34877_f73d18e5c5_0, local_t2p_l34878_3f2a401081_1, local_t2p_l34879_a909125eef_2, local_t2p_l34880_d84429d83d_3, local_t2p_l34881_6cf51e62ad_4, local_t2p_l34882_91f3cb7dac_5, local_t2p_l34883_a59d0b7dda_6, local_t2p_l34884_800c03ed24_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d, unit_87b3dfcaf4a2, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__862a658e0d = True
    with state._heap.frame(state, (local_t2p_l34877_f73d18e5c5_0, local_t2p_l34878_3f2a401081_1, local_t2p_l34879_a909125eef_2, local_t2p_l34880_d84429d83d_3, local_t2p_l34881_6cf51e62ad_4, local_t2p_l34882_91f3cb7dac_5, local_t2p_l34883_a59d0b7dda_6, local_t2p_l34884_800c03ed24_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34884_800c03ed24_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34884_800c03ed24_7.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l34877_f73d18e5c5_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34878_3f2a401081_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34879_a909125eef_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34880_d84429d83d_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34881_6cf51e62ad_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34882_91f3cb7dac_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34883_a59d0b7dda_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture4.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture5.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture6.get()
                        value_45 = _Cell(value_44)
                        return value_30(value_33, value_35, value_37, value_39, value_41, value_43, value_45)
                    return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__df1b555505), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_46 = _roots.keep(value_30(value_17, value_19, value_21, value_23, value_25, value_27, value_29))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_10, value_14, value_47)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196(state, local_t2p_l34929_5af9c1f775_0, local_t2p_l34930_c28c05de76_1, local_t2p_l34931_1fa580af8f_2, local_t2p_l34932_d5b24304c1_3, local_t2p_l34933_e7e4752c22_4, local_t2p_l34934_f21515ca36_5, local_t2p_l34935_b81932272b_6, local_t2p_l34936_7188443cb2_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b3fb98d5dc0, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bc6acc0196 = True
    with state._heap.frame(state, (local_t2p_l34929_5af9c1f775_0, local_t2p_l34930_c28c05de76_1, local_t2p_l34931_1fa580af8f_2, local_t2p_l34932_d5b24304c1_3, local_t2p_l34933_e7e4752c22_4, local_t2p_l34934_f21515ca36_5, local_t2p_l34935_b81932272b_6, local_t2p_l34936_7188443cb2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34936_7188443cb2_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34934_f21515ca36_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l34937_f530a3a5ea_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l34937_f530a3a5ea_13)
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
                        value_15 = "current"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        local_t2p_l34938_ad8b7c9b86_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l34938_ad8b7c9b86_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l34937_f530a3a5ea_13
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l34938_ad8b7c9b86_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l34939_e1ec399f50_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l34939_e1ec399f50_26)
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
                        value_28 = local_t2p_l34939_e1ec399f50_26
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(1.0)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l34940_bdc5f0e42f_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l34940_bdc5f0e42f_32)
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
                        value_34 = local_t2p_l34937_f530a3a5ea_13
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l34938_ad8b7c9b86_16
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l34940_bdc5f0e42f_32
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_36, value_39, value_42, value_43)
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
                    value_45 = local_t2p_l34940_bdc5f0e42f_32
                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_48)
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
                value_50 = local_t2p_l34936_7188443cb2_7.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l34929_5af9c1f775_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l34930_c28c05de76_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34931_1fa580af8f_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l34932_d5b24304c1_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l34933_e7e4752c22_4.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l34934_f21515ca36_5.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l34935_b81932272b_6.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__4eac535e06(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _storage._copy_722c8d56560652(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture1.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture2.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture3.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture4.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture5.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture6.get()
                        value_82 = _Cell(value_81)
                        return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82)
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__4eac535e06, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__4eac535e06), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_84)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342(state, local_t2p_l35313_042c2847a5_0, local_t2p_l35314_a5b33f4670_1, local_t2p_l35315_80ddfc6bbf_2, local_t2p_l35316_ecc13ee0c5_3, local_t2p_l35317_525101eac5_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c4190f1342 = True
    with state._heap.frame(state, (local_t2p_l35313_042c2847a5_0, local_t2p_l35314_a5b33f4670_1, local_t2p_l35315_80ddfc6bbf_2, local_t2p_l35316_ecc13ee0c5_3, local_t2p_l35317_525101eac5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l35313_042c2847a5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l35317_525101eac5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35314_a5b33f4670_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35315_80ddfc6bbf_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__c70751918c(state, value_7, value_9, value_12, value_15)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8115a29ec = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f8115a29ec(state, local_t2p_l35460_b5dd6f6ead_0, local_t2p_l35461_de3756bb94_1, local_t2p_l35462_d1e34bc019_2, local_t2p_l35463_beaec42156_3, local_t2p_l35464_9692ab0256_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f8115a29ec"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8115a29ec, unit_740b8e740103
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8115a29ec:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8115a29ec = True
    with state._heap.frame(state, (local_t2p_l35460_b5dd6f6ead_0, local_t2p_l35461_de3756bb94_1, local_t2p_l35462_d1e34bc019_2, local_t2p_l35463_beaec42156_3, local_t2p_l35464_9692ab0256_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l35460_b5dd6f6ead_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l35464_9692ab0256_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35461_de3756bb94_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35462_d1e34bc019_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__aea55ff27b(state, value_7, value_9, value_12, value_15)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38(state)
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
