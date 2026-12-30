# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6274490d7d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6274490d7d(state, local_t2p_l34085_9cf08eabd8_0, local_t2p_l34086_a040bbd25a_1, local_t2p_l34087_79a7a3748b_2, local_t2p_l34088_fea7052c6f_3, local_t2p_l34089_ea09be2c81_4, local_t2p_l34090_e88402c65a_5, local_t2p_l34091_16fcd9df46_6, local_t2p_l34092_d2402caefa_7, local_t2p_l34093_c919d7b865_8, local_t2p_l34094_8e61af4b86_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6274490d7d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6274490d7d, unit_47c3e1db9f26, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6274490d7d:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6274490d7d = True
    with state._heap.frame(state, (local_t2p_l34085_9cf08eabd8_0, local_t2p_l34086_a040bbd25a_1, local_t2p_l34087_79a7a3748b_2, local_t2p_l34088_fea7052c6f_3, local_t2p_l34089_ea09be2c81_4, local_t2p_l34090_e88402c65a_5, local_t2p_l34091_16fcd9df46_6, local_t2p_l34092_d2402caefa_7, local_t2p_l34093_c919d7b865_8, local_t2p_l34094_8e61af4b86_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l34091_16fcd9df46_6.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l34095_178ae35bf9_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l34095_178ae35bf9_13)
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
                        local_t2p_l34096_4c2da8f1c5_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l34096_4c2da8f1c5_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_18 = True
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                            local_t2p_l34097_a293eb6bb4_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l34097_a293eb6bb4_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l34095_178ae35bf9_13
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l34096_4c2da8f1c5_16
                            value_25 = _storage._copy_722c8d56560652(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l34097_a293eb6bb4_19
                            value_28 = _storage._copy_722c8d56560652(value_27, False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_23, value_26, value_29, value_30)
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
                        value_32 = local_t2p_l34097_a293eb6bb4_19
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = value_33
                    value_35 = _roots.keep(value_34)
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
                value_36 = local_t2p_l34094_8e61af4b86_9.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34085_9cf08eabd8_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34086_a040bbd25a_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34087_79a7a3748b_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l34088_fea7052c6f_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l34089_ea09be2c81_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l34090_e88402c65a_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l34091_16fcd9df46_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l34092_d2402caefa_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l34093_c919d7b865_8.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _storage._copy_722c8d56560652(value_58, True)
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture2.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture3.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture4.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture5.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture6.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture7.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture8.get()
                        value_76 = _Cell(value_75)
                        return value_57(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76)
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_77 = _roots.keep(value_57(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_78)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6(state, local_t2p_l34274_e1fab4d768_0, local_t2p_l34275_e3529d080f_1, local_t2p_l34276_d6e6f9b1b0_2, local_t2p_l34277_8aa4f6d016_3, local_t2p_l34278_8d7661c6c8_4, local_t2p_l34279_e02dd953d4_5, local_t2p_l34280_d8440f0222_6, local_t2p_l34281_67052e29c3_7, local_t2p_l34282_a17a3fe089_8, local_t2p_l34283_d12085557b_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6, unit_17812333fffb, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ad6196e3a6 = True
    with state._heap.frame(state, (local_t2p_l34274_e1fab4d768_0, local_t2p_l34275_e3529d080f_1, local_t2p_l34276_d6e6f9b1b0_2, local_t2p_l34277_8aa4f6d016_3, local_t2p_l34278_8d7661c6c8_4, local_t2p_l34279_e02dd953d4_5, local_t2p_l34280_d8440f0222_6, local_t2p_l34281_67052e29c3_7, local_t2p_l34282_a17a3fe089_8, local_t2p_l34283_d12085557b_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34283_d12085557b_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("value_3757")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("value")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_12, value_13, value_14, value_15)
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
                value_17 = local_t2p_l34283_d12085557b_9.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l34274_e1fab4d768_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34275_e3529d080f_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34276_d6e6f9b1b0_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34277_8aa4f6d016_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34278_8d7661c6c8_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34279_e02dd953d4_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34280_d8440f0222_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34281_67052e29c3_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34282_a17a3fe089_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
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
                        value_54 = capture7.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture8.get()
                        value_57 = _Cell(value_56)
                        return value_38(value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__8a20df4bc4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_58 = _roots.keep(value_38(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_59)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614(state, local_t2p_l34385_85b4564161_0, local_t2p_l34386_76d7f1b47e_1, local_t2p_l34387_345249aa0e_2, local_t2p_l34388_ececd4db03_3, local_t2p_l34389_08d532f863_4, local_t2p_l34390_265b2f8681_5, local_t2p_l34391_910d128323_6, local_t2p_l34392_405aa01a12_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614, unit_6e84211e0868, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614 = True
    with state._heap.frame(state, (local_t2p_l34385_85b4564161_0, local_t2p_l34386_76d7f1b47e_1, local_t2p_l34387_345249aa0e_2, local_t2p_l34388_ececd4db03_3, local_t2p_l34389_08d532f863_4, local_t2p_l34390_265b2f8681_5, local_t2p_l34391_910d128323_6, local_t2p_l34392_405aa01a12_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34388_ececd4db03_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l34386_76d7f1b47e_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("welcomeContinueFailed")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_21], 1))
                        local_t2p_l34393_8ee4e14f4d_22 = _roots.bind(_Cell(value_22))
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
                    value_24 = _roots.keep(local_t2p_l34393_8ee4e14f4d_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("setError")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_14, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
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
                value_30 = local_t2p_l34392_405aa01a12_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34385_85b4564161_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34386_76d7f1b47e_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l34387_345249aa0e_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34388_ececd4db03_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34389_08d532f863_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34390_265b2f8681_5.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l34391_910d128323_6.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _storage._copy_722c8d56560652(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        return value_47(value_50, value_52, value_54, value_56, value_58, value_60, value_62)
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_63 = _roots.keep(value_47(value_34, value_36, value_38, value_40, value_42, value_44, value_46))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_64)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941(state, local_t2p_l34443_40e3bf0176_0, local_t2p_l34444_3d6207fd6c_1, local_t2p_l34445_42c3b11302_2, local_t2p_l34446_5ddaf15b91_3, local_t2p_l34447_31ce2bd71b_4, local_t2p_l34448_629b592d3e_5, local_t2p_l34449_8e66f428ae_6, local_t2p_l34450_1fee6fd0ba_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941, unit_967f0af1c07f, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941 = True
    with state._heap.frame(state, (local_t2p_l34443_40e3bf0176_0, local_t2p_l34444_3d6207fd6c_1, local_t2p_l34445_42c3b11302_2, local_t2p_l34446_5ddaf15b91_3, local_t2p_l34447_31ce2bd71b_4, local_t2p_l34448_629b592d3e_5, local_t2p_l34449_8e66f428ae_6, local_t2p_l34450_1fee6fd0ba_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34450_1fee6fd0ba_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34450_1fee6fd0ba_7.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l34443_40e3bf0176_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34444_3d6207fd6c_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34445_42c3b11302_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34446_5ddaf15b91_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34447_31ce2bd71b_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34448_629b592d3e_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34449_8e66f428ae_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__b3d94a5ffc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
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
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__b3d94a5ffc, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__b3d94a5ffc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09(state, local_t2p_l34451_1885b425b4_0, local_t2p_l34452_7b7b1a5438_1, local_t2p_l34453_739a3cd615_2, local_t2p_l34454_db4d275e3d_3, local_t2p_l34455_ff92508270_4, local_t2p_l34456_4522c88719_5, local_t2p_l34457_ba1a4f021d_6, local_t2p_l34458_4f181e542a_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__fd45fe5d09 = True
    with state._heap.frame(state, (local_t2p_l34451_1885b425b4_0, local_t2p_l34452_7b7b1a5438_1, local_t2p_l34453_739a3cd615_2, local_t2p_l34454_db4d275e3d_3, local_t2p_l34455_ff92508270_4, local_t2p_l34456_4522c88719_5, local_t2p_l34457_ba1a4f021d_6, local_t2p_l34458_4f181e542a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34458_4f181e542a_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l34451_1885b425b4_0.get()
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        local_t2p_l34459_05623fd40f_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l34459_05623fd40f_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l34459_05623fd40f_12
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "skip"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l34460_833004a968_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l34460_833004a968_20)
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
                        value_22 = local_t2p_l34459_05623fd40f_12
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l34460_833004a968_20
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l34461_aee3c6a105_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l34461_aee3c6a105_28)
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
                    value_30 = local_t2p_l34461_aee3c6a105_28
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l34459_05623fd40f_12
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l34460_833004a968_20
                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        try:
                            value_39 = _Vector([], 0)
                            local_t2p_l34462_aed53a04b5_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l34462_aed53a04b5_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_35, value_38, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_46)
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
                value_48 = local_t2p_l34458_4f181e542a_7.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l34451_1885b425b4_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l34452_7b7b1a5438_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l34453_739a3cd615_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l34454_db4d275e3d_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l34455_ff92508270_4.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l34456_4522c88719_5.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l34457_ba1a4f021d_6.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _storage._copy_722c8d56560652(value_66, True)
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture2.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture3.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture4.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture5.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture6.get()
                        value_80 = _Cell(value_79)
                        return value_65(value_68, value_70, value_72, value_74, value_76, value_78, value_80)
                    return _Function(fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941, invoke, clone, state._function_code(fn_apps_desktop_src_client_WelcomePage_tsx__30bed66941), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_81 = _roots.keep(value_65(value_52, value_54, value_56, value_58, value_60, value_62, value_64))
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_49, value_82)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__ea62322b20 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__ea62322b20(state, local_t2p_l34761_355015ed5f_0, local_t2p_l34762_2cd28cae69_1, local_t2p_l34763_d965b0a7dd_2, local_t2p_l34764_bec48717d5_3, local_t2p_l34765_8b51d66466_4, local_t2p_l34766_aceae1a758_5, local_t2p_l34767_c65b0a0651_6, local_t2p_l34768_ed7fd928b7_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__ea62322b20"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ea62322b20, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ea62322b20:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__ea62322b20 = True
    with state._heap.frame(state, (local_t2p_l34761_355015ed5f_0, local_t2p_l34762_2cd28cae69_1, local_t2p_l34763_d965b0a7dd_2, local_t2p_l34764_bec48717d5_3, local_t2p_l34765_8b51d66466_4, local_t2p_l34766_aceae1a758_5, local_t2p_l34767_c65b0a0651_6, local_t2p_l34768_ed7fd928b7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34768_ed7fd928b7_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_10, value_12)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a(state, local_t2p_l35076_83275a5145_0, local_t2p_l35077_c804d0dd06_1, local_t2p_l35078_009f4a80e7_2, local_t2p_l35079_215603a541_3, local_t2p_l35080_aec253fe14_4, local_t2p_l35081_cef55dd143_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a, unit_17812333fffb, unit_6722b0d80339, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d40c41436a = True
    with state._heap.frame(state, (local_t2p_l35076_83275a5145_0, local_t2p_l35077_c804d0dd06_1, local_t2p_l35078_009f4a80e7_2, local_t2p_l35079_215603a541_3, local_t2p_l35080_aec253fe14_4, local_t2p_l35081_cef55dd143_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35081_cef55dd143_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35076_83275a5145_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35077_c804d0dd06_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35078_009f4a80e7_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35079_215603a541_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l35080_aec253fe14_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__b38da5dca8), (state, capture0, capture1, capture2, capture3, capture4,))
                value_32 = _roots.keep(value_20(value_11, value_13, value_15, value_17, value_19))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_8, value_33)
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
                value_35 = local_t2p_l35081_cef55dd143_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l35076_83275a5145_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l35077_c804d0dd06_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l35078_009f4a80e7_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l35079_215603a541_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l35080_aec253fe14_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__bc478722d3), (state, capture0, capture1, capture2, capture3, capture4,))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__80dcf88ba1 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__80dcf88ba1(state, local_t2p_l35102_e00506e4fc_0, local_t2p_l35103_f36ad8c9c7_1, local_t2p_l35104_70619ce9e9_2, local_t2p_l35105_860d4e1182_3, local_t2p_l35106_a7698531bc_4, local_t2p_l35107_c308533a62_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__80dcf88ba1"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__80dcf88ba1, unit_433b077bddaa, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__80dcf88ba1:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__80dcf88ba1 = True
    with state._heap.frame(state, (local_t2p_l35102_e00506e4fc_0, local_t2p_l35103_f36ad8c9c7_1, local_t2p_l35104_70619ce9e9_2, local_t2p_l35105_860d4e1182_3, local_t2p_l35106_a7698531bc_4, local_t2p_l35107_c308533a62_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35107_c308533a62_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l35107_c308533a62_5.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell("current_5818")
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l35108_bb371cbd2b_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l35108_bb371cbd2b_12)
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
                            value_14 = local_t2p_l35108_bb371cbd2b_12
                            value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                            value_16 = value_15 == 0
                            value_17 = value_16
                            if not value_16:
                                value_18 = local_t2p_l35108_bb371cbd2b_12
                                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                                value_20 = value_19 == 1
                                value_17 = value_20
                            if value_17:
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_22)
                                value_21 = value_22
                            else:
                                value_23 = local_t2p_l35108_bb371cbd2b_12
                                value_24 = _storage._copy_722c8d56560652(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell("phase")
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_21 = value_27
                            value_28 = _roots.keep(value_21)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "waiting-browser"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_32)
                        value_34 = not (value_33)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l35109_1337ca6079_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l35109_1337ca6079_36)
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
                    value_38 = local_t2p_l35109_1337ca6079_36
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40)
                    if value_41:
                        value_43 = local_t2p_l35109_1337ca6079_36
                        value_44 = _storage._copy_722c8d56560652(value_43, False)
                        _stmt_stack[-1].append(value_44)
                        value_42 = value_44
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l35105_860d4e1182_3.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = "busy"
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_48, value_51)
                                value_53 = value_52
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                                _stmt_stack[-1].append(value_54)
                                local_t2p_l35110_066eaf5232_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l35110_066eaf5232_54)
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
                            value_56 = local_t2p_l35110_066eaf5232_54
                            value_57 = _storage._copy_722c8d56560652(value_56, False)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58)
                            if value_59:
                                value_61 = local_t2p_l35110_066eaf5232_54
                                value_62 = _storage._copy_722c8d56560652(value_61, False)
                                _stmt_stack[-1].append(value_62)
                                value_60 = value_62
                            else:
                                value_63 = local_t2p_l35105_860d4e1182_3.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = "copied"
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_69)
                                value_71 = value_70
                                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                                _stmt_stack[-1].append(value_72)
                                value_60 = value_72
                            value_73 = _roots.keep(value_60)
                        value_42 = value_73
                    value_74 = _roots.keep(value_42)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_75)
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
                value_77 = local_t2p_l35107_c308533a62_5.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l35102_e00506e4fc_0.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _storage._copy_722c8d56560652(value_79, False)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l35103_f36ad8c9c7_1.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l35104_70619ce9e9_2.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l35105_860d4e1182_3.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l35106_a7698531bc_4.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                def value_90(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_91 = capture0.get()
                        value_92 = _storage._copy_722c8d56560652(value_91, True)
                        value_93 = _Cell(value_92)
                        value_94 = capture1.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture2.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture3.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture4.get()
                        value_101 = _Cell(value_100)
                        return value_90(value_93, value_95, value_97, value_99, value_101)
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__94b1ee9225), (state, capture0, capture1, capture2, capture3, capture4,))
                value_102 = _roots.keep(value_90(value_81, value_83, value_85, value_87, value_89))
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_78, value_103)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__226df64260 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__226df64260(state, local_t2p_l35326_1f915a16be_0, local_t2p_l35327_4666cbfe10_1, local_t2p_l35328_91c49786ab_2, local_t2p_l35329_b6247e2c6e_3, local_t2p_l35330_746b61fbde_4, local_t2p_l35331_6a2b56e2f8_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__226df64260"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__226df64260, unit_4db93d484f69
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__226df64260:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__226df64260 = True
    with state._heap.frame(state, (local_t2p_l35326_1f915a16be_0, local_t2p_l35327_4666cbfe10_1, local_t2p_l35328_91c49786ab_2, local_t2p_l35329_b6247e2c6e_3, local_t2p_l35330_746b61fbde_4, local_t2p_l35331_6a2b56e2f8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35326_1f915a16be_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35327_4666cbfe10_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l35331_6a2b56e2f8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35328_91c49786ab_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35329_b6247e2c6e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__c23bcecf0f(state, value_8, value_10, value_12, value_15, value_18)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38, unit_50eada227e89, unit_5b3fb98d5dc0, unit_5f1acd6a945c, unit_6722b0d80339, unit_be0ea09531ef, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38:
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__030ffa0f38 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176(state)
                    def clone():
                        return value_3()
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46abefd176), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc(state)
                    def clone():
                        return value_6()
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__9204936abc), (state, ))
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
                value_10 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746(state)
                    def clone():
                        return value_12()
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__d7b762a746), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9(state)
                    def clone():
                        return value_15()
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__5bf0a0fac9), (state, ))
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc = False
def fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc(state):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__186969dcdc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72909_110633d3a3_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72909_110633d3a3_1)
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
