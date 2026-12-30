# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e4a248fd75 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e4a248fd75(state, local_t2p_l33763_3a10fde4ab_0, local_t2p_l33764_6b7ecb4078_1, local_t2p_l33765_f8f3dbb888_2, local_t2p_l33766_4fb41e0cd6_3, local_t2p_l33767_27ec436eb2_4, local_t2p_l33768_f27adaac53_5, local_t2p_l33769_a3debfd015_6):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e4a248fd75"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e4a248fd75, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e4a248fd75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e4a248fd75 = True
    with state._heap.frame(state, (local_t2p_l33763_3a10fde4ab_0, local_t2p_l33764_6b7ecb4078_1, local_t2p_l33765_f8f3dbb888_2, local_t2p_l33766_4fb41e0cd6_3, local_t2p_l33767_27ec436eb2_4, local_t2p_l33768_f27adaac53_5, local_t2p_l33769_a3debfd015_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l33764_6b7ecb4078_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l33770_e647174265_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l33770_e647174265_10)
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
                        value_12 = "current"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        local_t2p_l33771_ed636a17d9_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l33771_ed636a17d9_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_15 = local_t2p_l33769_a3debfd015_6.get()
                            value_16 = _storage._copy_722c8d56560652(value_15, False)
                            local_t2p_l33772_4848f9e735_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l33772_4848f9e735_16)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l33770_e647174265_10
                            value_19 = _storage._copy_722c8d56560652(value_18, False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l33771_ed636a17d9_13
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l33772_4848f9e735_16
                            value_25 = _storage._copy_722c8d56560652(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_20, value_23, value_26, value_27)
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
                        value_29 = local_t2p_l33772_4848f9e735_16
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = value_30
                    value_32 = _roots.keep(value_31)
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
                value_33 = local_t2p_l33763_3a10fde4ab_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l33769_a3debfd015_6.get()
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        value_41 = _Cell(value_40)
                        value_42 = _Vector([value_41], 1)
                        local_t2p_l33773_e0e5c89fc2_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l33773_e0e5c89fc2_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("setPage")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_36, value_38, value_46, value_47, value_48)
                _stmt_stack[-1].append(value_49)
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
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__abfae29dcd = False
def fn_apps_desktop_src_client_WelcomePage_tsx__abfae29dcd(state, local_t2p_l33812_5cfad49c6b_0, local_t2p_l33813_8c8b2e9bd1_1, local_t2p_l33814_c40ee5ec26_2, local_t2p_l33815_28eaa65fa1_3, local_t2p_l33816_32b167325d_4, local_t2p_l33817_76a9fe42b4_5, local_t2p_l33818_23438fa21a_6, local_t2p_l33819_57d9608d93_7, local_t2p_l33820_2a2f9a999f_8, local_t2p_l33821_b414464cf0_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__abfae29dcd"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__abfae29dcd, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__abfae29dcd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__abfae29dcd = True
    with state._heap.frame(state, (local_t2p_l33812_5cfad49c6b_0, local_t2p_l33813_8c8b2e9bd1_1, local_t2p_l33814_c40ee5ec26_2, local_t2p_l33815_28eaa65fa1_3, local_t2p_l33816_32b167325d_4, local_t2p_l33817_76a9fe42b4_5, local_t2p_l33818_23438fa21a_6, local_t2p_l33819_57d9608d93_7, local_t2p_l33820_2a2f9a999f_8, local_t2p_l33821_b414464cf0_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33821_b414464cf0_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_12, value_14)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c(state, local_t2p_l34250_25539f433b_0, local_t2p_l34251_45185ac091_1, local_t2p_l34252_d908304524_2, local_t2p_l34253_faa5489319_3, local_t2p_l34254_01c0fe33b0_4, local_t2p_l34255_68fd37ab7f_5, local_t2p_l34256_545e626ac7_6, local_t2p_l34257_29bd9f3628_7, local_t2p_l34258_e517019be0_8, local_t2p_l34259_edd5eedd83_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c, unit_967f0af1c07f, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6264a65b6c = True
    with state._heap.frame(state, (local_t2p_l34250_25539f433b_0, local_t2p_l34251_45185ac091_1, local_t2p_l34252_d908304524_2, local_t2p_l34253_faa5489319_3, local_t2p_l34254_01c0fe33b0_4, local_t2p_l34255_68fd37ab7f_5, local_t2p_l34256_545e626ac7_6, local_t2p_l34257_29bd9f3628_7, local_t2p_l34258_e517019be0_8, local_t2p_l34259_edd5eedd83_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34259_edd5eedd83_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34256_545e626ac7_6.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("current")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_19)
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
                value_21 = local_t2p_l34259_edd5eedd83_9.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l34250_25539f433b_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34251_45185ac091_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34252_d908304524_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34253_faa5489319_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34254_01c0fe33b0_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34255_68fd37ab7f_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34256_545e626ac7_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34257_29bd9f3628_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l34258_e517019be0_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__d031aa3268(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _storage._copy_722c8d56560652(value_43, True)
                        value_45 = _Cell(value_44)
                        value_46 = capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture3.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture4.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture5.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture6.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture7.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture8.get()
                        value_61 = _Cell(value_60)
                        return value_42(value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61)
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__d031aa3268, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__d031aa3268), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_62 = _roots.keep(value_42(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_63)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__adce5eea20 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__adce5eea20(state, local_t2p_l34515_17c8108368_0, local_t2p_l34516_f97a33d530_1, local_t2p_l34517_c3989b6868_2, local_t2p_l34518_c6507b85c2_3, local_t2p_l34519_0ae9388a64_4, local_t2p_l34520_6385a1d74d_5, local_t2p_l34521_09f60de54c_6, local_t2p_l34522_e526e5af0b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__adce5eea20"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__adce5eea20, unit_a28d0c353178, unit_a3f5c78ce292, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__adce5eea20:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__adce5eea20 = True
    with state._heap.frame(state, (local_t2p_l34515_17c8108368_0, local_t2p_l34516_f97a33d530_1, local_t2p_l34517_c3989b6868_2, local_t2p_l34518_c6507b85c2_3, local_t2p_l34519_0ae9388a64_4, local_t2p_l34520_6385a1d74d_5, local_t2p_l34521_09f60de54c_6, local_t2p_l34522_e526e5af0b_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34522_e526e5af0b_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34520_6385a1d74d_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("current")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_17)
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
                value_19 = local_t2p_l34522_e526e5af0b_7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34515_17c8108368_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34516_f97a33d530_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34517_c3989b6868_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34518_c6507b85c2_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34519_0ae9388a64_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34520_6385a1d74d_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34521_09f60de54c_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__1a03b1fb09(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        return value_36(value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__1a03b1fb09, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__1a03b1fb09), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_53)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__726b0ef940 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__726b0ef940(state, local_t2p_l34531_1eead3c299_0, local_t2p_l34532_22c4b1c3db_1, local_t2p_l34533_35e37f2625_2, local_t2p_l34534_af8553d388_3, local_t2p_l34535_a6ff4d5e71_4, local_t2p_l34536_54028cb8b1_5, local_t2p_l34537_43bd45bca8_6, local_t2p_l34538_32fd81f2b4_7, local_t2p_l34539_1c4c151557_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__726b0ef940"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__726b0ef940, unit_967f0af1c07f, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__726b0ef940:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__726b0ef940 = True
    with state._heap.frame(state, (local_t2p_l34531_1eead3c299_0, local_t2p_l34532_22c4b1c3db_1, local_t2p_l34533_35e37f2625_2, local_t2p_l34534_af8553d388_3, local_t2p_l34535_a6ff4d5e71_4, local_t2p_l34536_54028cb8b1_5, local_t2p_l34537_43bd45bca8_6, local_t2p_l34538_32fd81f2b4_7, local_t2p_l34539_1c4c151557_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34538_32fd81f2b4_7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34539_1c4c151557_8.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l34540_35c04223f6_15 = value_15
                _roots.scopes[-1].append(local_t2p_l34540_35c04223f6_15)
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
                value_17 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l34540_35c04223f6_15
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l34531_1eead3c299_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l34532_22c4b1c3db_1.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l34533_35e37f2625_2.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l34534_af8553d388_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l34535_a6ff4d5e71_4.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l34536_54028cb8b1_5.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l34537_43bd45bca8_6.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7):
                                    return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__d75aa4d8c1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                                def clone():
                                    value_37 = capture0.get()
                                    value_38 = _storage._copy_722c8d56560652(value_37, True)
                                    value_39 = _Cell(value_38)
                                    value_40 = capture1.get()
                                    value_41 = _Cell(value_40)
                                    value_42 = capture2.get()
                                    value_43 = _Cell(value_42)
                                    value_44 = capture3.get()
                                    value_45 = _Cell(value_44)
                                    value_46 = capture4.get()
                                    value_47 = _Cell(value_46)
                                    value_48 = capture5.get()
                                    value_49 = _Cell(value_48)
                                    value_50 = capture6.get()
                                    value_51 = _Cell(value_50)
                                    return value_36(value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                                return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__d75aa4d8c1, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__d75aa4d8c1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_20, value_53)
                            _stmt_stack[-1].append(value_54)
                            raise _Return(value_54)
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
                    except _Thrown as value_18:
                        if value_18.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l34541_8da5986e8a_54 = _roots.bind(_Cell(value_18.value))
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l34540_35c04223f6_15
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l34541_8da5986e8a_54.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_57, value_60)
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
                                    value_62 = local_t2p_l34540_35c04223f6_15
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    raise _Return(value_64)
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
                            raise
                except BaseException as value_18:
                    value_17 = value_18
                if not isinstance(value_17, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_17):
                            pass
                    except BaseException as value_18:
                        value_17 = value_18
                if value_17 is not None:
                    raise value_17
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__3fd7a665b5 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__3fd7a665b5(state, local_t2p_l34720_3f1d83fabb_0, local_t2p_l34721_eb97d83b73_1, local_t2p_l34722_8e53b15ad9_2, local_t2p_l34723_ea8d491705_3, local_t2p_l34724_947a9bc392_4, local_t2p_l34725_3010a88021_5, local_t2p_l34726_a0f7871521_6, local_t2p_l34727_a3cb7e8794_7, local_t2p_l34728_6f0e25007d_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__3fd7a665b5"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__3fd7a665b5, unit_6262122d0ea1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__3fd7a665b5:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__3fd7a665b5 = True
    with state._heap.frame(state, (local_t2p_l34720_3f1d83fabb_0, local_t2p_l34721_eb97d83b73_1, local_t2p_l34722_8e53b15ad9_2, local_t2p_l34723_ea8d491705_3, local_t2p_l34724_947a9bc392_4, local_t2p_l34725_3010a88021_5, local_t2p_l34726_a0f7871521_6, local_t2p_l34727_a3cb7e8794_7, local_t2p_l34728_6f0e25007d_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34723_ea8d491705_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = True
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        value_18 = _Cell(value_17)
                        value_19 = _Vector([value_18], 1)
                        local_t2p_l34729_1ca17d26b0_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l34729_1ca17d26b0_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("setStarting")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_15, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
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
                value_27 = local_t2p_l34728_6f0e25007d_8.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l34720_3f1d83fabb_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34721_eb97d83b73_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34722_8e53b15ad9_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34723_ea8d491705_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34724_947a9bc392_4.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l34725_3010a88021_5.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l34726_a0f7871521_6.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l34727_a3cb7e8794_7.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _storage._copy_722c8d56560652(value_47, True)
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture3.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture4.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture5.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture6.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture7.get()
                        value_63 = _Cell(value_62)
                        return value_46(value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c9b52c7740), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_64 = _roots.keep(value_46(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_65)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4(state, local_t2p_l34803_c269ed53f5_0, local_t2p_l34804_2a2bc42d06_1, local_t2p_l34805_00e8a61d41_2, local_t2p_l34806_26bbd94489_3, local_t2p_l34807_a51f72ca11_4, local_t2p_l34808_4da13a29db_5, local_t2p_l34809_35a5404f62_6, local_t2p_l34810_4e27b25c18_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4 = True
    with state._heap.frame(state, (local_t2p_l34803_c269ed53f5_0, local_t2p_l34804_2a2bc42d06_1, local_t2p_l34805_00e8a61d41_2, local_t2p_l34806_26bbd94489_3, local_t2p_l34807_a51f72ca11_4, local_t2p_l34808_4da13a29db_5, local_t2p_l34809_35a5404f62_6, local_t2p_l34810_4e27b25c18_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34810_4e27b25c18_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_10)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9(state, local_t2p_l34975_bd46c0ecfe_0, local_t2p_l34976_ff997bbc39_1, local_t2p_l34977_9574afc049_2, local_t2p_l34978_89bb340cd8_3, local_t2p_l34979_aeffe6ae59_4, local_t2p_l34980_4f9bc2fd09_5, local_t2p_l34981_bc1d71bb74_6, local_t2p_l34982_0af1cd6936_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9, unit_17812333fffb, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6dac38aea9 = True
    with state._heap.frame(state, (local_t2p_l34975_bd46c0ecfe_0, local_t2p_l34976_ff997bbc39_1, local_t2p_l34977_9574afc049_2, local_t2p_l34978_89bb340cd8_3, local_t2p_l34979_aeffe6ae59_4, local_t2p_l34980_4f9bc2fd09_5, local_t2p_l34981_bc1d71bb74_6, local_t2p_l34982_0af1cd6936_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34982_0af1cd6936_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("current_5360")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("current")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_10, value_11, value_12, value_13)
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
                value_15 = local_t2p_l34982_0af1cd6936_7.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("state_5397")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("state")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_16, value_17, value_18, value_19)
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
                value_21 = local_t2p_l34982_0af1cd6936_7.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l34975_bd46c0ecfe_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34976_ff997bbc39_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34977_9574afc049_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34978_89bb340cd8_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34979_aeffe6ae59_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34980_4f9bc2fd09_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34981_bc1d71bb74_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _storage._copy_722c8d56560652(value_39, True)
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture2.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture3.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture4.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture5.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture6.get()
                        value_53 = _Cell(value_52)
                        return value_38(value_41, value_43, value_45, value_47, value_49, value_51, value_53)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__e02b76fb14), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_54 = _roots.keep(value_38(value_25, value_27, value_29, value_31, value_33, value_35, value_37))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_55)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__63d7dd5c14 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__63d7dd5c14(state, local_t2p_l35054_550d703752_0, local_t2p_l35055_9c3f96db17_1, local_t2p_l35056_680d0e4c93_2, local_t2p_l35057_49bcc41c3c_3, local_t2p_l35058_f176b2329d_4, local_t2p_l35059_34dbdbb514_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__63d7dd5c14"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__63d7dd5c14, unit_740b8e740103, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__63d7dd5c14:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__63d7dd5c14 = True
    with state._heap.frame(state, (local_t2p_l35054_550d703752_0, local_t2p_l35055_9c3f96db17_1, local_t2p_l35056_680d0e4c93_2, local_t2p_l35057_49bcc41c3c_3, local_t2p_l35058_f176b2329d_4, local_t2p_l35059_34dbdbb514_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35059_34dbdbb514_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35059_34dbdbb514_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35054_550d703752_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35055_9c3f96db17_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35056_680d0e4c93_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l35057_49bcc41c3c_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l35058_f176b2329d_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_722c8d56560652(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture3.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture4.get()
                        value_35 = _Cell(value_34)
                        return value_24(value_27, value_29, value_31, value_33, value_35)
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb), (state, capture0, capture1, capture2, capture3, capture4,))
                value_36 = _roots.keep(value_24(value_15, value_17, value_19, value_21, value_23))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_8, value_12, value_37)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225(state, local_t2p_l35096_d425629dc8_0, local_t2p_l35097_42e5c31255_1, local_t2p_l35098_467a36bc3a_2, local_t2p_l35099_9963082796_3, local_t2p_l35100_dd4762a554_4, local_t2p_l35101_1b705917d7_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225, unit_5b3fb98d5dc0, unit_6e84211e0868, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225 = True
    with state._heap.frame(state, (local_t2p_l35096_d425629dc8_0, local_t2p_l35097_42e5c31255_1, local_t2p_l35098_467a36bc3a_2, local_t2p_l35099_9963082796_3, local_t2p_l35100_dd4762a554_4, local_t2p_l35101_1b705917d7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35101_1b705917d7_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l35101_1b705917d7_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l35096_d425629dc8_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l35097_42e5c31255_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l35098_467a36bc3a_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l35099_9963082796_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l35100_dd4762a554_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        def value_25(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__1e564cd3e1(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_722c8d56560652(value_26, True)
                                value_28 = _Cell(value_27)
                                value_29 = capture1.get()
                                value_30 = _Cell(value_29)
                                value_31 = capture2.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture3.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture4.get()
                                value_36 = _Cell(value_35)
                                return value_25(value_28, value_30, value_32, value_34, value_36)
                            return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__1e564cd3e1, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__1e564cd3e1), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_38)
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
                        value_40 = local_t2p_l35101_1b705917d7_5.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l35096_d425629dc8_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l35097_42e5c31255_1.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l35098_467a36bc3a_2.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l35099_9963082796_3.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l35100_dd4762a554_4.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                                return value_53(value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__da0a893702), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_65 = _roots.keep(value_53(value_44, value_46, value_48, value_50, value_52))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_66)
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
