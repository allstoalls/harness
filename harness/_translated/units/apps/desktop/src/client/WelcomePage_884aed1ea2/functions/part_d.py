# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8, unit_54c15ed27d95
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8:
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__120e7948e8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7(state, local_t2p_l33927_ea445c9c87_0, local_t2p_l33928_dc67b3550a_1, local_t2p_l33929_98b5c1904c_2, local_t2p_l33930_1b76f7c1a3_3, local_t2p_l33931_d59a3a38e9_4, local_t2p_l33932_84d1acb9c8_5, local_t2p_l33933_95b579f489_6, local_t2p_l33934_8d43c280fa_7, local_t2p_l33935_1ecbb326fe_8, local_t2p_l33936_eac4bf5ee8_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ed9ccfcb7 = True
    with state._heap.frame(state, (local_t2p_l33927_ea445c9c87_0, local_t2p_l33928_dc67b3550a_1, local_t2p_l33929_98b5c1904c_2, local_t2p_l33930_1b76f7c1a3_3, local_t2p_l33931_d59a3a38e9_4, local_t2p_l33932_84d1acb9c8_5, local_t2p_l33933_95b579f489_6, local_t2p_l33934_8d43c280fa_7, local_t2p_l33935_1ecbb326fe_8, local_t2p_l33936_eac4bf5ee8_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33936_eac4bf5ee8_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l33927_ea445c9c87_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l33928_dc67b3550a_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l33929_98b5c1904c_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l33930_1b76f7c1a3_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l33931_d59a3a38e9_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l33932_84d1acb9c8_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l33933_95b579f489_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l33934_8d43c280fa_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l33935_1ecbb326fe_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _storage._copy_722c8d56560652(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture1.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture2.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture3.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture4.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture5.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture6.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture7.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture8.get()
                        value_51 = _Cell(value_50)
                        return value_32(value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__dc9a20ff9b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_52 = _roots.keep(value_32(value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_53)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4(state, local_t2p_l34260_9f7eeda8b7_0, local_t2p_l34261_79e51c50ba_1, local_t2p_l34262_e7e8ed18c8_2, local_t2p_l34263_641c99253a_3, local_t2p_l34264_b7d2dd0284_4, local_t2p_l34265_2b2cd21189_5, local_t2p_l34266_d7390c548b_6, local_t2p_l34267_12033a21d4_7, local_t2p_l34268_617d22d67c_8, local_t2p_l34269_61bb7ec5f8_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4, unit_433b077bddaa, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4 = True
    with state._heap.frame(state, (local_t2p_l34260_9f7eeda8b7_0, local_t2p_l34261_79e51c50ba_1, local_t2p_l34262_e7e8ed18c8_2, local_t2p_l34263_641c99253a_3, local_t2p_l34264_b7d2dd0284_4, local_t2p_l34265_2b2cd21189_5, local_t2p_l34266_d7390c548b_6, local_t2p_l34267_12033a21d4_7, local_t2p_l34268_617d22d67c_8, local_t2p_l34269_61bb7ec5f8_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34269_61bb7ec5f8_9.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("event_3612")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l34270_b4c0f2f06d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l34270_b4c0f2f06d_14)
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
                        value_16 = local_t2p_l34270_b4c0f2f06d_14
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "preventDefault"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l34271_8a40f5cce7_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l34271_8a40f5cce7_22)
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
                        value_24 = local_t2p_l34270_b4c0f2f06d_14
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l34271_8a40f5cce7_22
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l34272_ad8b15513e_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l34272_ad8b15513e_30)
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
                    value_32 = local_t2p_l34272_ad8b15513e_30
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l34270_b4c0f2f06d_14
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l34271_8a40f5cce7_22
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        try:
                            value_41 = _Vector([], 0)
                            local_t2p_l34273_9ade5b84c7_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l34273_9ade5b84c7_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_37, value_40, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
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
                value_48 = local_t2p_l34269_61bb7ec5f8_9.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l34260_9f7eeda8b7_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l34261_79e51c50ba_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l34262_e7e8ed18c8_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34263_641c99253a_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l34264_b7d2dd0284_4.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l34265_2b2cd21189_5.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l34266_d7390c548b_6.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l34267_12033a21d4_7.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l34268_617d22d67c_8.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _storage._copy_722c8d56560652(value_70, True)
                        value_72 = _Cell(value_71)
                        value_73 = capture1.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture2.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture3.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture4.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture5.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture6.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture7.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture8.get()
                        value_88 = _Cell(value_87)
                        return value_69(value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88)
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_89 = _roots.keep(value_69(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68))
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_49, value_90)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e(state, local_t2p_l34284_65f1b9c58f_0, local_t2p_l34285_4c7a54562a_1, local_t2p_l34286_7c971087ee_2, local_t2p_l34287_e8489bb8fc_3, local_t2p_l34288_dd976e23f9_4, local_t2p_l34289_c41be5560b_5, local_t2p_l34290_59ac32e0ed_6, local_t2p_l34291_2026641dde_7, local_t2p_l34292_f3d5d06fb7_8, local_t2p_l34293_a69de94e87_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e, unit_a28d0c353178, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad268d774e = True
    with state._heap.frame(state, (local_t2p_l34284_65f1b9c58f_0, local_t2p_l34285_4c7a54562a_1, local_t2p_l34286_7c971087ee_2, local_t2p_l34287_e8489bb8fc_3, local_t2p_l34288_dd976e23f9_4, local_t2p_l34289_c41be5560b_5, local_t2p_l34290_59ac32e0ed_6, local_t2p_l34291_2026641dde_7, local_t2p_l34292_f3d5d06fb7_8, local_t2p_l34293_a69de94e87_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34293_a69de94e87_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("event_3612")
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34293_a69de94e87_9.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_12, value_13, value_17)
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
                value_19 = local_t2p_l34293_a69de94e87_9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34284_65f1b9c58f_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34285_4c7a54562a_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34286_7c971087ee_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34287_e8489bb8fc_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34288_dd976e23f9_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34289_c41be5560b_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34290_59ac32e0ed_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34291_2026641dde_7.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34292_f3d5d06fb7_8.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, True)
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        return value_40(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_60 = _roots.keep(value_40(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_61)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638(state, local_t2p_l34377_fdf5dbbfe9_0, local_t2p_l34378_bc72c7ec1e_1, local_t2p_l34379_ee240ba915_2, local_t2p_l34380_09071f36f5_3, local_t2p_l34381_a494f5559d_4, local_t2p_l34382_6bba2c8413_5, local_t2p_l34383_71702b17ed_6, local_t2p_l34384_6658d3da99_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638 = True
    with state._heap.frame(state, (local_t2p_l34377_fdf5dbbfe9_0, local_t2p_l34378_bc72c7ec1e_1, local_t2p_l34379_ee240ba915_2, local_t2p_l34380_09071f36f5_3, local_t2p_l34381_a494f5559d_4, local_t2p_l34382_6bba2c8413_5, local_t2p_l34383_71702b17ed_6, local_t2p_l34384_6658d3da99_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34384_6658d3da99_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34377_fdf5dbbfe9_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34378_bc72c7ec1e_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34379_ee240ba915_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34380_09071f36f5_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34381_a494f5559d_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34382_6bba2c8413_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34383_71702b17ed_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture5.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture6.get()
                        value_41 = _Cell(value_40)
                        return value_26(value_29, value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c21f1ffa8b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_43)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286(state, local_t2p_l34410_179ad41e1f_0, local_t2p_l34411_346df6c5c0_1, local_t2p_l34412_2a194951e7_2, local_t2p_l34413_1cc10a58ad_3, local_t2p_l34414_638263adf9_4, local_t2p_l34415_0a921820fd_5, local_t2p_l34416_8765a214db_6, local_t2p_l34417_e41b840131_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286, unit_6722b0d80339, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286 = True
    with state._heap.frame(state, (local_t2p_l34410_179ad41e1f_0, local_t2p_l34411_346df6c5c0_1, local_t2p_l34412_2a194951e7_2, local_t2p_l34413_1cc10a58ad_3, local_t2p_l34414_638263adf9_4, local_t2p_l34415_0a921820fd_5, local_t2p_l34416_8765a214db_6, local_t2p_l34417_e41b840131_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34417_e41b840131_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34410_179ad41e1f_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34411_346df6c5c0_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34412_2a194951e7_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34413_1cc10a58ad_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34414_638263adf9_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34415_0a921820fd_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34416_8765a214db_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture5.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture6.get()
                        value_41 = _Cell(value_40)
                        return value_26(value_29, value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__891fa14155), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_43)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__40e9fe398d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__40e9fe398d(state, local_t2p_l34676_40e820a5a8_0, local_t2p_l34677_5cddb5f722_1, local_t2p_l34678_302ff0a64c_2, local_t2p_l34679_563cbc8f25_3, local_t2p_l34680_813a3d2ecf_4, local_t2p_l34681_e84cc6ecfe_5, local_t2p_l34682_3b57aabe0d_6, local_t2p_l34683_8d2b843498_7, local_t2p_l34684_c8500e6745_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__40e9fe398d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__40e9fe398d, unit_6e84211e0868, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__40e9fe398d:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__40e9fe398d = True
    with state._heap.frame(state, (local_t2p_l34676_40e820a5a8_0, local_t2p_l34677_5cddb5f722_1, local_t2p_l34678_302ff0a64c_2, local_t2p_l34679_563cbc8f25_3, local_t2p_l34680_813a3d2ecf_4, local_t2p_l34681_e84cc6ecfe_5, local_t2p_l34682_3b57aabe0d_6, local_t2p_l34683_8d2b843498_7, local_t2p_l34684_c8500e6745_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34684_c8500e6745_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("current_4977")
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34684_c8500e6745_8.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_11, value_12, value_16)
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
                value_18 = local_t2p_l34684_c8500e6745_8.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34676_40e820a5a8_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l34677_5cddb5f722_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l34678_302ff0a64c_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l34679_563cbc8f25_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l34680_813a3d2ecf_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34681_e84cc6ecfe_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34682_3b57aabe0d_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34683_8d2b843498_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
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
                        return value_37(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54)
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__5edeb569b4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_55 = _roots.keep(value_37(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_56)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14(state, local_t2p_l34966_dd33e0e883_0, local_t2p_l34967_1dcde66cce_1, local_t2p_l34968_d504d7a2f8_2, local_t2p_l34969_0220bc4ccc_3, local_t2p_l34970_11a5b0465b_4, local_t2p_l34971_e09a90f3be_5, local_t2p_l34972_810d730d71_6, local_t2p_l34973_31dee23fca_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14, unit_a28d0c353178, unit_a3f5c78ce292, unit_bb8e3355b0d6, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14 = True
    with state._heap.frame(state, (local_t2p_l34966_dd33e0e883_0, local_t2p_l34967_1dcde66cce_1, local_t2p_l34968_d504d7a2f8_2, local_t2p_l34969_0220bc4ccc_3, local_t2p_l34970_11a5b0465b_4, local_t2p_l34971_e09a90f3be_5, local_t2p_l34972_810d730d71_6, local_t2p_l34973_31dee23fca_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34973_31dee23fca_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34968_d504d7a2f8_2.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l34974_7e70dc4a68_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l34974_7e70dc4a68_13)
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
                    value_15 = local_t2p_l34974_7e70dc4a68_13
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17)
                    if value_18:
                        value_20 = local_t2p_l34974_7e70dc4a68_13
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_19 = value_21
                    else:
                        value_22 = local_t2p_l34967_1dcde66cce_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("current")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_19 = value_33
                    value_34 = _roots.keep(value_19)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_35)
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
                value_37 = local_t2p_l34973_31dee23fca_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34966_dd33e0e883_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l34967_1dcde66cce_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l34968_d504d7a2f8_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l34969_0220bc4ccc_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l34970_11a5b0465b_4.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l34971_e09a90f3be_5.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l34972_810d730d71_6.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ca332802ae(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_55 = capture0.get()
                        value_56 = _storage._copy_722c8d56560652(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture5.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture6.get()
                        value_69 = _Cell(value_68)
                        return value_54(value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ca332802ae, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__ca332802ae), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_70 = _roots.keep(value_54(value_41, value_43, value_45, value_47, value_49, value_51, value_53))
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_71)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8(state, local_t2p_l35027_9c73dc4dcc_0, local_t2p_l35028_854d7ae291_1, local_t2p_l35029_59d384cba6_2, local_t2p_l35030_71ad2d34b5_3, local_t2p_l35031_900488d148_4, local_t2p_l35032_c3001b8acf_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8, unit_a28d0c353178, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8 = True
    with state._heap.frame(state, (local_t2p_l35027_9c73dc4dcc_0, local_t2p_l35028_854d7ae291_1, local_t2p_l35029_59d384cba6_2, local_t2p_l35030_71ad2d34b5_3, local_t2p_l35031_900488d148_4, local_t2p_l35032_c3001b8acf_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35032_c3001b8acf_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35027_9c73dc4dcc_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35028_854d7ae291_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35029_59d384cba6_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35030_71ad2d34b5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35031_900488d148_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__c1b1693ee3(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_722c8d56560652(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture3.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture4.get()
                        value_31 = _Cell(value_30)
                        return value_20(value_23, value_25, value_27, value_29, value_31)
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__c1b1693ee3, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__c1b1693ee3), (state, capture0, capture1, capture2, capture3, capture4,))
                value_32 = _roots.keep(value_20(value_11, value_13, value_15, value_17, value_19))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_33)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d(state, local_t2p_l35033_67bc2da05d_0, local_t2p_l35034_1279a6e86e_1, local_t2p_l35035_3de00915c6_2, local_t2p_l35036_34b555f902_3, local_t2p_l35037_8392070a78_4, local_t2p_l35038_7e42925589_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d, unit_232313f05355, unit_7b3fe7ddb961, unit_967f0af1c07f, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d = True
    with state._heap.frame(state, (local_t2p_l35033_67bc2da05d_0, local_t2p_l35034_1279a6e86e_1, local_t2p_l35035_3de00915c6_2, local_t2p_l35036_34b555f902_3, local_t2p_l35037_8392070a78_4, local_t2p_l35038_7e42925589_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35035_3de00915c6_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l35039_ce4e4e4f04_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l35039_ce4e4e4f04_13)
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
                                value_15 = local_t2p_l35039_ce4e4e4f04_13
                                value_16 = _storage._copy_722c8d56560652(value_15, False)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("status")
                                _stmt_stack[-1].append(value_18)
                                value_19 = "copied"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, value_18, value_21)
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
                            value_23 = local_t2p_l35039_ce4e4e4f04_13
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = value_24
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_26], 1))
                        local_t2p_l35040_38317dccc6_27 = _roots.bind(_Cell(value_27))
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
                    value_29 = _roots.keep(local_t2p_l35040_38317dccc6_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("setCopyFeedback")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_12, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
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
                value_35 = local_t2p_l35038_7e42925589_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l35033_67bc2da05d_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l35034_1279a6e86e_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l35035_3de00915c6_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l35036_34b555f902_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l35037_8392070a78_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_722c8d56560652(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture3.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture4.get()
                        value_59 = _Cell(value_58)
                        return value_48(value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea), (state, capture0, capture1, capture2, capture3, capture4,))
                value_60 = _roots.keep(value_48(value_39, value_41, value_43, value_45, value_47))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_61)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e(state, local_t2p_l35178_8d50fd8803_0, local_t2p_l35179_0c75ed986a_1, local_t2p_l35180_2b3b9c92fb_2, local_t2p_l35181_64aa0b9a7e_3, local_t2p_l35182_1c63dafcb1_4, local_t2p_l35183_7e2a937487_5, local_t2p_l35184_e03d8c4b1b_6):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e, unit_6e84211e0868
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e = True
    with state._heap.frame(state, (local_t2p_l35178_8d50fd8803_0, local_t2p_l35179_0c75ed986a_1, local_t2p_l35180_2b3b9c92fb_2, local_t2p_l35181_64aa0b9a7e_3, local_t2p_l35182_1c63dafcb1_4, local_t2p_l35183_7e2a937487_5, local_t2p_l35184_e03d8c4b1b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l35178_8d50fd8803_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l35179_0c75ed986a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35180_2b3b9c92fb_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l35184_e03d8c4b1b_6.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l35181_64aa0b9a7e_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l35182_1c63dafcb1_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__75a0264503(state, value_10, value_12, value_14, value_16, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b63d3ca7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c9b63d3ca7(state, local_t2p_l35205_2419a81379_0, local_t2p_l35206_ca6e99a243_1, local_t2p_l35207_0c15ecaa90_2, local_t2p_l35208_d6727ea58e_3, local_t2p_l35209_2d3dd0d8ab_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c9b63d3ca7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b63d3ca7, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b63d3ca7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c9b63d3ca7 = True
    with state._heap.frame(state, (local_t2p_l35205_2419a81379_0, local_t2p_l35206_ca6e99a243_1, local_t2p_l35207_0c15ecaa90_2, local_t2p_l35208_d6727ea58e_3, local_t2p_l35209_2d3dd0d8ab_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l35205_2419a81379_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l35210_d854041ab7_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l35210_d854041ab7_8)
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
                        value_10 = "current"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        local_t2p_l35211_40d5c1e0d0_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l35211_40d5c1e0d0_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_13 = False
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                            local_t2p_l35212_e59b267b0e_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l35212_e59b267b0e_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l35210_d854041ab7_8
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l35211_40d5c1e0d0_11
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l35212_e59b267b0e_14
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_18, value_21, value_24, value_25)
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
                        value_27 = local_t2p_l35212_e59b267b0e_14
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = value_28
                    value_30 = _roots.keep(value_29)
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
                value_31 = local_t2p_l35206_ca6e99a243_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = _Vector([], 0)
                        local_t2p_l35213_cd4dcb1da7_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l35213_cd4dcb1da7_37)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("stop")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_36, value_41, value_42, value_43)
                _stmt_stack[-1].append(value_44)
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_WelcomePage_tsx__2b104fda94(state, local_t2p_l35214_854518e276_0, local_t2p_l35215_117168096e_1, local_t2p_l35216_b10f8b9f36_2, local_t2p_l35217_1af14b9696_3, local_t2p_l35218_8aed24de17_4, local_t2p_l35219_6103304527_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2b104fda94"
    with state._heap.frame(state, (local_t2p_l35214_854518e276_0, local_t2p_l35215_117168096e_1, local_t2p_l35216_b10f8b9f36_2, local_t2p_l35217_1af14b9696_3, local_t2p_l35218_8aed24de17_4, local_t2p_l35219_6103304527_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35214_854518e276_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35215_117168096e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l35219_6103304527_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35216_b10f8b9f36_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35217_1af14b9696_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_apps_desktop_src_client_WelcomePage_tsx__c9b63d3ca7(state, value_8, value_10, value_12, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c1e4c4a3e2 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c1e4c4a3e2(state, local_t2p_l35332_a978ac5e7d_0, local_t2p_l35333_2750c29393_1, local_t2p_l35334_98e7b3e0b5_2, local_t2p_l35335_1d796fbad3_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c1e4c4a3e2"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c1e4c4a3e2, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c1e4c4a3e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c1e4c4a3e2 = True
    with state._heap.frame(state, (local_t2p_l35332_a978ac5e7d_0, local_t2p_l35333_2750c29393_1, local_t2p_l35334_98e7b3e0b5_2, local_t2p_l35335_1d796fbad3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35332_a978ac5e7d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("undefined")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l35336_9549b56c0a_15 = _roots.bind(_Cell(value_15))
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
                    value_17 = _roots.keep(local_t2p_l35336_9549b56c0a_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("setNotice")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_10, value_19, value_20, value_21)
                _stmt_stack[-1].append(value_22)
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
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_23)
                return value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__15a070852e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__15a070852e(state, local_t2p_l35342_a6740101ea_0, local_t2p_l35343_67febabf1a_1, local_t2p_l35344_021616d381_2, local_t2p_l35345_16fdccccd1_3, local_t2p_l35346_5a5b469715_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__15a070852e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__15a070852e, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__15a070852e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__15a070852e = True
    with state._heap.frame(state, (local_t2p_l35342_a6740101ea_0, local_t2p_l35343_67febabf1a_1, local_t2p_l35344_021616d381_2, local_t2p_l35345_16fdccccd1_3, local_t2p_l35346_5a5b469715_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l35342_a6740101ea_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l35346_5a5b469715_4.get()
                                value_13 = _storage._copy_722c8d56560652(value_12, False)
                                value_14 = _Cell(value_13)
                                value_15 = _Vector([value_14], 1)
                                local_t2p_l35347_c7ce62e2e3_15 = _roots.bind(_Cell(value_15))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l35347_c7ce62e2e3_15)
                            value_18 = value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("saveKey")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(True)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_11, value_19, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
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
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_23)
                    value_24 = value_23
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
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bfa1fed26 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__1bfa1fed26(state, local_t2p_l35405_2334f6b2f1_0, local_t2p_l35406_fbc42d584d_1, local_t2p_l35407_c41a110b4b_2, local_t2p_l35408_77ef771298_3, local_t2p_l35409_9c2cd3a242_4, local_t2p_l35410_1437009f53_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__1bfa1fed26"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bfa1fed26, unit_47c3e1db9f26
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bfa1fed26:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__1bfa1fed26 = True
    with state._heap.frame(state, (local_t2p_l35405_2334f6b2f1_0, local_t2p_l35406_fbc42d584d_1, local_t2p_l35407_c41a110b4b_2, local_t2p_l35408_77ef771298_3, local_t2p_l35409_9c2cd3a242_4, local_t2p_l35410_1437009f53_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35405_2334f6b2f1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35406_fbc42d584d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35410_1437009f53_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35407_c41a110b4b_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l35408_77ef771298_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__867104e432(state, value_9, value_11, value_13, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__cb55e0b6a0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__cb55e0b6a0(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__cb55e0b6a0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cb55e0b6a0, unit_6722b0d80339, unit_73e301235121
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cb55e0b6a0:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__cb55e0b6a0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("apps_desktop_src_client_WelcomePage_tsx:896")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("Welcome")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__a56959cb0b), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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
