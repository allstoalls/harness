# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
class Type_packages_client_ui_primitives_src_client_b26a3b57f5(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373036313633366236313637363537333566363336633639363536653734356637353639356637303732363936643639373436393736363537333566373337323633356636333663363936353665373435663666366536373666363936653637346336663631363436353732343336633666363336623566373437335f73373433323730356637333737363937343633363835663632373236353631366235663337333433313330"
    __slots__ = ()
Type_packages_client_ui_primitives_src_client_b26a3b57f5._empty_0 = Type_packages_client_ui_primitives_src_client_b26a3b57f5(0, ())

_linked_fn_packages_client_ui_primitives_src_client_77b26f17d6 = False
def fn_packages_client_ui_primitives_src_client_77b26f17d6(state, local_t2p_l32778_25d78a0641_0, local_t2p_l32779_45047cd603_1, local_t2p_l32780_68c5b5399b_2, local_t2p_l32781_d692331b82_3, local_t2p_l32782_b44e4a9e44_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_77b26f17d6"
    global _linked_fn_packages_client_ui_primitives_src_client_77b26f17d6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_77b26f17d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_77b26f17d6 = True
    with state._heap.frame(state, (local_t2p_l32778_25d78a0641_0, local_t2p_l32779_45047cd603_1, local_t2p_l32780_68c5b5399b_2, local_t2p_l32781_d692331b82_3, local_t2p_l32782_b44e4a9e44_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l32781_d692331b82_3.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        local_t2p_l32783_fb61988b8b_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l32783_fb61988b8b_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l32783_fb61988b8b_7
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "findIndex"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l32784_73714cbc26_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l32784_73714cbc26_15)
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
                        value_17 = local_t2p_l32783_fb61988b8b_7
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l32784_73714cbc26_15
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l32785_5711138f50_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l32785_5711138f50_23)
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
                    value_25 = local_t2p_l32785_5711138f50_23
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l32783_fb61988b8b_7
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l32784_73714cbc26_15
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = _Cell("")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(1.0)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("")
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(False)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l32782_b44e4a9e44_4.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _storage._copy_722c8d56560652(value_39, False)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            def value_42(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_packages_client_ui_primitives_src_client_79bbd4a896(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_43 = capture0.get()
                                    value_44 = _storage._copy_722c8d56560652(value_43, True)
                                    value_45 = _Cell(value_44)
                                    return value_42(value_45)
                                return _Function(fn_packages_client_ui_primitives_src_client_79bbd4a896, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_79bbd4a896), (state, capture0,))
                            value_46 = _roots.keep(value_42(value_41))
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_34, value_35, value_36, value_37, value_38, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l32786_f08a59d59e_50 = _roots.bind(_Cell(value_50))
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
                        value_52 = _roots.keep(local_t2p_l32786_f08a59d59e_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_30, value_33, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = state.global_packages_client_ui_primitives_src_client_d0302196f7.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("MAX_REPORT_FRAME_INDEX")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("Gt")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_57, value_62, value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
                return value_66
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_b626dc437f = False
def fn_packages_client_ui_primitives_src_client_b626dc437f(state, local_t2p_l32787_50695450c1_0, local_t2p_l32788_a50d4263b0_1, local_t2p_l32789_343250a5ba_2, local_t2p_l32790_318f8be977_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_b626dc437f"
    global _linked_fn_packages_client_ui_primitives_src_client_b626dc437f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_b626dc437f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_b626dc437f = True
    with state._heap.frame(state, (local_t2p_l32787_50695450c1_0, local_t2p_l32788_a50d4263b0_1, local_t2p_l32789_343250a5ba_2, local_t2p_l32790_318f8be977_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("r0")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l32791_873a62d0c3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l32791_873a62d0c3_7)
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
                value_9 = _Cell("r1")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l32792_279d070455_11 = value_11
                _roots.scopes[-1].append(local_t2p_l32792_279d070455_11)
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
                value_13 = _Cell("r2")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l32793_95e672bc5d_15 = value_15
                _roots.scopes[-1].append(local_t2p_l32793_95e672bc5d_15)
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
                value_17 = _Cell("r3")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l32794_4e0da91a77_19 = value_19
                _roots.scopes[-1].append(local_t2p_l32794_4e0da91a77_19)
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
                value_21 = _Cell("r4")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l32795_2db31d1a1a_23 = value_23
                _roots.scopes[-1].append(local_t2p_l32795_2db31d1a1a_23)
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
                value_25 = _Cell("r5")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l32796_4b7584d225_27 = value_27
                _roots.scopes[-1].append(local_t2p_l32796_4b7584d225_27)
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
                value_29 = _Cell("cadence")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l32797_55c2ddda2c_31 = value_31
                _roots.scopes[-1].append(local_t2p_l32797_55c2ddda2c_31)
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
                value_33 = local_t2p_l32790_318f8be977_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l32798_b8c6b6a767_36 = _roots.bind(_Cell(value_36))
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
                value_38 = local_t2p_l32791_873a62d0c3_7
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32799_eeb92b686e_39 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_41 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l32798_b8c6b6a767_36.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_45, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l32799_eeb92b686e_39.value = _storage._store_722c8d56560652(local_t2p_l32799_eeb92b686e_39.value, value_47)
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
                            except _Thrown as value_42:
                                if value_42.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32800_449b232f51_47 = _roots.bind(_Cell(value_42.value))
                                        with _roots.heap.statement_context:
                                            value_49 = None
                                            try:
                                                try:
                                                    def value_51():
                                                        with _roots.heap.statement_context:
                                                            value_52 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_54 = local_t2p_l32798_b8c6b6a767_36.get()
                                                                        _stmt_stack[-1].append(value_54)
                                                                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                                        _stmt_stack[-1].append(value_55)
                                                                        value_56 = _Cell(value_55)
                                                                        _stmt_stack[-1].append(value_56)
                                                                        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_56)
                                                                except _Thrown as value_53:
                                                                    if value_53.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32801_dde6cd70bf_57 = _roots.bind(_Cell(value_53.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_53:
                                                                value_52 = value_53
                                                            if not isinstance(value_52, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_52):
                                                                        pass
                                                                except BaseException as value_53:
                                                                    value_52 = value_53
                                                            if value_52 is not None:
                                                                raise value_52
                                                    value_51()
                                                except _Thrown as value_50:
                                                    if value_50.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32802_14b23ed4b4_58 = _roots.bind(_Cell(value_50.value))
                                                    else:
                                                        raise
                                            except BaseException as value_50:
                                                value_49 = value_50
                                            if not isinstance(value_49, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_49):
                                                        pass
                                                except BaseException as value_50:
                                                    value_49 = value_50
                                            if value_49 is not None:
                                                raise value_49
                                        _stmt_stack.append([])
                                        try:
                                            value_60 = local_t2p_l32800_449b232f51_47.get()
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _storage._copy_722c8d56560652(value_60, False)
                                            _stmt_stack[-1].append(value_61)
                                            raise _Thrown("_exception_722c8d56560652", value_61, True)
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
                        except BaseException as value_42:
                            value_41 = value_42
                        if not isinstance(value_41, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_41):
                                    pass
                            except BaseException as value_42:
                                value_41 = value_42
                        if value_41 is not None:
                            raise value_41
                    value_62 = local_t2p_l32799_eeb92b686e_39.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_65)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l32792_279d070455_11
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32803_c0c1457f0f_68 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_70 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l32798_b8c6b6a767_36.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _storage._copy_722c8d56560652(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_74, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l32803_c0c1457f0f_68.value = _storage._store_722c8d56560652(local_t2p_l32803_c0c1457f0f_68.value, value_76)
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
                            except _Thrown as value_71:
                                if value_71.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32804_388d6bec59_76 = _roots.bind(_Cell(value_71.value))
                                        with _roots.heap.statement_context:
                                            value_78 = None
                                            try:
                                                try:
                                                    def value_80():
                                                        with _roots.heap.statement_context:
                                                            value_81 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_83 = local_t2p_l32798_b8c6b6a767_36.get()
                                                                        _stmt_stack[-1].append(value_83)
                                                                        value_84 = _storage._copy_722c8d56560652(value_83, False)
                                                                        _stmt_stack[-1].append(value_84)
                                                                        value_85 = _Cell(value_84)
                                                                        _stmt_stack[-1].append(value_85)
                                                                        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_85)
                                                                except _Thrown as value_82:
                                                                    if value_82.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32805_f052805c10_86 = _roots.bind(_Cell(value_82.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_82:
                                                                value_81 = value_82
                                                            if not isinstance(value_81, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_81):
                                                                        pass
                                                                except BaseException as value_82:
                                                                    value_81 = value_82
                                                            if value_81 is not None:
                                                                raise value_81
                                                    value_80()
                                                except _Thrown as value_79:
                                                    if value_79.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32806_2327215fac_87 = _roots.bind(_Cell(value_79.value))
                                                    else:
                                                        raise
                                            except BaseException as value_79:
                                                value_78 = value_79
                                            if not isinstance(value_78, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_78):
                                                        pass
                                                except BaseException as value_79:
                                                    value_78 = value_79
                                            if value_78 is not None:
                                                raise value_78
                                        _stmt_stack.append([])
                                        try:
                                            value_89 = local_t2p_l32804_388d6bec59_76.get()
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _storage._copy_722c8d56560652(value_89, False)
                                            _stmt_stack[-1].append(value_90)
                                            raise _Thrown("_exception_722c8d56560652", value_90, True)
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
                        except BaseException as value_71:
                            value_70 = value_71
                        if not isinstance(value_70, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_70):
                                    pass
                            except BaseException as value_71:
                                value_70 = value_71
                        if value_70 is not None:
                            raise value_70
                    value_91 = local_t2p_l32803_c0c1457f0f_68.get()
                    _stmt_stack[-1].append(value_91)
                    value_92 = _storage._copy_722c8d56560652(value_91, False)
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_94)
            with _roots.heap.statement_context:
                value_96 = local_t2p_l32793_95e672bc5d_15
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32807_71fd24b7be_97 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_99 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l32798_b8c6b6a767_36.get()
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _storage._copy_722c8d56560652(value_101, False)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_103, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    local_t2p_l32807_71fd24b7be_97.value = _storage._store_722c8d56560652(local_t2p_l32807_71fd24b7be_97.value, value_105)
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
                            except _Thrown as value_100:
                                if value_100.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32808_ce41bfef69_105 = _roots.bind(_Cell(value_100.value))
                                        with _roots.heap.statement_context:
                                            value_107 = None
                                            try:
                                                try:
                                                    def value_109():
                                                        with _roots.heap.statement_context:
                                                            value_110 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_112 = local_t2p_l32798_b8c6b6a767_36.get()
                                                                        _stmt_stack[-1].append(value_112)
                                                                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                                                                        _stmt_stack[-1].append(value_113)
                                                                        value_114 = _Cell(value_113)
                                                                        _stmt_stack[-1].append(value_114)
                                                                        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_114)
                                                                except _Thrown as value_111:
                                                                    if value_111.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32809_c11c9d77f6_115 = _roots.bind(_Cell(value_111.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_111:
                                                                value_110 = value_111
                                                            if not isinstance(value_110, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_110):
                                                                        pass
                                                                except BaseException as value_111:
                                                                    value_110 = value_111
                                                            if value_110 is not None:
                                                                raise value_110
                                                    value_109()
                                                except _Thrown as value_108:
                                                    if value_108.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32810_8c9759eaef_116 = _roots.bind(_Cell(value_108.value))
                                                    else:
                                                        raise
                                            except BaseException as value_108:
                                                value_107 = value_108
                                            if not isinstance(value_107, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_107):
                                                        pass
                                                except BaseException as value_108:
                                                    value_107 = value_108
                                            if value_107 is not None:
                                                raise value_107
                                        _stmt_stack.append([])
                                        try:
                                            value_118 = local_t2p_l32808_ce41bfef69_105.get()
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _storage._copy_722c8d56560652(value_118, False)
                                            _stmt_stack[-1].append(value_119)
                                            raise _Thrown("_exception_722c8d56560652", value_119, True)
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
                        except BaseException as value_100:
                            value_99 = value_100
                        if not isinstance(value_99, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_99):
                                    pass
                            except BaseException as value_100:
                                value_99 = value_100
                        if value_99 is not None:
                            raise value_99
                    value_120 = local_t2p_l32807_71fd24b7be_97.get()
                    _stmt_stack[-1].append(value_120)
                    value_121 = _storage._copy_722c8d56560652(value_120, False)
                    _stmt_stack[-1].append(value_121)
                    value_122 = value_121
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_123)
            with _roots.heap.statement_context:
                value_125 = local_t2p_l32794_4e0da91a77_19
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32811_f29e830cda_126 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_128 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l32798_b8c6b6a767_36.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _storage._copy_722c8d56560652(value_130, False)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_132, value_133)
                                    _stmt_stack[-1].append(value_134)
                                    local_t2p_l32811_f29e830cda_126.value = _storage._store_722c8d56560652(local_t2p_l32811_f29e830cda_126.value, value_134)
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
                            except _Thrown as value_129:
                                if value_129.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32812_59765de9b6_134 = _roots.bind(_Cell(value_129.value))
                                        with _roots.heap.statement_context:
                                            value_136 = None
                                            try:
                                                try:
                                                    def value_138():
                                                        with _roots.heap.statement_context:
                                                            value_139 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_141 = local_t2p_l32798_b8c6b6a767_36.get()
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = _storage._copy_722c8d56560652(value_141, False)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_143)
                                                                except _Thrown as value_140:
                                                                    if value_140.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32813_e04c949823_144 = _roots.bind(_Cell(value_140.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_140:
                                                                value_139 = value_140
                                                            if not isinstance(value_139, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_139):
                                                                        pass
                                                                except BaseException as value_140:
                                                                    value_139 = value_140
                                                            if value_139 is not None:
                                                                raise value_139
                                                    value_138()
                                                except _Thrown as value_137:
                                                    if value_137.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32814_0a95373a25_145 = _roots.bind(_Cell(value_137.value))
                                                    else:
                                                        raise
                                            except BaseException as value_137:
                                                value_136 = value_137
                                            if not isinstance(value_136, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_136):
                                                        pass
                                                except BaseException as value_137:
                                                    value_136 = value_137
                                            if value_136 is not None:
                                                raise value_136
                                        _stmt_stack.append([])
                                        try:
                                            value_147 = local_t2p_l32812_59765de9b6_134.get()
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = _storage._copy_722c8d56560652(value_147, False)
                                            _stmt_stack[-1].append(value_148)
                                            raise _Thrown("_exception_722c8d56560652", value_148, True)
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
                        except BaseException as value_129:
                            value_128 = value_129
                        if not isinstance(value_128, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_128):
                                    pass
                            except BaseException as value_129:
                                value_128 = value_129
                        if value_128 is not None:
                            raise value_128
                    value_149 = local_t2p_l32811_f29e830cda_126.get()
                    _stmt_stack[-1].append(value_149)
                    value_150 = _storage._copy_722c8d56560652(value_149, False)
                    _stmt_stack[-1].append(value_150)
                    value_151 = value_150
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_126, value_152)
            with _roots.heap.statement_context:
                value_154 = local_t2p_l32795_2db31d1a1a_23
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32815_974053642f_155 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_157 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l32798_b8c6b6a767_36.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _storage._copy_722c8d56560652(value_159, False)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_161, value_162)
                                    _stmt_stack[-1].append(value_163)
                                    local_t2p_l32815_974053642f_155.value = _storage._store_722c8d56560652(local_t2p_l32815_974053642f_155.value, value_163)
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
                            except _Thrown as value_158:
                                if value_158.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32816_7ce54c9943_163 = _roots.bind(_Cell(value_158.value))
                                        with _roots.heap.statement_context:
                                            value_165 = None
                                            try:
                                                try:
                                                    def value_167():
                                                        with _roots.heap.statement_context:
                                                            value_168 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_170 = local_t2p_l32798_b8c6b6a767_36.get()
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_171 = _storage._copy_722c8d56560652(value_170, False)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = _Cell(value_171)
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_172)
                                                                except _Thrown as value_169:
                                                                    if value_169.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32817_81c59a561d_173 = _roots.bind(_Cell(value_169.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_169:
                                                                value_168 = value_169
                                                            if not isinstance(value_168, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_168):
                                                                        pass
                                                                except BaseException as value_169:
                                                                    value_168 = value_169
                                                            if value_168 is not None:
                                                                raise value_168
                                                    value_167()
                                                except _Thrown as value_166:
                                                    if value_166.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32818_2859fba03c_174 = _roots.bind(_Cell(value_166.value))
                                                    else:
                                                        raise
                                            except BaseException as value_166:
                                                value_165 = value_166
                                            if not isinstance(value_165, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_165):
                                                        pass
                                                except BaseException as value_166:
                                                    value_165 = value_166
                                            if value_165 is not None:
                                                raise value_165
                                        _stmt_stack.append([])
                                        try:
                                            value_176 = local_t2p_l32816_7ce54c9943_163.get()
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = _storage._copy_722c8d56560652(value_176, False)
                                            _stmt_stack[-1].append(value_177)
                                            raise _Thrown("_exception_722c8d56560652", value_177, True)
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
                        except BaseException as value_158:
                            value_157 = value_158
                        if not isinstance(value_157, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_157):
                                    pass
                            except BaseException as value_158:
                                value_157 = value_158
                        if value_157 is not None:
                            raise value_157
                    value_178 = local_t2p_l32815_974053642f_155.get()
                    _stmt_stack[-1].append(value_178)
                    value_179 = _storage._copy_722c8d56560652(value_178, False)
                    _stmt_stack[-1].append(value_179)
                    value_180 = value_179
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_155, value_181)
            with _roots.heap.statement_context:
                value_183 = local_t2p_l32796_4b7584d225_27
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32819_1f2e628bec_184 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_186 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_188 = local_t2p_l32798_b8c6b6a767_36.get()
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _storage._copy_722c8d56560652(value_188, False)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(5.0)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_190, value_191)
                                    _stmt_stack[-1].append(value_192)
                                    local_t2p_l32819_1f2e628bec_184.value = _storage._store_722c8d56560652(local_t2p_l32819_1f2e628bec_184.value, value_192)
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
                            except _Thrown as value_187:
                                if value_187.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32820_dd42db3495_192 = _roots.bind(_Cell(value_187.value))
                                        with _roots.heap.statement_context:
                                            value_194 = None
                                            try:
                                                try:
                                                    def value_196():
                                                        with _roots.heap.statement_context:
                                                            value_197 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_199 = local_t2p_l32798_b8c6b6a767_36.get()
                                                                        _stmt_stack[-1].append(value_199)
                                                                        value_200 = _storage._copy_722c8d56560652(value_199, False)
                                                                        _stmt_stack[-1].append(value_200)
                                                                        value_201 = _Cell(value_200)
                                                                        _stmt_stack[-1].append(value_201)
                                                                        value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_201)
                                                                except _Thrown as value_198:
                                                                    if value_198.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32821_ea47fed4aa_202 = _roots.bind(_Cell(value_198.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_198:
                                                                value_197 = value_198
                                                            if not isinstance(value_197, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_197):
                                                                        pass
                                                                except BaseException as value_198:
                                                                    value_197 = value_198
                                                            if value_197 is not None:
                                                                raise value_197
                                                    value_196()
                                                except _Thrown as value_195:
                                                    if value_195.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32822_aec45cb66a_203 = _roots.bind(_Cell(value_195.value))
                                                    else:
                                                        raise
                                            except BaseException as value_195:
                                                value_194 = value_195
                                            if not isinstance(value_194, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_194):
                                                        pass
                                                except BaseException as value_195:
                                                    value_194 = value_195
                                            if value_194 is not None:
                                                raise value_194
                                        _stmt_stack.append([])
                                        try:
                                            value_205 = local_t2p_l32820_dd42db3495_192.get()
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _storage._copy_722c8d56560652(value_205, False)
                                            _stmt_stack[-1].append(value_206)
                                            raise _Thrown("_exception_722c8d56560652", value_206, True)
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
                        except BaseException as value_187:
                            value_186 = value_187
                        if not isinstance(value_186, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_186):
                                    pass
                            except BaseException as value_187:
                                value_186 = value_187
                        if value_186 is not None:
                            raise value_186
                    value_207 = local_t2p_l32819_1f2e628bec_184.get()
                    _stmt_stack[-1].append(value_207)
                    value_208 = _storage._copy_722c8d56560652(value_207, False)
                    _stmt_stack[-1].append(value_208)
                    value_209 = value_208
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_184, value_210)
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l32798_b8c6b6a767_36.get()
                _stmt_stack[-1].append(value_212)
                value_213 = _storage._copy_722c8d56560652(value_212, False)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(6.0)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_214, value_215)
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
                value_217 = local_t2p_l32797_55c2ddda2c_31
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_219 = _Cell("Math")
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(True)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_219, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l32823_a10bdc22fa_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l32823_a10bdc22fa_221)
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
                        value_223 = local_t2p_l32823_a10bdc22fa_221
                        value_224 = _storage._copy_722c8d56560652(value_223, False)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = "min"
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_225, value_228)
                        _stmt_stack[-1].append(value_229)
                        local_t2p_l32824_18292a901e_229 = value_229
                        _roots.scopes[-1].append(local_t2p_l32824_18292a901e_229)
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
                        value_231 = local_t2p_l32823_a10bdc22fa_221
                        value_232 = _storage._copy_722c8d56560652(value_231, False)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = local_t2p_l32824_18292a901e_229
                        value_235 = _storage._copy_722c8d56560652(value_234, False)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_233, value_236)
                        _stmt_stack[-1].append(value_237)
                        local_t2p_l32825_e8e608b228_237 = value_237
                        _roots.scopes[-1].append(local_t2p_l32825_e8e608b228_237)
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
                    value_239 = local_t2p_l32825_e8e608b228_237
                    value_240 = _storage._copy_722c8d56560652(value_239, False)
                    _stmt_stack[-1].append(value_240)
                    value_241 = _Cell(value_240)
                    _stmt_stack[-1].append(value_241)
                    value_242 = local_t2p_l32823_a10bdc22fa_221
                    value_243 = _storage._copy_722c8d56560652(value_242, False)
                    _stmt_stack[-1].append(value_243)
                    value_244 = _Cell(value_243)
                    _stmt_stack[-1].append(value_244)
                    value_245 = local_t2p_l32824_18292a901e_229
                    value_246 = _storage._copy_722c8d56560652(value_245, False)
                    _stmt_stack[-1].append(value_246)
                    value_247 = _Cell(value_246)
                    _stmt_stack[-1].append(value_247)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_248 = local_t2p_l32793_95e672bc5d_15
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = local_t2p_l32792_279d070455_11
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_251, value_255)
                            _stmt_stack[-1].append(value_256)
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = local_t2p_l32794_4e0da91a77_19
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = local_t2p_l32793_95e672bc5d_15
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_261, value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = local_t2p_l32795_2db31d1a1a_23
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = local_t2p_l32794_4e0da91a77_19
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_271, value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = _Cell(value_276)
                            _stmt_stack[-1].append(value_277)
                            value_278 = local_t2p_l32796_4b7584d225_27
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = local_t2p_l32795_2db31d1a1a_23
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_281, value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = _roots.keep(_Vector([value_257, value_267, value_277, value_287], 4))
                            local_t2p_l32826_2a46e17203_288 = _roots.bind(_Cell(value_288))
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
                        value_290 = _roots.keep(local_t2p_l32826_2a46e17203_288)
                        value_291 = value_290
                    value_292 = _Cell(value_291)
                    _stmt_stack[-1].append(value_292)
                    value_293 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_241, value_244, value_247, value_292)
                    _stmt_stack[-1].append(value_293)
                    value_294 = value_293
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_218, value_295)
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
                value_297 = local_t2p_l32792_279d070455_11
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = local_t2p_l32791_873a62d0c3_7
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_300, value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = state.global_packages_client_ui_primitives_src_client_88ca9ddb5f.get()
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell("MAX_FIRST_FRAME_GAP_RATIO")
                _stmt_stack[-1].append(value_309)
                value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_308, value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = local_t2p_l32797_55c2ddda2c_31
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_311, value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = state.global_packages_client_ui_primitives_src_client_e48aaf85f5.get()
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = _Cell("FIRST_FRAME_GAP_EPSILON_MS")
                _stmt_stack[-1].append(value_320)
                value_321 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_319, value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_317, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell("Le")
                _stmt_stack[-1].append(value_325)
                value_326 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_306, value_324, value_325)
                value_327 = value_326
                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                _stmt_stack[-1].append(value_328)
                raise _Return(value_328)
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
                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_329)
                raise _Return(value_329)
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

_linked_fn_packages_client_ui_primitives_src_client_8c2701e277 = False
def fn_packages_client_ui_primitives_src_client_8c2701e277(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_8c2701e277"
    global _linked_fn_packages_client_ui_primitives_src_client_8c2701e277, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8c2701e277:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8c2701e277 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_7a8a8202c1.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = 1500.0
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_5)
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
                value_7 = state.global_packages_client_ui_primitives_src_client_cebd7bd57b.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = "--dsh-state-dot-phase"
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_11)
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
                value_13 = state.global_packages_client_ui_primitives_src_client_92f15a33ff.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = "data-state-dot-restart"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17)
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
                value_19 = state.global_packages_client_ui_primitives_src_client_a295e66b48.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = 40.0
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_23)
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
                value_25 = state.global_packages_client_ui_primitives_src_client_44e70e70eb.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = 6.0
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_29)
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
                value_31 = state.global_packages_client_ui_primitives_src_client_88ca9ddb5f.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = 2.0
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_35)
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
                value_37 = state.global_packages_client_ui_primitives_src_client_e48aaf85f5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = 1.0
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_41)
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
                value_43 = state.global_packages_client_ui_primitives_src_client_d0302196f7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = 2.0
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_47)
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
                value_49 = state.global_packages_client_ui_primitives_src_client_0afdcbdb1a.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = 0.5
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_53)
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
                value_55 = state.global_packages_client_ui_primitives_src_client_10ba8e6f72.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_57 = _Cell("OngoingLoaderClock")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l32827_8539132839_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l32827_8539132839_59)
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
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l32828_76db34042b_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l32828_76db34042b_61)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = _Cell("OngoingLoaderClock")
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l32827_8539132839_59
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        def value_66(capture0):
                            def invoke(argument1, argument2, argument3):
                                return fn_packages_client_ui_primitives_src_client_829b010d8e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_67 = capture0.get()
                                value_68 = _Cell(value_67)
                                return value_66(value_68)
                            return _Function(fn_packages_client_ui_primitives_src_client_829b010d8e, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_829b010d8e), (state, capture0,))
                        value_69 = _roots.keep(value_66(value_65))
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l32828_76db34042b_61
                        value_72 = _storage._copy_722c8d56560652(value_71, False)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, value_63, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l32829_2da2c80501_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l32829_2da2c80501_74)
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
                        value_76 = local_t2p_l32829_2da2c80501_74
                        value_77 = _storage._copy_722c8d56560652(value_76, False)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("prototype")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l32830_a2b2221087_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l32830_a2b2221087_80)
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
                        value_82 = local_t2p_l32830_a2b2221087_80
                        value_83 = _storage._copy_722c8d56560652(value_82, False)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("start")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("start")
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(0.0)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l32827_8539132839_59
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        def value_90(capture0):
                            def invoke(argument1, argument2):
                                return fn_packages_client_ui_primitives_src_client_e8fea15728(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_91 = capture0.get()
                                value_92 = _Cell(value_91)
                                return value_90(value_92)
                            return _Function(fn_packages_client_ui_primitives_src_client_e8fea15728, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_e8fea15728), (state, capture0,))
                        value_93 = _roots.keep(value_90(value_89))
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_86, value_87, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_84, value_85, value_96)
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
                        value_98 = local_t2p_l32830_a2b2221087_80
                        value_99 = _storage._copy_722c8d56560652(value_98, False)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("stop")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("stop")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(0.0)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l32827_8539132839_59
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        def value_106(capture0):
                            def invoke(argument1, argument2):
                                return fn_packages_client_ui_primitives_src_client_aaff003786(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_107 = capture0.get()
                                value_108 = _Cell(value_107)
                                return value_106(value_108)
                            return _Function(fn_packages_client_ui_primitives_src_client_aaff003786, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_aaff003786), (state, capture0,))
                        value_109 = _roots.keep(value_106(value_105))
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_102, value_103, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_100, value_101, value_112)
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
                        value_114 = local_t2p_l32830_a2b2221087_80
                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("write")
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("write")
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(1.0)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l32827_8539132839_59
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        def value_122(capture0):
                            def invoke(argument1, argument2):
                                return fn_packages_client_ui_primitives_src_client_81e3546578(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_123 = capture0.get()
                                value_124 = _Cell(value_123)
                                return value_122(value_124)
                            return _Function(fn_packages_client_ui_primitives_src_client_81e3546578, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_81e3546578), (state, capture0,))
                        value_125 = _roots.keep(value_122(value_121))
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_118, value_119, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_116, value_117, value_128)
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
                        value_130 = local_t2p_l32830_a2b2221087_80
                        value_131 = _storage._copy_722c8d56560652(value_130, False)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("stopSampling")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("stopSampling")
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(0.0)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l32827_8539132839_59
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        def value_138(capture0):
                            def invoke(argument1, argument2):
                                return fn_packages_client_ui_primitives_src_client_49972ae250(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_139 = capture0.get()
                                value_140 = _Cell(value_139)
                                return value_138(value_140)
                            return _Function(fn_packages_client_ui_primitives_src_client_49972ae250, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_49972ae250), (state, capture0,))
                        value_141 = _roots.keep(value_138(value_137))
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_134, value_135, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_132, value_133, value_144)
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
                        value_146 = local_t2p_l32830_a2b2221087_80
                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("restoreOnFrame")
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("restoreOnFrame")
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(1.0)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l32827_8539132839_59
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        def value_154(capture0):
                            def invoke(argument1, argument2):
                                return fn_packages_client_ui_primitives_src_client_9f3e5587e2(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_155 = capture0.get()
                                value_156 = _Cell(value_155)
                                return value_154(value_156)
                            return _Function(fn_packages_client_ui_primitives_src_client_9f3e5587e2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_9f3e5587e2), (state, capture0,))
                        value_157 = _roots.keep(value_154(value_153))
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_150, value_151, value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_148, value_149, value_160)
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
                        value_162 = local_t2p_l32830_a2b2221087_80
                        value_163 = _storage._copy_722c8d56560652(value_162, False)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("restart")
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("restart")
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(1.0)
                        _stmt_stack[-1].append(value_167)
                        value_168 = local_t2p_l32827_8539132839_59
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        def value_170(capture0):
                            def invoke(argument1, argument2):
                                return fn_packages_client_ui_primitives_src_client_732807d012(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_171 = capture0.get()
                                value_172 = _Cell(value_171)
                                return value_170(value_172)
                            return _Function(fn_packages_client_ui_primitives_src_client_732807d012, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_732807d012), (state, capture0,))
                        value_173 = _roots.keep(value_170(value_169))
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_166, value_167, value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_164, value_165, value_176)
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
                        value_178 = local_t2p_l32827_8539132839_59
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = local_t2p_l32829_2da2c80501_74
                        value_181 = _storage._copy_722c8d56560652(value_180, False)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_179, value_182)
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
                    value_184 = local_t2p_l32829_2da2c80501_74
                    value_185 = _storage._copy_722c8d56560652(value_184, False)
                    _stmt_stack[-1].append(value_185)
                    value_186 = value_185
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_187)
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

def fn_packages_client_ui_primitives_src_client_47efc6a77a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_47efc6a77a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l32831_eabd5038af_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l32831_eabd5038af_1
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

_linked_fn_packages_client_ui_primitives_src_client_fd8f003ef4 = False
def fn_packages_client_ui_primitives_src_client_fd8f003ef4(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_fd8f003ef4"
    global _linked_fn_packages_client_ui_primitives_src_client_fd8f003ef4, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_fd8f003ef4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_fd8f003ef4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_81a645d2b9.get()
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
                value_4 = state.global_packages_client_ui_primitives_src_client_81a645d2b9.get()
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
                value_7 = state.global_packages_client_ui_primitives_src_client_81a645d2b9.get()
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

_linked_fn_packages_client_ui_primitives_src_client_25a210a271 = False
def fn_packages_client_ui_primitives_src_client_25a210a271(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_25a210a271"
    global _linked_fn_packages_client_ui_primitives_src_client_25a210a271, unit_5f1acd6a945c
    if not _linked_fn_packages_client_ui_primitives_src_client_25a210a271:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_ui_primitives_src_client_25a210a271 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("OngoingLoaderClock")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_ui_primitives_src_client_81a645d2b9.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("OngoingLoaderClock_2770")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_0cb2e8b5a0(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_ui_primitives_src_client_0cb2e8b5a0, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_0cb2e8b5a0), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l32832_3d75cfaca6_10 = _roots.bind(_Cell(value_10))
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
                value_12 = local_t2p_l32832_3d75cfaca6_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_7511e8968a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7511e8968a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l32833_3c8815338c_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l32833_3c8815338c_1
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

_linked_fn_packages_client_ui_primitives_src_client_9e479c9e4b = False
def fn_packages_client_ui_primitives_src_client_9e479c9e4b(state, local_t2p_l32834_4e9377badd_0, local_t2p_l32835_c5840cc603_1, local_t2p_l32836_c8b8ade451_2, local_t2p_l32837_8602bebb86_3, local_t2p_l32838_85d91314c1_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_9e479c9e4b"
    global _linked_fn_packages_client_ui_primitives_src_client_9e479c9e4b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_9e479c9e4b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_9e479c9e4b = True
    with state._heap.frame(state, (local_t2p_l32834_4e9377badd_0, local_t2p_l32835_c5840cc603_1, local_t2p_l32836_c8b8ade451_2, local_t2p_l32837_8602bebb86_3, local_t2p_l32838_85d91314c1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Math")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l32839_92aefc008e_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l32839_92aefc008e_8)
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
                        value_10 = local_t2p_l32839_92aefc008e_8
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "abs"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l32840_44ad7741f6_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l32840_44ad7741f6_16)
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
                        value_18 = local_t2p_l32839_92aefc008e_8
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l32840_44ad7741f6_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l32841_691b539f7d_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l32841_691b539f7d_24)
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
                    value_26 = local_t2p_l32841_691b539f7d_24
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l32839_92aefc008e_8
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l32840_44ad7741f6_16
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l32838_85d91314c1_4.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l32834_4e9377badd_0.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_37, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_42], 1))
                            local_t2p_l32842_1443d17ddf_43 = _roots.bind(_Cell(value_43))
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
                        value_45 = _roots.keep(local_t2p_l32842_1443d17ddf_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_31, value_34, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = state.global_packages_client_ui_primitives_src_client_0afdcbdb1a.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("SAME_FRAME_TOLERANCE_MS")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("Le")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_50, value_55, value_56)
                value_58 = value_57
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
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

_linked_fn_packages_client_ui_primitives_src_client_79bbd4a896 = False
def fn_packages_client_ui_primitives_src_client_79bbd4a896(state, local_t2p_l32843_37b3c386de_0, local_t2p_l32844_c2fec76d31_1, local_t2p_l32845_20b9a3ad43_2, local_t2p_l32846_f7a396acca_3, local_t2p_l32847_4f7945116e_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_79bbd4a896"
    global _linked_fn_packages_client_ui_primitives_src_client_79bbd4a896, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_79bbd4a896:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_79bbd4a896 = True
    with state._heap.frame(state, (local_t2p_l32843_37b3c386de_0, local_t2p_l32844_c2fec76d31_1, local_t2p_l32845_20b9a3ad43_2, local_t2p_l32846_f7a396acca_3, local_t2p_l32847_4f7945116e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l32843_37b3c386de_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l32847_4f7945116e_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l32844_c2fec76d31_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l32845_20b9a3ad43_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32847_4f7945116e_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_packages_client_ui_primitives_src_client_9e479c9e4b(state, value_8, value_10, value_13, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_packages_client_ui_primitives_src_client_62dde80f64 = False
def fn_packages_client_ui_primitives_src_client_62dde80f64(state, local_t2p_l32848_b35d8a6fb5_0, local_t2p_l32849_dad006f989_1):
    "Generated function: fn_packages_client_ui_primitives_src_client_62dde80f64"
    global _linked_fn_packages_client_ui_primitives_src_client_62dde80f64, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_62dde80f64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_62dde80f64 = True
    with state._heap.frame(state, (local_t2p_l32848_b35d8a6fb5_0, local_t2p_l32849_dad006f989_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l32849_dad006f989_1.get()
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        local_t2p_l32850_18b9373a6e_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l32850_18b9373a6e_4)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l32850_18b9373a6e_4
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "write"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l32851_34662848fe_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l32851_34662848fe_12)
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
                        value_14 = local_t2p_l32850_18b9373a6e_4
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l32851_34662848fe_12
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l32852_dec1bc62a6_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l32852_dec1bc62a6_20)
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
                    value_22 = local_t2p_l32852_dec1bc62a6_20
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l32850_18b9373a6e_4
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l32851_34662848fe_12
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = _Cell("performance")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(True)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l32853_c7555082ef_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l32853_c7555082ef_33)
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
                                    value_35 = local_t2p_l32853_c7555082ef_33
                                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = "now"
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l32854_45600a837c_41 = value_41
                                    _roots.scopes[-1].append(local_t2p_l32854_45600a837c_41)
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
                                    value_43 = local_t2p_l32853_c7555082ef_33
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l32854_45600a837c_41
                                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l32855_1ab2e282d2_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l32855_1ab2e282d2_49)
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
                                value_51 = local_t2p_l32855_1ab2e282d2_49
                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l32853_c7555082ef_33
                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l32854_45600a837c_41
                                value_58 = _storage._copy_722c8d56560652(value_57, False)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = _Vector([], 0)
                                        local_t2p_l32856_d203a33fee_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_62 = _roots.keep(local_t2p_l32856_d203a33fee_60)
                                    value_63 = value_62
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_56, value_59, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = value_65
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _roots.keep(_Vector([value_67], 1))
                            local_t2p_l32857_9afc558b9d_68 = _roots.bind(_Cell(value_68))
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
                        value_70 = _roots.keep(local_t2p_l32857_9afc558b9d_68)
                        value_71 = value_70
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_27, value_30, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = value_73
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
                        value_75 = local_t2p_l32849_dad006f989_1.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("element")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l32858_4a53769b2d_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l32858_4a53769b2d_79)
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
                        value_81 = local_t2p_l32858_4a53769b2d_79
                        value_82 = _storage._copy_722c8d56560652(value_81, False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = "addEventListener"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l32859_5eac154f7d_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l32859_5eac154f7d_87)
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
                        value_89 = local_t2p_l32858_4a53769b2d_79
                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l32859_5eac154f7d_87
                        value_93 = _storage._copy_722c8d56560652(value_92, False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_91, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l32860_aeedd87ad5_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l32860_aeedd87ad5_95)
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
                    value_97 = local_t2p_l32860_aeedd87ad5_95
                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                    _stmt_stack[-1].append(value_98)
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l32858_4a53769b2d_79
                    value_101 = _storage._copy_722c8d56560652(value_100, False)
                    _stmt_stack[-1].append(value_101)
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = local_t2p_l32859_5eac154f7d_87
                    value_104 = _storage._copy_722c8d56560652(value_103, False)
                    _stmt_stack[-1].append(value_104)
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_106 = "animationstart"
                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l32849_dad006f989_1.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _storage._copy_722c8d56560652(value_109, False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell("onStart")
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _roots.keep(_Vector([value_108, value_114], 2))
                            local_t2p_l32861_3fcb495822_115 = _roots.bind(_Cell(value_115))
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
                        value_117 = _roots.keep(local_t2p_l32861_3fcb495822_115)
                        value_118 = value_117
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_99, value_102, value_105, value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = value_120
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
                        value_122 = local_t2p_l32849_dad006f989_1.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _storage._copy_722c8d56560652(value_122, False)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("element")
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l32862_f099eb0cfc_126 = value_126
                        _roots.scopes[-1].append(local_t2p_l32862_f099eb0cfc_126)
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
                        value_128 = local_t2p_l32862_f099eb0cfc_126
                        value_129 = _storage._copy_722c8d56560652(value_128, False)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = "addEventListener"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_130, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l32863_a00cd5c4aa_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l32863_a00cd5c4aa_134)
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
                        value_136 = local_t2p_l32862_f099eb0cfc_126
                        value_137 = _storage._copy_722c8d56560652(value_136, False)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l32863_a00cd5c4aa_134
                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_141)
                        _stmt_stack[-1].append(value_142)
                        local_t2p_l32864_94217a1d87_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l32864_94217a1d87_142)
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
                    value_144 = local_t2p_l32864_94217a1d87_142
                    value_145 = _storage._copy_722c8d56560652(value_144, False)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = local_t2p_l32862_f099eb0cfc_126
                    value_148 = _storage._copy_722c8d56560652(value_147, False)
                    _stmt_stack[-1].append(value_148)
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l32863_a00cd5c4aa_134
                    value_151 = _storage._copy_722c8d56560652(value_150, False)
                    _stmt_stack[-1].append(value_151)
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_153 = "animationcancel"
                            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = local_t2p_l32849_dad006f989_1.get()
                            _stmt_stack[-1].append(value_156)
                            value_157 = _storage._copy_722c8d56560652(value_156, False)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell("onCancel")
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_158, value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = True
                            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _roots.keep(_Vector([value_155, value_161, value_164], 3))
                            local_t2p_l32865_71910b6dbf_165 = _roots.bind(_Cell(value_165))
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
                        value_167 = _roots.keep(local_t2p_l32865_71910b6dbf_165)
                        value_168 = value_167
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_149, value_152, value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = value_170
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
                    try:
                        value_172 = local_t2p_l32849_dad006f989_1.get()
                        value_173 = _storage._copy_722c8d56560652(value_172, False)
                        local_t2p_l32866_3f2fa826c2_173 = value_173
                        _roots.scopes[-1].append(local_t2p_l32866_3f2fa826c2_173)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l32866_3f2fa826c2_173
                        value_176 = _storage._copy_722c8d56560652(value_175, False)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = "restoreOnFrame"
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_177, value_180)
                        _stmt_stack[-1].append(value_181)
                        local_t2p_l32867_5fd9d64ebc_181 = value_181
                        _roots.scopes[-1].append(local_t2p_l32867_5fd9d64ebc_181)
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
                        value_183 = local_t2p_l32866_3f2fa826c2_173
                        value_184 = _storage._copy_722c8d56560652(value_183, False)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l32867_5fd9d64ebc_181
                        value_187 = _storage._copy_722c8d56560652(value_186, False)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_185, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l32868_bb90f7fba1_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l32868_bb90f7fba1_189)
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
                    value_191 = local_t2p_l32868_bb90f7fba1_189
                    value_192 = _storage._copy_722c8d56560652(value_191, False)
                    _stmt_stack[-1].append(value_192)
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = local_t2p_l32866_3f2fa826c2_173
                    value_195 = _storage._copy_722c8d56560652(value_194, False)
                    _stmt_stack[-1].append(value_195)
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = local_t2p_l32867_5fd9d64ebc_181
                    value_198 = _storage._copy_722c8d56560652(value_197, False)
                    _stmt_stack[-1].append(value_198)
                    value_199 = _Cell(value_198)
                    _stmt_stack[-1].append(value_199)
                    with _roots.heap.scope_context:
                        try:
                            value_200 = _Vector([], 0)
                            local_t2p_l32869_42aa943982_200 = _roots.bind(_Cell(value_200))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_202 = _roots.keep(local_t2p_l32869_42aa943982_200)
                        value_203 = value_202
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_193, value_196, value_199, value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = value_205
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
                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_207)
                return value_207
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_e8fea15728(state, local_t2p_l32870_2c6f1d1863_0, local_t2p_l32871_99c51900ae_1, local_t2p_l32872_71df3d1ff0_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_e8fea15728"
    with state._heap.frame(state, (local_t2p_l32870_2c6f1d1863_0, local_t2p_l32871_99c51900ae_1, local_t2p_l32872_71df3d1ff0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l32870_2c6f1d1863_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32871_99c51900ae_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_packages_client_ui_primitives_src_client_62dde80f64(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_packages_client_ui_primitives_src_client_a17850d009 = False
def fn_packages_client_ui_primitives_src_client_a17850d009(state, local_t2p_l32873_d3246ccc03_0, local_t2p_l32874_f27f49df96_1):
    "Generated function: fn_packages_client_ui_primitives_src_client_a17850d009"
    global _linked_fn_packages_client_ui_primitives_src_client_a17850d009, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_a17850d009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_a17850d009 = True
    with state._heap.frame(state, (local_t2p_l32873_d3246ccc03_0, local_t2p_l32874_f27f49df96_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l32874_f27f49df96_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("anchorFrame")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = 0.0
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_11)
                value_13 = not (value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("cancelAnimationFrame")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l32874_f27f49df96_1.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell("anchorFrame")
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _roots.keep(_Vector([value_29], 1))
                                local_t2p_l32875_dca11d1e6a_30 = _roots.bind(_Cell(value_30))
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
                            value_32 = _roots.keep(local_t2p_l32875_dca11d1e6a_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("cancelAnimationFrame")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_23, value_34, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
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
                    pass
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
                    try:
                        value_38 = local_t2p_l32874_f27f49df96_1.get()
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        local_t2p_l32876_38ca84c0bc_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l32876_38ca84c0bc_39)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l32876_38ca84c0bc_39
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = "stopSampling"
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l32877_4ec99a96c4_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l32877_4ec99a96c4_47)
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
                        value_49 = local_t2p_l32876_38ca84c0bc_39
                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l32877_4ec99a96c4_47
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l32878_7faa3ed8d7_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l32878_7faa3ed8d7_55)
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
                    value_57 = local_t2p_l32878_7faa3ed8d7_55
                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l32876_38ca84c0bc_39
                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l32877_4ec99a96c4_47
                    value_64 = _storage._copy_722c8d56560652(value_63, False)
                    _stmt_stack[-1].append(value_64)
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    with _roots.heap.scope_context:
                        try:
                            value_66 = _Vector([], 0)
                            local_t2p_l32879_e87d2cbbdb_66 = _roots.bind(_Cell(value_66))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l32879_e87d2cbbdb_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_62, value_65, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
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
                        value_73 = local_t2p_l32874_f27f49df96_1.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("element")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l32880_21c0ae80cb_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l32880_21c0ae80cb_77)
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
                        value_79 = local_t2p_l32880_21c0ae80cb_77
                        value_80 = _storage._copy_722c8d56560652(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = "removeEventListener"
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_81, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l32881_6da0712e32_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l32881_6da0712e32_85)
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
                        value_87 = local_t2p_l32880_21c0ae80cb_77
                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l32881_6da0712e32_85
                        value_91 = _storage._copy_722c8d56560652(value_90, False)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_89, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l32882_42df7ef4f4_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l32882_42df7ef4f4_93)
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
                    value_95 = local_t2p_l32882_42df7ef4f4_93
                    value_96 = _storage._copy_722c8d56560652(value_95, False)
                    _stmt_stack[-1].append(value_96)
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l32880_21c0ae80cb_77
                    value_99 = _storage._copy_722c8d56560652(value_98, False)
                    _stmt_stack[-1].append(value_99)
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = local_t2p_l32881_6da0712e32_85
                    value_102 = _storage._copy_722c8d56560652(value_101, False)
                    _stmt_stack[-1].append(value_102)
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_104 = "animationstart"
                            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l32874_f27f49df96_1.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = _storage._copy_722c8d56560652(value_107, False)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell("onStart")
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _roots.keep(_Vector([value_106, value_112], 2))
                            local_t2p_l32883_404501d568_113 = _roots.bind(_Cell(value_113))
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
                        value_115 = _roots.keep(local_t2p_l32883_404501d568_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_100, value_103, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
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
                        value_120 = local_t2p_l32874_f27f49df96_1.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _storage._copy_722c8d56560652(value_120, False)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("element")
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, value_123)
                        _stmt_stack[-1].append(value_124)
                        local_t2p_l32884_9c0095df74_124 = value_124
                        _roots.scopes[-1].append(local_t2p_l32884_9c0095df74_124)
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
                        value_126 = local_t2p_l32884_9c0095df74_124
                        value_127 = _storage._copy_722c8d56560652(value_126, False)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = "removeEventListener"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_128, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l32885_2f734524bd_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l32885_2f734524bd_132)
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
                        value_134 = local_t2p_l32884_9c0095df74_124
                        value_135 = _storage._copy_722c8d56560652(value_134, False)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l32885_2f734524bd_132
                        value_138 = _storage._copy_722c8d56560652(value_137, False)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_136, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l32886_eae7ba86e5_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l32886_eae7ba86e5_140)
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
                    value_142 = local_t2p_l32886_eae7ba86e5_140
                    value_143 = _storage._copy_722c8d56560652(value_142, False)
                    _stmt_stack[-1].append(value_143)
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = local_t2p_l32884_9c0095df74_124
                    value_146 = _storage._copy_722c8d56560652(value_145, False)
                    _stmt_stack[-1].append(value_146)
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = local_t2p_l32885_2f734524bd_132
                    value_149 = _storage._copy_722c8d56560652(value_148, False)
                    _stmt_stack[-1].append(value_149)
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_151 = "animationcancel"
                            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = local_t2p_l32874_f27f49df96_1.get()
                            _stmt_stack[-1].append(value_154)
                            value_155 = _storage._copy_722c8d56560652(value_154, False)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell("onCancel")
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_156, value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = True
                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_160,))
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _roots.keep(_Vector([value_153, value_159, value_162], 3))
                            local_t2p_l32887_5c6624a880_163 = _roots.bind(_Cell(value_163))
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
                        value_165 = _roots.keep(local_t2p_l32887_5c6624a880_163)
                        value_166 = value_165
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_144, value_147, value_150, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = value_168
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
                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_170)
                return value_170
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_aaff003786(state, local_t2p_l32888_a5e37ae164_0, local_t2p_l32889_1a64c6d34b_1, local_t2p_l32890_bdbb9f9ff4_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_aaff003786"
    with state._heap.frame(state, (local_t2p_l32888_a5e37ae164_0, local_t2p_l32889_1a64c6d34b_1, local_t2p_l32890_bdbb9f9ff4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l32888_a5e37ae164_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32889_1a64c6d34b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_packages_client_ui_primitives_src_client_a17850d009(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_packages_client_ui_primitives_src_client_6c7c9932d4 = False
def fn_packages_client_ui_primitives_src_client_6c7c9932d4(state, local_t2p_l32891_ab0c28fe90_0, local_t2p_l32892_444a466345_1, local_t2p_l32893_9c6c66546a_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_6c7c9932d4"
    global _linked_fn_packages_client_ui_primitives_src_client_6c7c9932d4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_6c7c9932d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_6c7c9932d4 = True
    with state._heap.frame(state, (local_t2p_l32891_ab0c28fe90_0, local_t2p_l32892_444a466345_1, local_t2p_l32893_9c6c66546a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l32892_444a466345_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("element")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("style")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l32894_b01b7891bf_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l32894_b01b7891bf_11)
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
                        value_13 = local_t2p_l32894_b01b7891bf_11
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "setProperty"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l32895_4996fa312d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l32895_4996fa312d_19)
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
                        value_21 = local_t2p_l32894_b01b7891bf_11
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l32895_4996fa312d_19
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l32896_436309e74d_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l32896_436309e74d_27)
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
                    value_29 = local_t2p_l32896_436309e74d_27
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l32894_b01b7891bf_11
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l32895_4996fa312d_19
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = state.global_packages_client_ui_primitives_src_client_cebd7bd57b.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("PHASE_PROPERTY")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = ""
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l32893_9c6c66546a_2.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _storage._copy_722c8d56560652(value_46, False)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = state.global_packages_client_ui_primitives_src_client_7a8a8202c1.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("LOADER_PERIOD_MS")
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, value_48, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = "ms"
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_59, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _roots.keep(_Vector([value_42, value_66], 2))
                            local_t2p_l32897_2502f25f0d_67 = _roots.bind(_Cell(value_67))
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
                        value_69 = _roots.keep(local_t2p_l32897_2502f25f0d_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_34, value_37, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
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
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_81e3546578 = False
def fn_packages_client_ui_primitives_src_client_81e3546578(state, local_t2p_l32898_fd9eee122a_0, local_t2p_l32899_3e010ccd36_1, local_t2p_l32900_d690add9f4_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_81e3546578"
    global _linked_fn_packages_client_ui_primitives_src_client_81e3546578, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_81e3546578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_81e3546578 = True
    with state._heap.frame(state, (local_t2p_l32898_fd9eee122a_0, local_t2p_l32899_3e010ccd36_1, local_t2p_l32900_d690add9f4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l32898_fd9eee122a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32899_3e010ccd36_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l32900_d690add9f4_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_packages_client_ui_primitives_src_client_6c7c9932d4(state, value_5, value_8, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_packages_client_ui_primitives_src_client_ba5813e8a9 = False
def fn_packages_client_ui_primitives_src_client_ba5813e8a9(state, local_t2p_l32901_252f233fc4_0, local_t2p_l32902_a038daa283_1):
    "Generated function: fn_packages_client_ui_primitives_src_client_ba5813e8a9"
    global _linked_fn_packages_client_ui_primitives_src_client_ba5813e8a9, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_ba5813e8a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_ba5813e8a9 = True
    with state._heap.frame(state, (local_t2p_l32901_252f233fc4_0, local_t2p_l32902_a038daa283_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l32902_a038daa283_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("sampleFrame")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = 0.0
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15)
                if value_16:
                    try:
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_17)
                        return value_17
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_18 = _Cell("cancelAnimationFrame")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l32902_a038daa283_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("sampleFrame")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l32903_86e49454ac_30 = _roots.bind(_Cell(value_30))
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
                    value_32 = _roots.keep(local_t2p_l32903_86e49454ac_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("cancelAnimationFrame")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_23, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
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
                    try:
                        value_38 = local_t2p_l32902_a038daa283_1.get()
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        local_t2p_l32904_681f7d32c4_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l32904_681f7d32c4_39)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_41 = "sampleFrame"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                        local_t2p_l32905_94f12736a3_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l32905_94f12736a3_42)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_44 = 0.0
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                            local_t2p_l32906_626890d49d_45 = value_45
                            _roots.scopes[-1].append(local_t2p_l32906_626890d49d_45)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l32904_681f7d32c4_39
                            value_48 = _storage._copy_722c8d56560652(value_47, False)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l32905_94f12736a3_42
                            value_51 = _storage._copy_722c8d56560652(value_50, False)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l32906_626890d49d_45
                            value_54 = _storage._copy_722c8d56560652(value_53, False)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_49, value_52, value_55, value_56)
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
                        value_58 = local_t2p_l32906_626890d49d_45
                        value_59 = _storage._copy_722c8d56560652(value_58, False)
                        _stmt_stack[-1].append(value_59)
                        value_60 = value_59
                    value_61 = _roots.keep(value_60)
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_49972ae250(state, local_t2p_l32907_96abad9dfc_0, local_t2p_l32908_bf667953a0_1, local_t2p_l32909_fb59effdcc_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_49972ae250"
    with state._heap.frame(state, (local_t2p_l32907_96abad9dfc_0, local_t2p_l32908_bf667953a0_1, local_t2p_l32909_fb59effdcc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l32907_96abad9dfc_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32908_bf667953a0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_packages_client_ui_primitives_src_client_ba5813e8a9(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_packages_client_ui_primitives_src_client_d6c6928d91 = False
def fn_packages_client_ui_primitives_src_client_d6c6928d91(state, local_t2p_l32910_058536b00c_0, local_t2p_l32911_22fe3116fd_1, local_t2p_l32912_50c84f2476_2, local_t2p_l32913_984760f28f_3, local_t2p_l32914_ed266ed54a_4, local_t2p_l32915_9467bcfed7_5, local_t2p_l32916_5c95cd2717_6, local_t2p_l32917_0912716d84_7):
    "Generated function: fn_packages_client_ui_primitives_src_client_d6c6928d91"
    global _linked_fn_packages_client_ui_primitives_src_client_d6c6928d91, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_d6c6928d91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_d6c6928d91 = True
    with state._heap.frame(state, (local_t2p_l32910_058536b00c_0, local_t2p_l32911_22fe3116fd_1, local_t2p_l32912_50c84f2476_2, local_t2p_l32913_984760f28f_3, local_t2p_l32914_ed266ed54a_4, local_t2p_l32915_9467bcfed7_5, local_t2p_l32916_5c95cd2717_6, local_t2p_l32917_0912716d84_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l32912_50c84f2476_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("undefined")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_15)
                        value_17 = not (value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l32918_4eb7342e69_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l32918_4eb7342e69_19)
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
                    value_21 = local_t2p_l32918_4eb7342e69_19
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23)
                    if value_24:
                        value_26 = local_t2p_l32917_0912716d84_7.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l32912_50c84f2476_2.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("Le")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_28, value_31, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_25 = value_35
                    else:
                        value_36 = local_t2p_l32918_4eb7342e69_19
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_25 = value_37
                    value_38 = _roots.keep(value_25)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39)
                if value_40:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_41 = local_t2p_l32911_22fe3116fd_1.get()
                                value_42 = _storage._copy_722c8d56560652(value_41, False)
                                local_t2p_l32919_6cc2debac6_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l32919_6cc2debac6_42)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_44 = "anchorFrame"
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                local_t2p_l32920_16b85d2393_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l32920_16b85d2393_45)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = _Cell("requestAnimationFrame")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(True)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_53 = local_t2p_l32913_984760f28f_3.get()
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = _roots.keep(_Vector([value_56], 1))
                                            local_t2p_l32921_19d059458b_57 = _roots.bind(_Cell(value_57))
                                        value_59 = _roots.keep(local_t2p_l32921_19d059458b_57)
                                        value_60 = value_59
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("requestAnimationFrame")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(True)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_52, value_61, value_62, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    local_t2p_l32922_b0e119b35e_64 = value_64
                                    _roots.scopes[-1].append(local_t2p_l32922_b0e119b35e_64)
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
                                    value_66 = local_t2p_l32919_6cc2debac6_42
                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l32920_16b85d2393_45
                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l32922_b0e119b35e_64
                                    value_73 = _storage._copy_722c8d56560652(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(True)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_71, value_74, value_75)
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
                                value_77 = local_t2p_l32922_b0e119b35e_64
                                value_78 = _storage._copy_722c8d56560652(value_77, False)
                                _stmt_stack[-1].append(value_78)
                                value_79 = value_78
                            value_80 = _roots.keep(value_79)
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
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_81)
                        return value_81
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                    try:
                        value_82 = local_t2p_l32911_22fe3116fd_1.get()
                        value_83 = _storage._copy_722c8d56560652(value_82, False)
                        local_t2p_l32923_3800e9c2de_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l32923_3800e9c2de_83)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_85 = "anchorFrame"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                        local_t2p_l32924_57f19398ba_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l32924_57f19398ba_86)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_88 = 0.0
                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                            local_t2p_l32925_87f6e4d3c6_89 = value_89
                            _roots.scopes[-1].append(local_t2p_l32925_87f6e4d3c6_89)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l32923_3800e9c2de_83
                            value_92 = _storage._copy_722c8d56560652(value_91, False)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l32924_57f19398ba_86
                            value_95 = _storage._copy_722c8d56560652(value_94, False)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l32925_87f6e4d3c6_89
                            value_98 = _storage._copy_722c8d56560652(value_97, False)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(True)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_93, value_96, value_99, value_100)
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
                        value_102 = local_t2p_l32925_87f6e4d3c6_89
                        value_103 = _storage._copy_722c8d56560652(value_102, False)
                        _stmt_stack[-1].append(value_103)
                        value_104 = value_103
                    value_105 = _roots.keep(value_104)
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
                    try:
                        value_106 = local_t2p_l32911_22fe3116fd_1.get()
                        value_107 = _storage._copy_722c8d56560652(value_106, False)
                        local_t2p_l32926_420b3d2749_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l32926_420b3d2749_107)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l32926_420b3d2749_107
                        value_110 = _storage._copy_722c8d56560652(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = "write"
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_114)
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l32927_0732a28339_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l32927_0732a28339_115)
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
                        value_117 = local_t2p_l32926_420b3d2749_107
                        value_118 = _storage._copy_722c8d56560652(value_117, False)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l32927_0732a28339_115
                        value_121 = _storage._copy_722c8d56560652(value_120, False)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_119, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l32928_fb47e97ee1_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l32928_fb47e97ee1_123)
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
                    value_125 = local_t2p_l32928_fb47e97ee1_123
                    value_126 = _storage._copy_722c8d56560652(value_125, False)
                    _stmt_stack[-1].append(value_126)
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = local_t2p_l32926_420b3d2749_107
                    value_129 = _storage._copy_722c8d56560652(value_128, False)
                    _stmt_stack[-1].append(value_129)
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = local_t2p_l32927_0732a28339_115
                    value_132 = _storage._copy_722c8d56560652(value_131, False)
                    _stmt_stack[-1].append(value_132)
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    with _roots.heap.scope_context:
                        try:
                            value_134 = local_t2p_l32917_0912716d84_7.get()
                            value_135 = _storage._copy_722c8d56560652(value_134, False)
                            value_136 = _Cell(value_135)
                            value_137 = _Vector([value_136], 1)
                            local_t2p_l32929_ac4b4610a4_137 = _roots.bind(_Cell(value_137))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = _roots.keep(local_t2p_l32929_ac4b4610a4_137)
                        value_140 = value_139
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_130, value_133, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = value_142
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
                        value_144 = local_t2p_l32911_22fe3116fd_1.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _storage._copy_722c8d56560652(value_144, False)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell("element")
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_146, value_147)
                        _stmt_stack[-1].append(value_148)
                        local_t2p_l32930_0f19f54d2e_148 = value_148
                        _roots.scopes[-1].append(local_t2p_l32930_0f19f54d2e_148)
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
                        value_150 = local_t2p_l32930_0f19f54d2e_148
                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = "removeAttribute"
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_152, value_155)
                        _stmt_stack[-1].append(value_156)
                        local_t2p_l32931_12bb725057_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l32931_12bb725057_156)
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
                        value_158 = local_t2p_l32930_0f19f54d2e_148
                        value_159 = _storage._copy_722c8d56560652(value_158, False)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l32931_12bb725057_156
                        value_162 = _storage._copy_722c8d56560652(value_161, False)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_160, value_163)
                        _stmt_stack[-1].append(value_164)
                        local_t2p_l32932_c2a97b9010_164 = value_164
                        _roots.scopes[-1].append(local_t2p_l32932_c2a97b9010_164)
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
                    value_166 = local_t2p_l32932_c2a97b9010_164
                    value_167 = _storage._copy_722c8d56560652(value_166, False)
                    _stmt_stack[-1].append(value_167)
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = local_t2p_l32930_0f19f54d2e_148
                    value_170 = _storage._copy_722c8d56560652(value_169, False)
                    _stmt_stack[-1].append(value_170)
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = local_t2p_l32931_12bb725057_156
                    value_173 = _storage._copy_722c8d56560652(value_172, False)
                    _stmt_stack[-1].append(value_173)
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_175 = state.global_packages_client_ui_primitives_src_client_92f15a33ff.get()
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell("RESTART_ATTRIBUTE")
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_176, value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _roots.keep(_Vector([value_179], 1))
                            local_t2p_l32933_daa6a11057_180 = _roots.bind(_Cell(value_180))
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
                        value_182 = _roots.keep(local_t2p_l32933_daa6a11057_180)
                        value_183 = value_182
                    value_184 = _Cell(value_183)
                    _stmt_stack[-1].append(value_184)
                    value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_168, value_171, value_174, value_184)
                    _stmt_stack[-1].append(value_185)
                    value_186 = value_185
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
                value_187 = local_t2p_l32912_50c84f2476_2.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _storage._copy_722c8d56560652(value_187, False)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("undefined")
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(True)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_190, value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_189, value_193)
                value_195 = value_194
                value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_195,))
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_197)
                if value_198:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_199 = local_t2p_l32911_22fe3116fd_1.get()
                                value_200 = _storage._copy_722c8d56560652(value_199, False)
                                local_t2p_l32934_ca026655bf_200 = value_200
                                _roots.scopes[-1].append(local_t2p_l32934_ca026655bf_200)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_202 = "phase"
                                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                                local_t2p_l32935_9b0af298e0_203 = value_203
                                _roots.scopes[-1].append(local_t2p_l32935_9b0af298e0_203)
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
                                            value_205 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_205)
                                            local_t2p_l32936_e08698a9aa_205 = value_205
                                            _roots.scopes[-1].append(local_t2p_l32936_e08698a9aa_205)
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
                                            value_207 = local_t2p_l32936_e08698a9aa_205
                                            value_208 = _storage._copy_722c8d56560652(value_207, False)
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = _Cell(value_208)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _Cell("kind")
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = "anchored"
                                            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _Cell(value_212)
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_209, value_210, value_213)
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
                                            value_215 = local_t2p_l32936_e08698a9aa_205
                                            value_216 = _storage._copy_722c8d56560652(value_215, False)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = _Cell("anchor")
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = local_t2p_l32917_0912716d84_7.get()
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = _storage._copy_722c8d56560652(value_219, False)
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_217, value_218, value_221)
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
                                            value_223 = local_t2p_l32936_e08698a9aa_205
                                            value_224 = _storage._copy_722c8d56560652(value_223, False)
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _Cell(value_224)
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = _Cell("acceptedFrame")
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = _Cell(value_227)
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_225, value_226, value_228)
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
                                        value_230 = local_t2p_l32936_e08698a9aa_205
                                        value_231 = _storage._copy_722c8d56560652(value_230, False)
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = value_231
                                    local_t2p_l32937_e90c1af1a3_232 = value_232
                                    _roots.scopes[-1].append(local_t2p_l32937_e90c1af1a3_232)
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
                                    value_234 = local_t2p_l32934_ca026655bf_200
                                    value_235 = _storage._copy_722c8d56560652(value_234, False)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = local_t2p_l32935_9b0af298e0_203
                                    value_238 = _storage._copy_722c8d56560652(value_237, False)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = local_t2p_l32937_e90c1af1a3_232
                                    value_241 = _storage._copy_722c8d56560652(value_240, False)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell(True)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_236, value_239, value_242, value_243)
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
                                value_245 = local_t2p_l32937_e90c1af1a3_232
                                value_246 = _storage._copy_722c8d56560652(value_245, False)
                                _stmt_stack[-1].append(value_246)
                                value_247 = value_246
                            value_248 = _roots.keep(value_247)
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_249 = local_t2p_l32911_22fe3116fd_1.get()
                                value_250 = _storage._copy_722c8d56560652(value_249, False)
                                local_t2p_l32938_0f5e99bb04_250 = value_250
                                _roots.scopes[-1].append(local_t2p_l32938_0f5e99bb04_250)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_252 = "phase"
                                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                                local_t2p_l32939_f455c9898a_253 = value_253
                                _roots.scopes[-1].append(local_t2p_l32939_f455c9898a_253)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_255 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_255)
                                            local_t2p_l32940_de9bc3a8cd_255 = value_255
                                            _roots.scopes[-1].append(local_t2p_l32940_de9bc3a8cd_255)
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
                                            value_257 = local_t2p_l32940_de9bc3a8cd_255
                                            value_258 = _storage._copy_722c8d56560652(value_257, False)
                                            _stmt_stack[-1].append(value_258)
                                            value_259 = _Cell(value_258)
                                            _stmt_stack[-1].append(value_259)
                                            value_260 = _Cell("kind")
                                            _stmt_stack[-1].append(value_260)
                                            value_261 = "measuring"
                                            value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                            _stmt_stack[-1].append(value_262)
                                            value_263 = _Cell(value_262)
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_259, value_260, value_263)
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
                                            value_265 = local_t2p_l32940_de9bc3a8cd_255
                                            value_266 = _storage._copy_722c8d56560652(value_265, False)
                                            _stmt_stack[-1].append(value_266)
                                            value_267 = _Cell(value_266)
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = _Cell("frames")
                                            _stmt_stack[-1].append(value_268)
                                            def value_269():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_270 = local_t2p_l32917_0912716d84_7.get()
                                                        value_271 = _storage._copy_722c8d56560652(value_270, False)
                                                        value_272 = _Cell(value_271)
                                                        value_273 = _Vector([value_272], 1)
                                                        local_t2p_l32941_cec0f269b6_273 = _roots.bind(_Cell(value_273))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_275 = _roots.keep(local_t2p_l32941_cec0f269b6_273)
                                                    value_276 = value_275
                                                return value_276
                                            value_277 = _roots.keep(value_269())
                                            value_278 = _Cell(value_277)
                                            _stmt_stack[-1].append(value_278)
                                            value_279 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_278)
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = _Cell(value_279)
                                            _stmt_stack[-1].append(value_280)
                                            value_281 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_267, value_268, value_280)
                                        _stmt_stack.append([])
                                        try:
                                            value_282 = local_t2p_l32940_de9bc3a8cd_255
                                            value_283 = _storage._copy_722c8d56560652(value_282, False)
                                            _stmt_stack[-1].append(value_283)
                                            value_284 = _Cell(value_283)
                                            _stmt_stack[-1].append(value_284)
                                            value_285 = _Cell("reportFrame")
                                            _stmt_stack[-1].append(value_285)
                                            value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = _Cell(value_286)
                                            _stmt_stack[-1].append(value_287)
                                            value_288 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_284, value_285, value_287)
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
                                        value_289 = local_t2p_l32940_de9bc3a8cd_255
                                        value_290 = _storage._copy_722c8d56560652(value_289, False)
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = value_290
                                    local_t2p_l32942_d6acebb3a5_291 = value_291
                                    _roots.scopes[-1].append(local_t2p_l32942_d6acebb3a5_291)
                                _stmt_stack.append([])
                                try:
                                    value_293 = local_t2p_l32938_0f5e99bb04_250
                                    value_294 = _storage._copy_722c8d56560652(value_293, False)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = local_t2p_l32939_f455c9898a_253
                                    value_297 = _storage._copy_722c8d56560652(value_296, False)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = local_t2p_l32942_d6acebb3a5_291
                                    value_300 = _storage._copy_722c8d56560652(value_299, False)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(True)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_295, value_298, value_301, value_302)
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
                                value_304 = local_t2p_l32942_d6acebb3a5_291
                                value_305 = _storage._copy_722c8d56560652(value_304, False)
                                _stmt_stack[-1].append(value_305)
                                value_306 = value_305
                            value_307 = _roots.keep(value_306)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_308 = local_t2p_l32911_22fe3116fd_1.get()
                                value_309 = _storage._copy_722c8d56560652(value_308, False)
                                local_t2p_l32943_d3803d56a3_309 = value_309
                                _roots.scopes[-1].append(local_t2p_l32943_d3803d56a3_309)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_311 = "sampleFrame"
                                value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                local_t2p_l32944_84509585e5_312 = value_312
                                _roots.scopes[-1].append(local_t2p_l32944_84509585e5_312)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_314 = _Cell("requestAnimationFrame")
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell(True)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_314, value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(value_316)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_320 = local_t2p_l32911_22fe3116fd_1.get()
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = _storage._copy_722c8d56560652(value_320, False)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = _Cell(value_321)
                                            _stmt_stack[-1].append(value_322)
                                            value_323 = _Cell("sample")
                                            _stmt_stack[-1].append(value_323)
                                            value_324 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_322, value_323)
                                            _stmt_stack[-1].append(value_324)
                                            value_325 = _Cell(value_324)
                                            _stmt_stack[-1].append(value_325)
                                            value_326 = _roots.keep(_Vector([value_325], 1))
                                            local_t2p_l32945_fd4e347216_326 = _roots.bind(_Cell(value_326))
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
                                        value_328 = _roots.keep(local_t2p_l32945_fd4e347216_326)
                                        value_329 = value_328
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell("requestAnimationFrame")
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(True)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_317, value_319, value_330, value_331, value_332)
                                    _stmt_stack[-1].append(value_333)
                                    local_t2p_l32946_f66e69881c_333 = value_333
                                    _roots.scopes[-1].append(local_t2p_l32946_f66e69881c_333)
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
                                    value_335 = local_t2p_l32943_d3803d56a3_309
                                    value_336 = _storage._copy_722c8d56560652(value_335, False)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = local_t2p_l32944_84509585e5_312
                                    value_339 = _storage._copy_722c8d56560652(value_338, False)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = local_t2p_l32946_f66e69881c_333
                                    value_342 = _storage._copy_722c8d56560652(value_341, False)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = _Cell(True)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_337, value_340, value_343, value_344)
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
                                value_346 = local_t2p_l32946_f66e69881c_333
                                value_347 = _storage._copy_722c8d56560652(value_346, False)
                                _stmt_stack[-1].append(value_347)
                                value_348 = value_347
                            value_349 = _roots.keep(value_348)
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
                value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_350)
                return value_350
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_6b7cb9e0b2 = False
def fn_packages_client_ui_primitives_src_client_6b7cb9e0b2(state, local_t2p_l32947_39d6689726_0, local_t2p_l32948_06f8b3b713_1, local_t2p_l32949_51d47cee48_2, local_t2p_l32950_919d53a9a7_3, local_t2p_l32951_a61d4292da_4, local_t2p_l32952_58873b46a4_5, local_t2p_l32953_0113f68d23_6, local_t2p_l32954_21dd98e4bf_7):
    "Generated function: fn_packages_client_ui_primitives_src_client_6b7cb9e0b2"
    global _linked_fn_packages_client_ui_primitives_src_client_6b7cb9e0b2, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_6b7cb9e0b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_6b7cb9e0b2 = True
    with state._heap.frame(state, (local_t2p_l32947_39d6689726_0, local_t2p_l32948_06f8b3b713_1, local_t2p_l32949_51d47cee48_2, local_t2p_l32950_919d53a9a7_3, local_t2p_l32951_a61d4292da_4, local_t2p_l32952_58873b46a4_5, local_t2p_l32953_0113f68d23_6, local_t2p_l32954_21dd98e4bf_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l32947_39d6689726_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l32948_06f8b3b713_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l32949_51d47cee48_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32950_919d53a9a7_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l32954_21dd98e4bf_7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l32951_a61d4292da_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l32952_58873b46a4_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l32954_21dd98e4bf_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(0.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_packages_client_ui_primitives_src_client_d6c6928d91(state, value_10, value_13, value_16, value_18, value_20, value_23, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_packages_client_ui_primitives_src_client_92a944dd71 = False
def fn_packages_client_ui_primitives_src_client_92a944dd71(state, local_t2p_l32955_bedec45fa7_0, local_t2p_l32956_5019a03f8b_1, local_t2p_l32957_217e6f4654_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_92a944dd71"
    global _linked_fn_packages_client_ui_primitives_src_client_92a944dd71, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_92a944dd71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_92a944dd71 = True
    with state._heap.frame(state, (local_t2p_l32955_bedec45fa7_0, local_t2p_l32956_5019a03f8b_1, local_t2p_l32957_217e6f4654_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("settle")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l32958_9cdfcc89e4_6 = value_6
                _roots.scopes[-1].append(local_t2p_l32958_9cdfcc89e4_6)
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
                value_8 = local_t2p_l32958_9cdfcc89e4_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("settle")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l32955_bedec45fa7_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32956_5019a03f8b_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l32957_217e6f4654_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l32958_9cdfcc89e4_6
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_packages_client_ui_primitives_src_client_6b7cb9e0b2(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        return value_25(value_27, value_30, value_33, value_35)
                    return _Function(fn_packages_client_ui_primitives_src_client_6b7cb9e0b2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_6b7cb9e0b2), (state, capture0, capture1, capture2, capture3,))
                value_36 = _roots.keep(value_25(value_16, value_19, value_22, value_24))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_10, value_11, value_12, value_13, value_14, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_39)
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
                    try:
                        value_41 = local_t2p_l32956_5019a03f8b_1.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        local_t2p_l32959_7e4cdf7f6c_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l32959_7e4cdf7f6c_42)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_44 = "anchorFrame"
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        local_t2p_l32960_627317b0cc_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l32960_627317b0cc_45)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = _Cell("requestAnimationFrame")
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(True)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l32958_9cdfcc89e4_6
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _roots.keep(_Vector([value_56], 1))
                                    local_t2p_l32961_2aa14654b3_57 = _roots.bind(_Cell(value_57))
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
                                value_59 = _roots.keep(local_t2p_l32961_2aa14654b3_57)
                                value_60 = value_59
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell("requestAnimationFrame")
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_52, value_61, value_62, value_63)
                            _stmt_stack[-1].append(value_64)
                            local_t2p_l32962_0120489954_64 = value_64
                            _roots.scopes[-1].append(local_t2p_l32962_0120489954_64)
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
                            value_66 = local_t2p_l32959_7e4cdf7f6c_42
                            value_67 = _storage._copy_722c8d56560652(value_66, False)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l32960_627317b0cc_45
                            value_70 = _storage._copy_722c8d56560652(value_69, False)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l32962_0120489954_64
                            value_73 = _storage._copy_722c8d56560652(value_72, False)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_71, value_74, value_75)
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
                        value_77 = local_t2p_l32962_0120489954_64
                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                        _stmt_stack[-1].append(value_78)
                        value_79 = value_78
                    value_80 = _roots.keep(value_79)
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
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_81)
                return value_81
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_9f3e5587e2 = False
def fn_packages_client_ui_primitives_src_client_9f3e5587e2(state, local_t2p_l32963_b5125ab158_0, local_t2p_l32964_39518badb8_1, local_t2p_l32965_1f5861ae4b_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_9f3e5587e2"
    global _linked_fn_packages_client_ui_primitives_src_client_9f3e5587e2, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_9f3e5587e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_9f3e5587e2 = True
    with state._heap.frame(state, (local_t2p_l32963_b5125ab158_0, local_t2p_l32964_39518badb8_1, local_t2p_l32965_1f5861ae4b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l32963_b5125ab158_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32964_39518badb8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l32965_1f5861ae4b_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_packages_client_ui_primitives_src_client_92a944dd71(state, value_5, value_8, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_packages_client_ui_primitives_src_client_e814627802 = False
def fn_packages_client_ui_primitives_src_client_e814627802(state, local_t2p_l32966_565ac40a59_0, local_t2p_l32967_bb547e9ebb_1, local_t2p_l32968_dd3b91198c_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_e814627802"
    global _linked_fn_packages_client_ui_primitives_src_client_e814627802, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_e814627802:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_e814627802 = True
    with state._heap.frame(state, (local_t2p_l32966_565ac40a59_0, local_t2p_l32967_bb547e9ebb_1, local_t2p_l32968_dd3b91198c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l32967_bb547e9ebb_1.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        local_t2p_l32969_6dce75b713_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l32969_6dce75b713_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_7 = "interrupted"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l32970_7187423cb6_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l32970_7187423cb6_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_10 = False
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                            local_t2p_l32971_d1950eb7ab_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l32971_d1950eb7ab_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l32969_6dce75b713_5
                            value_14 = _storage._copy_722c8d56560652(value_13, False)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l32970_7187423cb6_8
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l32971_d1950eb7ab_11
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_15, value_18, value_21, value_22)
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
                        value_24 = local_t2p_l32971_d1950eb7ab_11
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = value_25
                    value_27 = _roots.keep(value_26)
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
                    try:
                        value_28 = local_t2p_l32967_bb547e9ebb_1.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        local_t2p_l32972_ff15015e12_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l32972_ff15015e12_29)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l32972_ff15015e12_29
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "stopSampling"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l32973_c12ecaacb1_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l32973_c12ecaacb1_37)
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
                        value_39 = local_t2p_l32972_ff15015e12_29
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l32973_c12ecaacb1_37
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l32974_edde77a063_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l32974_edde77a063_45)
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
                    value_47 = local_t2p_l32974_edde77a063_45
                    value_48 = _storage._copy_722c8d56560652(value_47, False)
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l32972_ff15015e12_29
                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                    _stmt_stack[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l32973_c12ecaacb1_37
                    value_54 = _storage._copy_722c8d56560652(value_53, False)
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l32975_e1909661ca_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l32975_e1909661ca_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_52, value_55, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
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
                    try:
                        value_63 = local_t2p_l32967_bb547e9ebb_1.get()
                        value_64 = _storage._copy_722c8d56560652(value_63, False)
                        local_t2p_l32976_c63fe9266a_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l32976_c63fe9266a_64)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_66 = "phase"
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                        local_t2p_l32977_e840173361_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l32977_e840173361_67)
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
                                    value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l32978_3b66ed40ed_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l32978_3b66ed40ed_69)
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
                                    value_71 = local_t2p_l32978_3b66ed40ed_69
                                    value_72 = _storage._copy_722c8d56560652(value_71, False)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell("kind")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = "suspended"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, value_74, value_77)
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
                                value_79 = local_t2p_l32978_3b66ed40ed_69
                                value_80 = _storage._copy_722c8d56560652(value_79, False)
                                _stmt_stack[-1].append(value_80)
                                value_81 = value_80
                            local_t2p_l32979_5b8e8bca25_81 = value_81
                            _roots.scopes[-1].append(local_t2p_l32979_5b8e8bca25_81)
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
                            value_83 = local_t2p_l32976_c63fe9266a_64
                            value_84 = _storage._copy_722c8d56560652(value_83, False)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l32977_e840173361_67
                            value_87 = _storage._copy_722c8d56560652(value_86, False)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l32979_5b8e8bca25_81
                            value_90 = _storage._copy_722c8d56560652(value_89, False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(True)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_85, value_88, value_91, value_92)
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
                        value_94 = local_t2p_l32979_5b8e8bca25_81
                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = value_95
                    value_97 = _roots.keep(value_96)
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
                        value_98 = local_t2p_l32967_bb547e9ebb_1.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _storage._copy_722c8d56560652(value_98, False)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("element")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l32980_8e9cc44f8b_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l32980_8e9cc44f8b_102)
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
                        value_104 = local_t2p_l32980_8e9cc44f8b_102
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = "setAttribute"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_106, value_109)
                        _stmt_stack[-1].append(value_110)
                        local_t2p_l32981_c557f3e2c0_110 = value_110
                        _roots.scopes[-1].append(local_t2p_l32981_c557f3e2c0_110)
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
                        value_112 = local_t2p_l32980_8e9cc44f8b_102
                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l32981_c557f3e2c0_110
                        value_116 = _storage._copy_722c8d56560652(value_115, False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_117)
                        _stmt_stack[-1].append(value_118)
                        local_t2p_l32982_b5883b5bf1_118 = value_118
                        _roots.scopes[-1].append(local_t2p_l32982_b5883b5bf1_118)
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
                    value_120 = local_t2p_l32982_b5883b5bf1_118
                    value_121 = _storage._copy_722c8d56560652(value_120, False)
                    _stmt_stack[-1].append(value_121)
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l32980_8e9cc44f8b_102
                    value_124 = _storage._copy_722c8d56560652(value_123, False)
                    _stmt_stack[-1].append(value_124)
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l32981_c557f3e2c0_110
                    value_127 = _storage._copy_722c8d56560652(value_126, False)
                    _stmt_stack[-1].append(value_127)
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_129 = state.global_packages_client_ui_primitives_src_client_92f15a33ff.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell("RESTART_ATTRIBUTE")
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_130, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = ""
                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _roots.keep(_Vector([value_133, value_136], 2))
                            local_t2p_l32983_b02ae066d9_137 = _roots.bind(_Cell(value_137))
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
                        value_139 = _roots.keep(local_t2p_l32983_b02ae066d9_137)
                        value_140 = value_139
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_122, value_125, value_128, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = value_142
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
                    try:
                        value_144 = local_t2p_l32967_bb547e9ebb_1.get()
                        value_145 = _storage._copy_722c8d56560652(value_144, False)
                        local_t2p_l32984_a920a05182_145 = value_145
                        _roots.scopes[-1].append(local_t2p_l32984_a920a05182_145)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_147 = local_t2p_l32984_a920a05182_145
                        value_148 = _storage._copy_722c8d56560652(value_147, False)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = "restoreOnFrame"
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_149, value_152)
                        _stmt_stack[-1].append(value_153)
                        local_t2p_l32985_c8c2a44e01_153 = value_153
                        _roots.scopes[-1].append(local_t2p_l32985_c8c2a44e01_153)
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
                        value_155 = local_t2p_l32984_a920a05182_145
                        value_156 = _storage._copy_722c8d56560652(value_155, False)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l32985_c8c2a44e01_153
                        value_159 = _storage._copy_722c8d56560652(value_158, False)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_157, value_160)
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l32986_0bfa56bc0e_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l32986_0bfa56bc0e_161)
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
                    value_163 = local_t2p_l32986_0bfa56bc0e_161
                    value_164 = _storage._copy_722c8d56560652(value_163, False)
                    _stmt_stack[-1].append(value_164)
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l32984_a920a05182_145
                    value_167 = _storage._copy_722c8d56560652(value_166, False)
                    _stmt_stack[-1].append(value_167)
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = local_t2p_l32985_c8c2a44e01_153
                    value_170 = _storage._copy_722c8d56560652(value_169, False)
                    _stmt_stack[-1].append(value_170)
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    with _roots.heap.scope_context:
                        try:
                            value_172 = local_t2p_l32968_dd3b91198c_2.get()
                            value_173 = _storage._copy_722c8d56560652(value_172, False)
                            value_174 = _Cell(value_173)
                            value_175 = _Vector([value_174], 1)
                            local_t2p_l32987_b019efa382_175 = _roots.bind(_Cell(value_175))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_177 = _roots.keep(local_t2p_l32987_b019efa382_175)
                        value_178 = value_177
                    value_179 = _Cell(value_178)
                    _stmt_stack[-1].append(value_179)
                    value_180 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_165, value_168, value_171, value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = value_180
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
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_182)
                return value_182
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_732807d012 = False
def fn_packages_client_ui_primitives_src_client_732807d012(state, local_t2p_l32988_09e1e0389b_0, local_t2p_l32989_b652162cf6_1, local_t2p_l32990_c01fdf8660_2):
    "Generated function: fn_packages_client_ui_primitives_src_client_732807d012"
    global _linked_fn_packages_client_ui_primitives_src_client_732807d012, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_732807d012:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_732807d012 = True
    with state._heap.frame(state, (local_t2p_l32988_09e1e0389b_0, local_t2p_l32989_b652162cf6_1, local_t2p_l32990_c01fdf8660_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l32988_09e1e0389b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32989_b652162cf6_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l32990_c01fdf8660_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_packages_client_ui_primitives_src_client_e814627802(state, value_5, value_8, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_packages_client_ui_primitives_src_client_c31aead9b2 = False
def fn_packages_client_ui_primitives_src_client_c31aead9b2(state, local_t2p_l32991_d8fc75826d_0, local_t2p_l32992_bed9d17816_1, local_t2p_l32993_2880b9d091_2, local_t2p_l32994_8f98e58c27_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_c31aead9b2"
    global _linked_fn_packages_client_ui_primitives_src_client_c31aead9b2, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_c31aead9b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_c31aead9b2 = True
    with state._heap.frame(state, (local_t2p_l32991_d8fc75826d_0, local_t2p_l32992_bed9d17816_1, local_t2p_l32993_2880b9d091_2, local_t2p_l32994_8f98e58c27_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32992_bed9d17816_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32994_8f98e58c27_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32991_d8fc75826d_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32994_8f98e58c27_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l32994_8f98e58c27_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_packages_client_ui_primitives_src_client_77b26f17d6(state, value_7, value_9, value_12, value_17, value_22)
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

_linked_fn_packages_client_ui_primitives_src_client_137da4cd7a = False
def fn_packages_client_ui_primitives_src_client_137da4cd7a(state, local_t2p_l32995_e5d32a22b5_0, local_t2p_l32996_9b9e4b2075_1, local_t2p_l32997_2308653496_2, local_t2p_l32998_064f787b0c_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_137da4cd7a"
    global _linked_fn_packages_client_ui_primitives_src_client_137da4cd7a, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_137da4cd7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_137da4cd7a = True
    with state._heap.frame(state, (local_t2p_l32995_e5d32a22b5_0, local_t2p_l32996_9b9e4b2075_1, local_t2p_l32997_2308653496_2, local_t2p_l32998_064f787b0c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32996_9b9e4b2075_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32998_064f787b0c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32995_e5d32a22b5_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32998_064f787b0c_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_b626dc437f(state, value_7, value_9, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_packages_client_ui_primitives_src_client_97cf03c444 = False
def fn_packages_client_ui_primitives_src_client_97cf03c444(state, local_t2p_l32999_5b02cc95cd_0, local_t2p_l33000_3f9bc5c6e5_1, local_t2p_l33001_e87d98daf9_2, local_t2p_l33002_d5e028b0ef_3, local_t2p_l33003_186fbbbdf3_4, local_t2p_l33004_95e1e3e64e_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_97cf03c444"
    global _linked_fn_packages_client_ui_primitives_src_client_97cf03c444, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_97cf03c444:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_97cf03c444 = True
    with state._heap.frame(state, (local_t2p_l32999_5b02cc95cd_0, local_t2p_l33000_3f9bc5c6e5_1, local_t2p_l33001_e87d98daf9_2, local_t2p_l33002_d5e028b0ef_3, local_t2p_l33003_186fbbbdf3_4, local_t2p_l33004_95e1e3e64e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("frames")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l33005_b451695d8d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l33005_b451695d8d_9)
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
                value_11 = _Cell("reportFrame")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l33006_9e213b2f5e_13 = value_13
                _roots.scopes[-1].append(local_t2p_l33006_9e213b2f5e_13)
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
                value_15 = _Cell("samples")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l33007_4331d9b67d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l33007_4331d9b67d_17)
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
                    try:
                        value_19 = local_t2p_l33000_3f9bc5c6e5_1.get()
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        local_t2p_l33008_5d07a991a9_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l33008_5d07a991a9_20)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_22 = "sampleFrame"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        local_t2p_l33009_a59af2469e_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l33009_a59af2469e_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_25 = 0.0
                            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                            local_t2p_l33010_278f0305d8_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l33010_278f0305d8_26)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l33008_5d07a991a9_20
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l33009_a59af2469e_23
                            value_32 = _storage._copy_722c8d56560652(value_31, False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l33010_278f0305d8_26
                            value_35 = _storage._copy_722c8d56560652(value_34, False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_30, value_33, value_36, value_37)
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
                        value_39 = local_t2p_l33010_278f0305d8_26
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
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
                value_43 = local_t2p_l33000_3f9bc5c6e5_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("phase")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("kind")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = "measuring"
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_51, value_54)
                value_56 = not (value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59)
                if value_60:
                    try:
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_61)
                        return value_61
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_62 = local_t2p_l33005_b451695d8d_9
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    try:
                        value_64 = _Vector([], 0)
                        local_t2p_l33011_d166312325_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = _roots.keep(local_t2p_l33011_d166312325_64)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l33000_3f9bc5c6e5_1.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("phase")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("frames")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_67, value_76)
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
                        value_78 = local_t2p_l33011_d166312325_64.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l33004_95e1e3e64e_5.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _storage._copy_722c8d56560652(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = value_78.capacity
                        try:
                            value_78.cells.append(_Cell(value_80))
                            value_82 = len(value_78.cells)
                            value_78.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                            if value_78.capacity != value_81:
                                value_78.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                    value_83 = _roots.keep(local_t2p_l33011_d166312325_64)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_87)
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
                value_89 = local_t2p_l33000_3f9bc5c6e5_1.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _storage._copy_722c8d56560652(value_89, False)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("phase")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_94)
                _stmt_stack[-1].append(value_95)
                local_t2p_l33012_f574cf3f6a_95 = value_95
                _roots.scopes[-1].append(local_t2p_l33012_f574cf3f6a_95)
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
                value_97 = local_t2p_l33006_9e213b2f5e_13
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l33012_f574cf3f6a_95
                value_100 = _storage._copy_722c8d56560652(value_99, False)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("reportFrame")
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_104)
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
                        value_106 = local_t2p_l33006_9e213b2f5e_13
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_109, value_111)
                        value_113 = not (value_112)
                        value_114 = value_113
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l33013_290cef7bdc_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l33013_290cef7bdc_115)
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
                    value_117 = local_t2p_l33013_290cef7bdc_115
                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                    _stmt_stack[-1].append(value_118)
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_119)
                    if value_120:
                        value_122 = _Cell("packages_client_ui_primitives_src_client_ongoingLoaderClock_ts:1640")
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("reportedOnLateFrame")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(2.0)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("")
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(True)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(True)
                        _stmt_stack[-1].append(value_127)
                        def value_128():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_packages_client_ui_primitives_src_client_c31aead9b2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_128()
                            return _Function(fn_packages_client_ui_primitives_src_client_c31aead9b2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_c31aead9b2), (state, ))
                        value_129 = _roots.keep(value_128())
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_122, value_123, value_124, value_125, value_126, value_127, value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_135 = local_t2p_l33005_b451695d8d_9
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l33006_9e213b2f5e_13
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _roots.keep(_Vector([value_138, value_142], 2))
                                local_t2p_l33014_8e84922393_143 = _roots.bind(_Cell(value_143))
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
                            value_145 = _roots.keep(local_t2p_l33014_8e84922393_143)
                            value_146 = value_145
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("reportedOnLateFrame")
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(True)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_132, value_134, value_147, value_148, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_121 = value_150
                    else:
                        value_151 = local_t2p_l33013_290cef7bdc_115
                        value_152 = _storage._copy_722c8d56560652(value_151, False)
                        _stmt_stack[-1].append(value_152)
                        value_121 = value_152
                    value_153 = _roots.keep(value_121)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_154)
                if value_155:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_156 = local_t2p_l33000_3f9bc5c6e5_1.get()
                                value_157 = _storage._copy_722c8d56560652(value_156, False)
                                local_t2p_l33015_e4f0a09956_157 = value_157
                                _roots.scopes[-1].append(local_t2p_l33015_e4f0a09956_157)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l33015_e4f0a09956_157
                                value_160 = _storage._copy_722c8d56560652(value_159, False)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = "restart"
                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_161, value_164)
                                _stmt_stack[-1].append(value_165)
                                local_t2p_l33016_1cce0b9e68_165 = value_165
                                _roots.scopes[-1].append(local_t2p_l33016_1cce0b9e68_165)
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
                                value_167 = local_t2p_l33015_e4f0a09956_157
                                value_168 = _storage._copy_722c8d56560652(value_167, False)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = local_t2p_l33016_1cce0b9e68_165
                                value_171 = _storage._copy_722c8d56560652(value_170, False)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_172)
                                _stmt_stack[-1].append(value_173)
                                local_t2p_l33017_cffb03d704_173 = value_173
                                _roots.scopes[-1].append(local_t2p_l33017_cffb03d704_173)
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
                            value_175 = local_t2p_l33017_cffb03d704_173
                            value_176 = _storage._copy_722c8d56560652(value_175, False)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l33015_e4f0a09956_157
                            value_179 = _storage._copy_722c8d56560652(value_178, False)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l33016_1cce0b9e68_165
                            value_182 = _storage._copy_722c8d56560652(value_181, False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_184 = local_t2p_l33006_9e213b2f5e_13
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _roots.keep(_Vector([value_187], 1))
                                    local_t2p_l33018_adfe8b5ff0_188 = _roots.bind(_Cell(value_188))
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
                                value_190 = _roots.keep(local_t2p_l33018_adfe8b5ff0_188)
                                value_191 = value_190
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_177, value_180, value_183, value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = value_193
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
                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_195)
                        return value_195
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_196 = local_t2p_l33005_b451695d8d_9
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("length")
                _stmt_stack[-1].append(value_200)
                value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_199, value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = state.global_packages_client_ui_primitives_src_client_44e70e70eb.get()
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("CADENCE_SAMPLES")
                _stmt_stack[-1].append(value_205)
                value_206 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_204, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("Lt")
                _stmt_stack[-1].append(value_208)
                value_209 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_202, value_207, value_208)
                value_210 = value_209
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_210,))
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_212)
                if value_213:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_214 = local_t2p_l33000_3f9bc5c6e5_1.get()
                                value_215 = _storage._copy_722c8d56560652(value_214, False)
                                local_t2p_l33019_558aad0d39_215 = value_215
                                _roots.scopes[-1].append(local_t2p_l33019_558aad0d39_215)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_217 = "phase"
                                value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                                local_t2p_l33020_f0764c87de_218 = value_218
                                _roots.scopes[-1].append(local_t2p_l33020_f0764c87de_218)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_220 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_220)
                                            local_t2p_l33021_5bbc210646_220 = value_220
                                            _roots.scopes[-1].append(local_t2p_l33021_5bbc210646_220)
                                        with _roots.heap.statement_context:
                                            value_222 = local_t2p_l33021_5bbc210646_220
                                            value_223 = _storage._copy_722c8d56560652(value_222, False)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _Cell(value_223)
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _Cell("kind")
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = "measuring"
                                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = _Cell(value_227)
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, value_225, value_228)
                                        with _roots.heap.statement_context:
                                            value_230 = local_t2p_l33021_5bbc210646_220
                                            value_231 = _storage._copy_722c8d56560652(value_230, False)
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _Cell(value_231)
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = _Cell("frames")
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = local_t2p_l33005_b451695d8d_9
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_232, value_233, value_237)
                                        with _roots.heap.statement_context:
                                            value_239 = local_t2p_l33021_5bbc210646_220
                                            value_240 = _storage._copy_722c8d56560652(value_239, False)
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = _Cell(value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _Cell("reportFrame")
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = local_t2p_l33006_9e213b2f5e_13
                                            value_244 = _Cell(value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = _Cell(value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_241, value_242, value_246)
                                        value_248 = local_t2p_l33021_5bbc210646_220
                                        value_249 = _storage._copy_722c8d56560652(value_248, False)
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = value_249
                                    local_t2p_l33022_052cfc3fef_250 = value_250
                                    _roots.scopes[-1].append(local_t2p_l33022_052cfc3fef_250)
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
                                    value_252 = local_t2p_l33019_558aad0d39_215
                                    value_253 = _storage._copy_722c8d56560652(value_252, False)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = local_t2p_l33020_f0764c87de_218
                                    value_256 = _storage._copy_722c8d56560652(value_255, False)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = local_t2p_l33022_052cfc3fef_250
                                    value_259 = _storage._copy_722c8d56560652(value_258, False)
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = _Cell(True)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_254, value_257, value_260, value_261)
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
                                value_263 = local_t2p_l33022_052cfc3fef_250
                                value_264 = _storage._copy_722c8d56560652(value_263, False)
                                _stmt_stack[-1].append(value_264)
                                value_265 = value_264
                            value_266 = _roots.keep(value_265)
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
                            try:
                                value_267 = local_t2p_l33000_3f9bc5c6e5_1.get()
                                value_268 = _storage._copy_722c8d56560652(value_267, False)
                                local_t2p_l33023_c854dafa88_268 = value_268
                                _roots.scopes[-1].append(local_t2p_l33023_c854dafa88_268)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_270 = "sampleFrame"
                                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                                local_t2p_l33024_0b7dcea78d_271 = value_271
                                _roots.scopes[-1].append(local_t2p_l33024_0b7dcea78d_271)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_273 = _Cell("requestAnimationFrame")
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(True)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_273, value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = _Cell(value_275)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell(value_277)
                                    _stmt_stack[-1].append(value_278)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_279 = local_t2p_l33000_3f9bc5c6e5_1.get()
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = _storage._copy_722c8d56560652(value_279, False)
                                            _stmt_stack[-1].append(value_280)
                                            value_281 = _Cell(value_280)
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = _Cell("sample")
                                            _stmt_stack[-1].append(value_282)
                                            value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_281, value_282)
                                            _stmt_stack[-1].append(value_283)
                                            value_284 = _Cell(value_283)
                                            _stmt_stack[-1].append(value_284)
                                            value_285 = _roots.keep(_Vector([value_284], 1))
                                            local_t2p_l33025_e1c1e198f1_285 = _roots.bind(_Cell(value_285))
                                        value_287 = _roots.keep(local_t2p_l33025_e1c1e198f1_285)
                                        value_288 = value_287
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell("requestAnimationFrame")
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _Cell(True)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_276, value_278, value_289, value_290, value_291)
                                    _stmt_stack[-1].append(value_292)
                                    local_t2p_l33026_dd9356b0b7_292 = value_292
                                    _roots.scopes[-1].append(local_t2p_l33026_dd9356b0b7_292)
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
                                    value_294 = local_t2p_l33023_c854dafa88_268
                                    value_295 = _storage._copy_722c8d56560652(value_294, False)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = _Cell(value_295)
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = local_t2p_l33024_0b7dcea78d_271
                                    value_298 = _storage._copy_722c8d56560652(value_297, False)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell(value_298)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = local_t2p_l33026_dd9356b0b7_292
                                    value_301 = _storage._copy_722c8d56560652(value_300, False)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(True)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_296, value_299, value_302, value_303)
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
                                value_305 = local_t2p_l33026_dd9356b0b7_292
                                value_306 = _storage._copy_722c8d56560652(value_305, False)
                                _stmt_stack[-1].append(value_306)
                                value_307 = value_306
                            value_308 = _roots.keep(value_307)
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
                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_309)
                        return value_309
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_310 = local_t2p_l33006_9e213b2f5e_13
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_313, value_315)
                value_317 = value_316
                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_319)
                if value_320:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_321 = local_t2p_l33000_3f9bc5c6e5_1.get()
                                value_322 = _storage._copy_722c8d56560652(value_321, False)
                                local_t2p_l33027_7b62ea1bab_322 = value_322
                                _roots.scopes[-1].append(local_t2p_l33027_7b62ea1bab_322)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_324 = "phase"
                                value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                local_t2p_l33028_3bbf69aa20_325 = value_325
                                _roots.scopes[-1].append(local_t2p_l33028_3bbf69aa20_325)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_327 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_327)
                                            local_t2p_l33029_4514be2fdc_327 = value_327
                                            _roots.scopes[-1].append(local_t2p_l33029_4514be2fdc_327)
                                        with _roots.heap.statement_context:
                                            value_329 = local_t2p_l33029_4514be2fdc_327
                                            value_330 = _storage._copy_722c8d56560652(value_329, False)
                                            _stmt_stack[-1].append(value_330)
                                            value_331 = _Cell(value_330)
                                            _stmt_stack[-1].append(value_331)
                                            value_332 = _Cell("kind")
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = "expired"
                                            value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                                            _stmt_stack[-1].append(value_334)
                                            value_335 = _Cell(value_334)
                                            _stmt_stack[-1].append(value_335)
                                            value_336 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_331, value_332, value_335)
                                        value_337 = local_t2p_l33029_4514be2fdc_327
                                        value_338 = _storage._copy_722c8d56560652(value_337, False)
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = value_338
                                    local_t2p_l33030_c3e08e7196_339 = value_339
                                    _roots.scopes[-1].append(local_t2p_l33030_c3e08e7196_339)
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
                                    value_341 = local_t2p_l33027_7b62ea1bab_322
                                    value_342 = _storage._copy_722c8d56560652(value_341, False)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = local_t2p_l33028_3bbf69aa20_325
                                    value_345 = _storage._copy_722c8d56560652(value_344, False)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = _Cell(value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = local_t2p_l33030_c3e08e7196_339
                                    value_348 = _storage._copy_722c8d56560652(value_347, False)
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _Cell(True)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_343, value_346, value_349, value_350)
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
                                value_352 = local_t2p_l33030_c3e08e7196_339
                                value_353 = _storage._copy_722c8d56560652(value_352, False)
                                _stmt_stack[-1].append(value_353)
                                value_354 = value_353
                            value_355 = _roots.keep(value_354)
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
                        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_356)
                        return value_356
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_357 = local_t2p_l33007_4331d9b67d_17
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = local_t2p_l33005_b451695d8d_9
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_358, value_362)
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
                value_364 = _Cell("packages_client_ui_primitives_src_client_ongoingLoaderClock_ts:1929")
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell("startedOnFirstFrame")
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(1.0)
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell("")
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(True)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(True)
                _stmt_stack[-1].append(value_369)
                def value_370():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_ui_primitives_src_client_137da4cd7a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_370()
                    return _Function(fn_packages_client_ui_primitives_src_client_137da4cd7a, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_137da4cd7a), (state, ))
                value_371 = _roots.keep(value_370())
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_364, value_365, value_366, value_367, value_368, value_369, value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_377 = local_t2p_l33007_4331d9b67d_17
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = _roots.keep(_Vector([value_380], 1))
                        local_t2p_l33031_1c0aeac68a_381 = _roots.bind(_Cell(value_381))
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
                    value_383 = _roots.keep(local_t2p_l33031_1c0aeac68a_381)
                    value_384 = value_383
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell("startedOnFirstFrame")
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(True)
                _stmt_stack[-1].append(value_387)
                value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_374, value_376, value_385, value_386, value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_389)
                if value_390:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_391 = local_t2p_l33000_3f9bc5c6e5_1.get()
                                value_392 = _storage._copy_722c8d56560652(value_391, False)
                                local_t2p_l33032_df005a247d_392 = value_392
                                _roots.scopes[-1].append(local_t2p_l33032_df005a247d_392)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_394 = "phase"
                                value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                                local_t2p_l33033_50d390d6f8_395 = value_395
                                _roots.scopes[-1].append(local_t2p_l33033_50d390d6f8_395)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_397 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_397)
                                            local_t2p_l33034_d0a9314a42_397 = value_397
                                            _roots.scopes[-1].append(local_t2p_l33034_d0a9314a42_397)
                                        with _roots.heap.statement_context:
                                            value_399 = local_t2p_l33034_d0a9314a42_397
                                            value_400 = _storage._copy_722c8d56560652(value_399, False)
                                            _stmt_stack[-1].append(value_400)
                                            value_401 = _Cell(value_400)
                                            _stmt_stack[-1].append(value_401)
                                            value_402 = _Cell("kind")
                                            _stmt_stack[-1].append(value_402)
                                            value_403 = "anchored"
                                            value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_403,))
                                            _stmt_stack[-1].append(value_404)
                                            value_405 = _Cell(value_404)
                                            _stmt_stack[-1].append(value_405)
                                            value_406 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_401, value_402, value_405)
                                        with _roots.heap.statement_context:
                                            value_407 = local_t2p_l33034_d0a9314a42_397
                                            value_408 = _storage._copy_722c8d56560652(value_407, False)
                                            _stmt_stack[-1].append(value_408)
                                            value_409 = _Cell(value_408)
                                            _stmt_stack[-1].append(value_409)
                                            value_410 = _Cell("anchor")
                                            _stmt_stack[-1].append(value_410)
                                            value_411 = local_t2p_l33007_4331d9b67d_17
                                            value_412 = _Cell(value_411)
                                            _stmt_stack[-1].append(value_412)
                                            value_413 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_412)
                                            _stmt_stack[-1].append(value_413)
                                            value_414 = _Cell(value_413)
                                            _stmt_stack[-1].append(value_414)
                                            value_415 = 0.0
                                            value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_415,))
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = _Cell(value_416)
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_414, value_417)
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = _Cell(value_418)
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_409, value_410, value_419)
                                        with _roots.heap.statement_context:
                                            value_421 = local_t2p_l33034_d0a9314a42_397
                                            value_422 = _storage._copy_722c8d56560652(value_421, False)
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = _Cell(value_422)
                                            _stmt_stack[-1].append(value_423)
                                            value_424 = _Cell("acceptedFrame")
                                            _stmt_stack[-1].append(value_424)
                                            value_425 = local_t2p_l33006_9e213b2f5e_13
                                            value_426 = _Cell(value_425)
                                            _stmt_stack[-1].append(value_426)
                                            value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426)
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = _Cell(value_427)
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_423, value_424, value_428)
                                        value_430 = local_t2p_l33034_d0a9314a42_397
                                        value_431 = _storage._copy_722c8d56560652(value_430, False)
                                        _stmt_stack[-1].append(value_431)
                                        value_432 = value_431
                                    local_t2p_l33035_bc98fb20fa_432 = value_432
                                    _roots.scopes[-1].append(local_t2p_l33035_bc98fb20fa_432)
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
                                    value_434 = local_t2p_l33032_df005a247d_392
                                    value_435 = _storage._copy_722c8d56560652(value_434, False)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = _Cell(value_435)
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = local_t2p_l33033_50d390d6f8_395
                                    value_438 = _storage._copy_722c8d56560652(value_437, False)
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = _Cell(value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = local_t2p_l33035_bc98fb20fa_432
                                    value_441 = _storage._copy_722c8d56560652(value_440, False)
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = _Cell(True)
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_436, value_439, value_442, value_443)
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
                                value_445 = local_t2p_l33035_bc98fb20fa_432
                                value_446 = _storage._copy_722c8d56560652(value_445, False)
                                _stmt_stack[-1].append(value_446)
                                value_447 = value_446
                            value_448 = _roots.keep(value_447)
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
                        with _roots.heap.scope_context:
                            try:
                                value_449 = local_t2p_l33000_3f9bc5c6e5_1.get()
                                value_450 = _storage._copy_722c8d56560652(value_449, False)
                                local_t2p_l33036_11ee0655ee_450 = value_450
                                _roots.scopes[-1].append(local_t2p_l33036_11ee0655ee_450)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_452 = local_t2p_l33036_11ee0655ee_450
                                value_453 = _storage._copy_722c8d56560652(value_452, False)
                                _stmt_stack[-1].append(value_453)
                                value_454 = _Cell(value_453)
                                _stmt_stack[-1].append(value_454)
                                value_455 = "restart"
                                value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_455,))
                                _stmt_stack[-1].append(value_456)
                                value_457 = _Cell(value_456)
                                _stmt_stack[-1].append(value_457)
                                value_458 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_454, value_457)
                                _stmt_stack[-1].append(value_458)
                                local_t2p_l33037_8f6ae17329_458 = value_458
                                _roots.scopes[-1].append(local_t2p_l33037_8f6ae17329_458)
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
                                value_460 = local_t2p_l33036_11ee0655ee_450
                                value_461 = _storage._copy_722c8d56560652(value_460, False)
                                _stmt_stack[-1].append(value_461)
                                value_462 = _Cell(value_461)
                                _stmt_stack[-1].append(value_462)
                                value_463 = local_t2p_l33037_8f6ae17329_458
                                value_464 = _storage._copy_722c8d56560652(value_463, False)
                                _stmt_stack[-1].append(value_464)
                                value_465 = _Cell(value_464)
                                _stmt_stack[-1].append(value_465)
                                value_466 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_462, value_465)
                                _stmt_stack[-1].append(value_466)
                                local_t2p_l33038_99fc0954ed_466 = value_466
                                _roots.scopes[-1].append(local_t2p_l33038_99fc0954ed_466)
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
                            value_468 = local_t2p_l33038_99fc0954ed_466
                            value_469 = _storage._copy_722c8d56560652(value_468, False)
                            _stmt_stack[-1].append(value_469)
                            value_470 = _Cell(value_469)
                            _stmt_stack[-1].append(value_470)
                            value_471 = local_t2p_l33036_11ee0655ee_450
                            value_472 = _storage._copy_722c8d56560652(value_471, False)
                            _stmt_stack[-1].append(value_472)
                            value_473 = _Cell(value_472)
                            _stmt_stack[-1].append(value_473)
                            value_474 = local_t2p_l33037_8f6ae17329_458
                            value_475 = _storage._copy_722c8d56560652(value_474, False)
                            _stmt_stack[-1].append(value_475)
                            value_476 = _Cell(value_475)
                            _stmt_stack[-1].append(value_476)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_477 = local_t2p_l33006_9e213b2f5e_13
                                    value_478 = _Cell(value_477)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_478)
                                    _stmt_stack[-1].append(value_479)
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = _roots.keep(_Vector([value_480], 1))
                                    local_t2p_l33039_3a325cd849_481 = _roots.bind(_Cell(value_481))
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
                                value_483 = _roots.keep(local_t2p_l33039_3a325cd849_481)
                                value_484 = value_483
                            value_485 = _Cell(value_484)
                            _stmt_stack[-1].append(value_485)
                            value_486 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_470, value_473, value_476, value_485)
                            _stmt_stack[-1].append(value_486)
                            value_487 = value_486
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
            try:
                value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_488)
                return value_488
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_12e7549710 = False
def fn_packages_client_ui_primitives_src_client_12e7549710(state, local_t2p_l33040_43f34aa68f_0, local_t2p_l33041_55fde77475_1, local_t2p_l33042_029ac4da21_2, local_t2p_l33043_5bbd4b532f_3, local_t2p_l33044_e04c02abf5_4, local_t2p_l33045_a319de8628_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_12e7549710"
    global _linked_fn_packages_client_ui_primitives_src_client_12e7549710, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_12e7549710:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_12e7549710 = True
    with state._heap.frame(state, (local_t2p_l33040_43f34aa68f_0, local_t2p_l33041_55fde77475_1, local_t2p_l33042_029ac4da21_2, local_t2p_l33043_5bbd4b532f_3, local_t2p_l33044_e04c02abf5_4, local_t2p_l33045_a319de8628_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l33040_43f34aa68f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l33041_55fde77475_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l33045_a319de8628_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l33042_029ac4da21_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l33043_5bbd4b532f_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l33045_a319de8628_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_packages_client_ui_primitives_src_client_97cf03c444(state, value_8, value_11, value_13, value_16, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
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

_linked_fn_packages_client_ui_primitives_src_client_1129a57f96 = False
def fn_packages_client_ui_primitives_src_client_1129a57f96(state, local_t2p_l33046_1d6432166a_0, local_t2p_l33047_c84eec890f_1, local_t2p_l33048_425a9eac6f_2, local_t2p_l33049_d42861c980_3, local_t2p_l33050_a9a81f25b9_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_1129a57f96"
    global _linked_fn_packages_client_ui_primitives_src_client_1129a57f96, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1129a57f96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1129a57f96 = True
    with state._heap.frame(state, (local_t2p_l33046_1d6432166a_0, local_t2p_l33047_c84eec890f_1, local_t2p_l33048_425a9eac6f_2, local_t2p_l33049_d42861c980_3, local_t2p_l33050_a9a81f25b9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l33047_c84eec890f_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("element")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l33051_f0123e4ce0_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l33051_f0123e4ce0_10)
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
                        value_12 = local_t2p_l33051_f0123e4ce0_10
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "hasAttribute"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l33052_35cebdb115_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l33052_35cebdb115_18)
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
                        value_20 = local_t2p_l33051_f0123e4ce0_10
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l33052_35cebdb115_18
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l33053_7380d55487_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l33053_7380d55487_26)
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
                    value_28 = local_t2p_l33053_7380d55487_26
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l33051_f0123e4ce0_10
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l33052_35cebdb115_18
                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = state.global_packages_client_ui_primitives_src_client_92f15a33ff.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("RESTART_ATTRIBUTE")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l33054_93bf4666d8_42 = _roots.bind(_Cell(value_42))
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
                        value_44 = _roots.keep(local_t2p_l33054_93bf4666d8_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_33, value_36, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49)
                if value_50:
                    try:
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_51)
                        return value_51
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                    try:
                        value_52 = local_t2p_l33047_c84eec890f_1.get()
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        local_t2p_l33055_66a782a0d6_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l33055_66a782a0d6_53)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_55 = "interrupted"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        local_t2p_l33056_4f775d20d9_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l33056_4f775d20d9_56)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_58 = True
                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                            local_t2p_l33057_63d0e2195b_59 = value_59
                            _roots.scopes[-1].append(local_t2p_l33057_63d0e2195b_59)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l33055_66a782a0d6_53
                            value_62 = _storage._copy_722c8d56560652(value_61, False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l33056_4f775d20d9_56
                            value_65 = _storage._copy_722c8d56560652(value_64, False)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l33057_63d0e2195b_59
                            value_68 = _storage._copy_722c8d56560652(value_67, False)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_63, value_66, value_69, value_70)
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
                        value_72 = local_t2p_l33057_63d0e2195b_59
                        value_73 = _storage._copy_722c8d56560652(value_72, False)
                        _stmt_stack[-1].append(value_73)
                        value_74 = value_73
                    value_75 = _roots.keep(value_74)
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
                value_76 = local_t2p_l33047_c84eec890f_1.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _storage._copy_722c8d56560652(value_76, False)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("phase")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("kind")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = "measuring"
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_84, value_87)
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91)
                if value_92:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_93 = local_t2p_l33047_c84eec890f_1.get()
                                value_94 = _storage._copy_722c8d56560652(value_93, False)
                                local_t2p_l33058_0148599f8b_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l33058_0148599f8b_94)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_96 = "phase"
                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                local_t2p_l33059_8332198ea0_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l33059_8332198ea0_97)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_99)
                                            local_t2p_l33060_6cff89a7a6_99 = value_99
                                            _roots.scopes[-1].append(local_t2p_l33060_6cff89a7a6_99)
                                        with _roots.heap.statement_context:
                                            value_101 = local_t2p_l33060_6cff89a7a6_99
                                            value_102 = _storage._copy_722c8d56560652(value_101, False)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = local_t2p_l33047_c84eec890f_1.get()
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _storage._copy_722c8d56560652(value_104, False)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell("phase")
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_103, value_109)
                                        with _roots.heap.statement_context:
                                            value_111 = local_t2p_l33060_6cff89a7a6_99
                                            value_112 = _storage._copy_722c8d56560652(value_111, False)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell("reportFrame")
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(value_115)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, value_114, value_116)
                                        value_118 = local_t2p_l33060_6cff89a7a6_99
                                        value_119 = _storage._copy_722c8d56560652(value_118, False)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = value_119
                                    local_t2p_l33061_6b9a7367ee_120 = value_120
                                    _roots.scopes[-1].append(local_t2p_l33061_6b9a7367ee_120)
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
                                    value_122 = local_t2p_l33058_0148599f8b_94
                                    value_123 = _storage._copy_722c8d56560652(value_122, False)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l33059_8332198ea0_97
                                    value_126 = _storage._copy_722c8d56560652(value_125, False)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l33061_6b9a7367ee_120
                                    value_129 = _storage._copy_722c8d56560652(value_128, False)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(True)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_124, value_127, value_130, value_131)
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
                                value_133 = local_t2p_l33061_6b9a7367ee_120
                                value_134 = _storage._copy_722c8d56560652(value_133, False)
                                _stmt_stack[-1].append(value_134)
                                value_135 = value_134
                            value_136 = _roots.keep(value_135)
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
                    pass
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
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_137)
                return value_137
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_818009e86e(state, local_t2p_l33062_a235c779db_0, local_t2p_l33063_6af939aee6_1, local_t2p_l33064_fdf99992a3_2, local_t2p_l33065_a26d664d67_3, local_t2p_l33066_039ef5e980_4, local_t2p_l33067_ac027a493b_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_818009e86e"
    with state._heap.frame(state, (local_t2p_l33062_a235c779db_0, local_t2p_l33063_6af939aee6_1, local_t2p_l33064_fdf99992a3_2, local_t2p_l33065_a26d664d67_3, local_t2p_l33066_039ef5e980_4, local_t2p_l33067_ac027a493b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l33062_a235c779db_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l33063_6af939aee6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l33067_ac027a493b_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l33064_fdf99992a3_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l33065_a26d664d67_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_packages_client_ui_primitives_src_client_1129a57f96(state, value_8, value_11, value_13, value_16, value_19)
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

_linked_fn_packages_client_ui_primitives_src_client_858dedd1a5 = False
def fn_packages_client_ui_primitives_src_client_858dedd1a5(state, local_t2p_l33068_9b94bd3fc8_0, local_t2p_l33069_93f32a2c05_1, local_t2p_l33070_7f92022254_2, local_t2p_l33071_44aeb7affc_3, local_t2p_l33072_dfd1e8b894_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_858dedd1a5"
    global _linked_fn_packages_client_ui_primitives_src_client_858dedd1a5, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_858dedd1a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_858dedd1a5 = True
    with state._heap.frame(state, (local_t2p_l33068_9b94bd3fc8_0, local_t2p_l33069_93f32a2c05_1, local_t2p_l33070_7f92022254_2, local_t2p_l33071_44aeb7affc_3, local_t2p_l33072_dfd1e8b894_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("observedAt")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l33073_b1e9a81840_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l33069_93f32a2c05_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("phase")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("kind")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = "suspended"
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25)
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_27)
                        raise _Return(value_27)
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
                    pass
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
                value_28 = local_t2p_l33073_b1e9a81840_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("document")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("timeline")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l33074_5e6bc1d622_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l33074_5e6bc1d622_35)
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
                    value_37 = local_t2p_l33074_5e6bc1d622_35
                    value_38 = _storage._read_tag_722c8d56560652(value_37, _roots.operands[-1])
                    value_39 = value_38 == 0
                    value_40 = value_39
                    if not value_39:
                        value_41 = local_t2p_l33074_5e6bc1d622_35
                        value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                        value_43 = value_42 == 1
                        value_40 = value_43
                    if value_40:
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_45)
                        value_44 = value_45
                    else:
                        value_46 = local_t2p_l33074_5e6bc1d622_35
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("currentTime")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_44 = value_50
                    value_51 = _roots.keep(value_44)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_52)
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
                value_54 = local_t2p_l33073_b1e9a81840_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_57)
                value_59 = value_58
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = "number"
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_61, value_64)
                value_66 = not (value_65)
                value_67 = value_66
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69)
                if value_70:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = local_t2p_l33069_93f32a2c05_1.get()
                                value_72 = _storage._copy_722c8d56560652(value_71, False)
                                local_t2p_l33075_117c97fa57_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l33075_117c97fa57_72)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l33075_117c97fa57_72
                                value_75 = _storage._copy_722c8d56560652(value_74, False)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = "write"
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_79)
                                _stmt_stack[-1].append(value_80)
                                local_t2p_l33076_254a1eec3f_80 = value_80
                                _roots.scopes[-1].append(local_t2p_l33076_254a1eec3f_80)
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
                                value_82 = local_t2p_l33075_117c97fa57_72
                                value_83 = _storage._copy_722c8d56560652(value_82, False)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l33076_254a1eec3f_80
                                value_86 = _storage._copy_722c8d56560652(value_85, False)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_84, value_87)
                                _stmt_stack[-1].append(value_88)
                                local_t2p_l33077_03a0500ed5_88 = value_88
                                _roots.scopes[-1].append(local_t2p_l33077_03a0500ed5_88)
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
                            value_90 = local_t2p_l33077_03a0500ed5_88
                            value_91 = _storage._copy_722c8d56560652(value_90, False)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l33075_117c97fa57_72
                            value_94 = _storage._copy_722c8d56560652(value_93, False)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l33076_254a1eec3f_80
                            value_97 = _storage._copy_722c8d56560652(value_96, False)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_99 = _Cell("performance")
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(True)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_99, value_100)
                                            _stmt_stack[-1].append(value_101)
                                            local_t2p_l33078_54d1926b97_101 = value_101
                                            _roots.scopes[-1].append(local_t2p_l33078_54d1926b97_101)
                                        with _roots.heap.statement_context:
                                            value_103 = local_t2p_l33078_54d1926b97_101
                                            value_104 = _storage._copy_722c8d56560652(value_103, False)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = "now"
                                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_105, value_108)
                                            _stmt_stack[-1].append(value_109)
                                            local_t2p_l33079_46afcc1e0b_109 = value_109
                                            _roots.scopes[-1].append(local_t2p_l33079_46afcc1e0b_109)
                                        with _roots.heap.statement_context:
                                            value_111 = local_t2p_l33078_54d1926b97_101
                                            value_112 = _storage._copy_722c8d56560652(value_111, False)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = local_t2p_l33079_46afcc1e0b_109
                                            value_115 = _storage._copy_722c8d56560652(value_114, False)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(value_115)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_113, value_116)
                                            _stmt_stack[-1].append(value_117)
                                            local_t2p_l33080_8a0ab6b343_117 = value_117
                                            _roots.scopes[-1].append(local_t2p_l33080_8a0ab6b343_117)
                                        value_119 = local_t2p_l33080_8a0ab6b343_117
                                        value_120 = _storage._copy_722c8d56560652(value_119, False)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l33078_54d1926b97_101
                                        value_123 = _storage._copy_722c8d56560652(value_122, False)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l33079_46afcc1e0b_109
                                        value_126 = _storage._copy_722c8d56560652(value_125, False)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        def value_128():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_129 = _Vector([], 0)
                                                    local_t2p_l33081_dbb630b0f4_129 = _roots.bind(_Cell(value_129))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_131 = _roots.keep(local_t2p_l33081_dbb630b0f4_129)
                                                value_132 = value_131
                                            return value_132
                                        value_133 = _roots.keep(value_128())
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_124, value_127, value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = value_135
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _roots.keep(_Vector([value_137], 1))
                                    local_t2p_l33082_2035bd4dac_138 = _roots.bind(_Cell(value_138))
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
                                value_140 = _roots.keep(local_t2p_l33082_2035bd4dac_138)
                                value_141 = value_140
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_95, value_98, value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = value_143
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
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_145)
                        raise _Return(value_145)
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
                    pass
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
                value_146 = local_t2p_l33069_93f32a2c05_1.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _storage._copy_722c8d56560652(value_146, False)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("interrupted")
                _stmt_stack[-1].append(value_149)
                value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_148, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_151)
                if value_152:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_153 = local_t2p_l33069_93f32a2c05_1.get()
                                value_154 = _storage._copy_722c8d56560652(value_153, False)
                                local_t2p_l33083_073706c03f_154 = value_154
                                _roots.scopes[-1].append(local_t2p_l33083_073706c03f_154)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_156 = local_t2p_l33083_073706c03f_154
                                value_157 = _storage._copy_722c8d56560652(value_156, False)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = "restart"
                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_158, value_161)
                                _stmt_stack[-1].append(value_162)
                                local_t2p_l33084_d6c3d7b4b5_162 = value_162
                                _roots.scopes[-1].append(local_t2p_l33084_d6c3d7b4b5_162)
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
                                value_164 = local_t2p_l33083_073706c03f_154
                                value_165 = _storage._copy_722c8d56560652(value_164, False)
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = local_t2p_l33084_d6c3d7b4b5_162
                                value_168 = _storage._copy_722c8d56560652(value_167, False)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_166, value_169)
                                _stmt_stack[-1].append(value_170)
                                local_t2p_l33085_af0d6ee11d_170 = value_170
                                _roots.scopes[-1].append(local_t2p_l33085_af0d6ee11d_170)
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
                            value_172 = local_t2p_l33085_af0d6ee11d_170
                            value_173 = _storage._copy_722c8d56560652(value_172, False)
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = local_t2p_l33083_073706c03f_154
                            value_176 = _storage._copy_722c8d56560652(value_175, False)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l33084_d6c3d7b4b5_162
                            value_179 = _storage._copy_722c8d56560652(value_178, False)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_181 = local_t2p_l33073_b1e9a81840_8.get()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _roots.keep(_Vector([value_184], 1))
                                    local_t2p_l33086_ce7580c287_185 = _roots.bind(_Cell(value_185))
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
                                value_187 = _roots.keep(local_t2p_l33086_ce7580c287_185)
                                value_188 = value_187
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_174, value_177, value_180, value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = value_190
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
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_192)
                        raise _Return(value_192)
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
                    pass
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_193 = local_t2p_l33069_93f32a2c05_1.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = _storage._copy_722c8d56560652(value_193, False)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell("phase")
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("kind")
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_198, value_199)
                        _stmt_stack[-1].append(value_200)
                        local_t2p_l33087_eba4e0c6b8_200 = value_200
                        _roots.scopes[-1].append(local_t2p_l33087_eba4e0c6b8_200)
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
                        local_t2p_l33088_107fb85dd2_201 = 4
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_203 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_205 = local_t2p_l33088_107fb85dd2_201
                                    value_206 = value_205 == 4
                                    value_207 = value_206
                                    if value_206:
                                        value_208 = local_t2p_l33087_eba4e0c6b8_200
                                        value_209 = _storage._copy_722c8d56560652(value_208, False)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = "creating"
                                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _storage._equal_722c8d56560652(value_209, value_211)
                                        value_207 = value_212
                                    if value_207:
                                        def value_213():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            try:
                                                local_t2p_l33088_107fb85dd2_201 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_213()
                                    else:
                                        pass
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
                                    value_214 = local_t2p_l33088_107fb85dd2_201
                                    value_215 = value_214 == 4
                                    value_216 = value_215
                                    if value_215:
                                        value_217 = local_t2p_l33087_eba4e0c6b8_200
                                        value_218 = _storage._copy_722c8d56560652(value_217, False)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = "expired"
                                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = _storage._equal_722c8d56560652(value_218, value_220)
                                        value_216 = value_221
                                    if value_216:
                                        def value_222():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            try:
                                                local_t2p_l33088_107fb85dd2_201 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_222()
                                    else:
                                        pass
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
                                    value_223 = local_t2p_l33088_107fb85dd2_201
                                    value_224 = value_223 == 4
                                    value_225 = value_224
                                    if value_224:
                                        value_226 = local_t2p_l33087_eba4e0c6b8_200
                                        value_227 = _storage._copy_722c8d56560652(value_226, False)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = "anchored"
                                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _storage._equal_722c8d56560652(value_227, value_229)
                                        value_225 = value_230
                                    if value_225:
                                        def value_231():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            try:
                                                local_t2p_l33088_107fb85dd2_201 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_231()
                                    else:
                                        pass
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
                                    value_232 = local_t2p_l33088_107fb85dd2_201
                                    value_233 = value_232 == 4
                                    value_234 = value_233
                                    if value_233:
                                        value_235 = local_t2p_l33087_eba4e0c6b8_200
                                        value_236 = _storage._copy_722c8d56560652(value_235, False)
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = "measuring"
                                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = _storage._equal_722c8d56560652(value_236, value_238)
                                        value_234 = value_239
                                    if value_234:
                                        def value_240():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            try:
                                                local_t2p_l33088_107fb85dd2_201 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_240()
                                    else:
                                        pass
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
                                    value_241 = local_t2p_l33088_107fb85dd2_201
                                    value_242 = value_241 <= 0
                                    if value_242:
                                        def value_243():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_244 = local_t2p_l33069_93f32a2c05_1.get()
                                                        value_245 = _storage._copy_722c8d56560652(value_244, False)
                                                        local_t2p_l33089_83066b6697_245 = value_245
                                                        _roots.scopes[-1].append(local_t2p_l33089_83066b6697_245)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_247 = local_t2p_l33089_83066b6697_245
                                                        value_248 = _storage._copy_722c8d56560652(value_247, False)
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = _Cell(value_248)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = "write"
                                                        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = _Cell(value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_249, value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        local_t2p_l33090_7a97ae01e6_253 = value_253
                                                        _roots.scopes[-1].append(local_t2p_l33090_7a97ae01e6_253)
                                                    with _roots.heap.statement_context:
                                                        value_255 = local_t2p_l33089_83066b6697_245
                                                        value_256 = _storage._copy_722c8d56560652(value_255, False)
                                                        _stmt_stack[-1].append(value_256)
                                                        value_257 = _Cell(value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = local_t2p_l33090_7a97ae01e6_253
                                                        value_259 = _storage._copy_722c8d56560652(value_258, False)
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = _Cell(value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        value_261 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_257, value_260)
                                                        _stmt_stack[-1].append(value_261)
                                                        local_t2p_l33091_92050fe19c_261 = value_261
                                                        _roots.scopes[-1].append(local_t2p_l33091_92050fe19c_261)
                                                    value_263 = local_t2p_l33091_92050fe19c_261
                                                    value_264 = _storage._copy_722c8d56560652(value_263, False)
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = _Cell(value_264)
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = local_t2p_l33089_83066b6697_245
                                                    value_267 = _storage._copy_722c8d56560652(value_266, False)
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = local_t2p_l33090_7a97ae01e6_253
                                                    value_270 = _storage._copy_722c8d56560652(value_269, False)
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = _Cell(value_270)
                                                    _stmt_stack[-1].append(value_271)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_272 = _Cell("performance")
                                                                    _stmt_stack[-1].append(value_272)
                                                                    value_273 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_273)
                                                                    value_274 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_272, value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    local_t2p_l33092_6a412d9c1e_274 = value_274
                                                                    _roots.scopes[-1].append(local_t2p_l33092_6a412d9c1e_274)
                                                                with _roots.heap.statement_context:
                                                                    value_276 = local_t2p_l33092_6a412d9c1e_274
                                                                    value_277 = _storage._copy_722c8d56560652(value_276, False)
                                                                    _stmt_stack[-1].append(value_277)
                                                                    value_278 = _Cell(value_277)
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = "now"
                                                                    value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell(value_280)
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_278, value_281)
                                                                    _stmt_stack[-1].append(value_282)
                                                                    local_t2p_l33093_29f18649fe_282 = value_282
                                                                    _roots.scopes[-1].append(local_t2p_l33093_29f18649fe_282)
                                                                with _roots.heap.statement_context:
                                                                    value_284 = local_t2p_l33092_6a412d9c1e_274
                                                                    value_285 = _storage._copy_722c8d56560652(value_284, False)
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = local_t2p_l33093_29f18649fe_282
                                                                    value_288 = _storage._copy_722c8d56560652(value_287, False)
                                                                    _stmt_stack[-1].append(value_288)
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_286, value_289)
                                                                    _stmt_stack[-1].append(value_290)
                                                                    local_t2p_l33094_4c7322e9af_290 = value_290
                                                                    _roots.scopes[-1].append(local_t2p_l33094_4c7322e9af_290)
                                                                value_292 = local_t2p_l33094_4c7322e9af_290
                                                                value_293 = _storage._copy_722c8d56560652(value_292, False)
                                                                _stmt_stack[-1].append(value_293)
                                                                value_294 = _Cell(value_293)
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = local_t2p_l33092_6a412d9c1e_274
                                                                value_296 = _storage._copy_722c8d56560652(value_295, False)
                                                                _stmt_stack[-1].append(value_296)
                                                                value_297 = _Cell(value_296)
                                                                _stmt_stack[-1].append(value_297)
                                                                value_298 = local_t2p_l33093_29f18649fe_282
                                                                value_299 = _storage._copy_722c8d56560652(value_298, False)
                                                                _stmt_stack[-1].append(value_299)
                                                                value_300 = _Cell(value_299)
                                                                _stmt_stack[-1].append(value_300)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_301 = _Vector([], 0)
                                                                        local_t2p_l33095_19081310c4_301 = _roots.bind(_Cell(value_301))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_303 = _roots.keep(local_t2p_l33095_19081310c4_301)
                                                                    value_304 = value_303
                                                                value_305 = _Cell(value_304)
                                                                _stmt_stack[-1].append(value_305)
                                                                value_306 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_294, value_297, value_300, value_305)
                                                                _stmt_stack[-1].append(value_306)
                                                                value_307 = value_306
                                                            value_308 = _Cell(value_307)
                                                            _stmt_stack[-1].append(value_308)
                                                            value_309 = _roots.keep(_Vector([value_308], 1))
                                                            local_t2p_l33096_a2ea8908a8_309 = _roots.bind(_Cell(value_309))
                                                        value_311 = _roots.keep(local_t2p_l33096_a2ea8908a8_309)
                                                        value_312 = value_311
                                                    value_313 = _Cell(value_312)
                                                    _stmt_stack[-1].append(value_313)
                                                    value_314 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_265, value_268, value_271, value_313)
                                                    _stmt_stack[-1].append(value_314)
                                                    value_315 = value_314
                                            _stmt_stack.append([])
                                            try:
                                                value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_316)
                                                raise _Return(value_316)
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
                                        value_243()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_317 = local_t2p_l33088_107fb85dd2_201
                                    value_318 = value_317 <= 1
                                    if value_318:
                                        def value_319():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_320 = local_t2p_l33069_93f32a2c05_1.get()
                                                        value_321 = _storage._copy_722c8d56560652(value_320, False)
                                                        local_t2p_l33097_cf8886216a_321 = value_321
                                                        _roots.scopes[-1].append(local_t2p_l33097_cf8886216a_321)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_323 = local_t2p_l33097_cf8886216a_321
                                                        value_324 = _storage._copy_722c8d56560652(value_323, False)
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = "restart"
                                                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell(value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_325, value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        local_t2p_l33098_535ac3ee79_329 = value_329
                                                        _roots.scopes[-1].append(local_t2p_l33098_535ac3ee79_329)
                                                    with _roots.heap.statement_context:
                                                        value_331 = local_t2p_l33097_cf8886216a_321
                                                        value_332 = _storage._copy_722c8d56560652(value_331, False)
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = local_t2p_l33098_535ac3ee79_329
                                                        value_335 = _storage._copy_722c8d56560652(value_334, False)
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = _Cell(value_335)
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_333, value_336)
                                                        _stmt_stack[-1].append(value_337)
                                                        local_t2p_l33099_ea5045abc7_337 = value_337
                                                        _roots.scopes[-1].append(local_t2p_l33099_ea5045abc7_337)
                                                    value_339 = local_t2p_l33099_ea5045abc7_337
                                                    value_340 = _storage._copy_722c8d56560652(value_339, False)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = _Cell(value_340)
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = local_t2p_l33097_cf8886216a_321
                                                    value_343 = _storage._copy_722c8d56560652(value_342, False)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = _Cell(value_343)
                                                    _stmt_stack[-1].append(value_344)
                                                    value_345 = local_t2p_l33098_535ac3ee79_329
                                                    value_346 = _storage._copy_722c8d56560652(value_345, False)
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_348 = local_t2p_l33073_b1e9a81840_8.get()
                                                            _stmt_stack[-1].append(value_348)
                                                            value_349 = _Cell(value_348)
                                                            _stmt_stack[-1].append(value_349)
                                                            value_350 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_349)
                                                            _stmt_stack[-1].append(value_350)
                                                            value_351 = _Cell(value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = _roots.keep(_Vector([value_351], 1))
                                                            local_t2p_l33100_c55ac940f9_352 = _roots.bind(_Cell(value_352))
                                                        value_354 = _roots.keep(local_t2p_l33100_c55ac940f9_352)
                                                        value_355 = value_354
                                                    value_356 = _Cell(value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_341, value_344, value_347, value_356)
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = value_357
                                            _stmt_stack.append([])
                                            try:
                                                value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_359)
                                                raise _Return(value_359)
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
                                        value_319()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_360 = local_t2p_l33088_107fb85dd2_201
                                    value_361 = value_360 <= 2
                                    if value_361:
                                        def value_362():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_363 = _Cell("sinceAnchor")
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = _Cell(False)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_363, value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        local_t2p_l33101_d59d12ae6d_365 = value_365
                                                        _roots.scopes[-1].append(local_t2p_l33101_d59d12ae6d_365)
                                                    with _roots.heap.statement_context:
                                                        value_367 = local_t2p_l33069_93f32a2c05_1.get()
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = _storage._copy_722c8d56560652(value_367, False)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = _Cell("phase")
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_369, value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = _Cell(value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = _Cell("acceptedFrame")
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_372, value_373)
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = _Cell(value_374)
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_375, value_377)
                                                        value_379 = not (value_378)
                                                        value_380 = value_379
                                                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_380,))
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_382)
                                                        if value_383:
                                                            with _roots.heap.statement_context:
                                                                value_384 = local_t2p_l33073_b1e9a81840_8.get()
                                                                _stmt_stack[-1].append(value_384)
                                                                value_385 = _Cell(value_384)
                                                                _stmt_stack[-1].append(value_385)
                                                                value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                                                                _stmt_stack[-1].append(value_386)
                                                                value_387 = _Cell(value_386)
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = local_t2p_l33069_93f32a2c05_1.get()
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = _storage._copy_722c8d56560652(value_388, False)
                                                                _stmt_stack[-1].append(value_389)
                                                                value_390 = _Cell(value_389)
                                                                _stmt_stack[-1].append(value_390)
                                                                value_391 = _Cell("phase")
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_390, value_391)
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = _Cell(value_392)
                                                                _stmt_stack[-1].append(value_393)
                                                                value_394 = _Cell("acceptedFrame")
                                                                _stmt_stack[-1].append(value_394)
                                                                value_395 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_393, value_394)
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = _Cell(value_395)
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_387, value_396)
                                                                value_398 = not (value_397)
                                                                value_399 = value_398
                                                                value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_399,))
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = _Cell(value_400)
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_401)
                                                                if value_402:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_403 = local_t2p_l33069_93f32a2c05_1.get()
                                                                                value_404 = _storage._copy_722c8d56560652(value_403, False)
                                                                                local_t2p_l33102_b9722aebf7_404 = value_404
                                                                                _roots.scopes[-1].append(local_t2p_l33102_b9722aebf7_404)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_406 = local_t2p_l33102_b9722aebf7_404
                                                                                value_407 = _storage._copy_722c8d56560652(value_406, False)
                                                                                _stmt_stack[-1].append(value_407)
                                                                                value_408 = _Cell(value_407)
                                                                                _stmt_stack[-1].append(value_408)
                                                                                value_409 = "restart"
                                                                                value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                                                                                _stmt_stack[-1].append(value_410)
                                                                                value_411 = _Cell(value_410)
                                                                                _stmt_stack[-1].append(value_411)
                                                                                value_412 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_408, value_411)
                                                                                _stmt_stack[-1].append(value_412)
                                                                                local_t2p_l33103_3914a7360f_412 = value_412
                                                                                _roots.scopes[-1].append(local_t2p_l33103_3914a7360f_412)
                                                                            with _roots.heap.statement_context:
                                                                                value_414 = local_t2p_l33102_b9722aebf7_404
                                                                                value_415 = _storage._copy_722c8d56560652(value_414, False)
                                                                                _stmt_stack[-1].append(value_415)
                                                                                value_416 = _Cell(value_415)
                                                                                _stmt_stack[-1].append(value_416)
                                                                                value_417 = local_t2p_l33103_3914a7360f_412
                                                                                value_418 = _storage._copy_722c8d56560652(value_417, False)
                                                                                _stmt_stack[-1].append(value_418)
                                                                                value_419 = _Cell(value_418)
                                                                                _stmt_stack[-1].append(value_419)
                                                                                value_420 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_416, value_419)
                                                                                _stmt_stack[-1].append(value_420)
                                                                                local_t2p_l33104_29beb6a965_420 = value_420
                                                                                _roots.scopes[-1].append(local_t2p_l33104_29beb6a965_420)
                                                                            value_422 = local_t2p_l33104_29beb6a965_420
                                                                            value_423 = _storage._copy_722c8d56560652(value_422, False)
                                                                            _stmt_stack[-1].append(value_423)
                                                                            value_424 = _Cell(value_423)
                                                                            _stmt_stack[-1].append(value_424)
                                                                            value_425 = local_t2p_l33102_b9722aebf7_404
                                                                            value_426 = _storage._copy_722c8d56560652(value_425, False)
                                                                            _stmt_stack[-1].append(value_426)
                                                                            value_427 = _Cell(value_426)
                                                                            _stmt_stack[-1].append(value_427)
                                                                            value_428 = local_t2p_l33103_3914a7360f_412
                                                                            value_429 = _storage._copy_722c8d56560652(value_428, False)
                                                                            _stmt_stack[-1].append(value_429)
                                                                            value_430 = _Cell(value_429)
                                                                            _stmt_stack[-1].append(value_430)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_431 = local_t2p_l33073_b1e9a81840_8.get()
                                                                                    _stmt_stack[-1].append(value_431)
                                                                                    value_432 = _Cell(value_431)
                                                                                    _stmt_stack[-1].append(value_432)
                                                                                    value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_432)
                                                                                    _stmt_stack[-1].append(value_433)
                                                                                    value_434 = _Cell(value_433)
                                                                                    _stmt_stack[-1].append(value_434)
                                                                                    value_435 = _roots.keep(_Vector([value_434], 1))
                                                                                    local_t2p_l33105_3c19d10aa7_435 = _roots.bind(_Cell(value_435))
                                                                                value_437 = _roots.keep(local_t2p_l33105_3c19d10aa7_435)
                                                                                value_438 = value_437
                                                                            value_439 = _Cell(value_438)
                                                                            _stmt_stack[-1].append(value_439)
                                                                            value_440 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_424, value_427, value_430, value_439)
                                                                            _stmt_stack[-1].append(value_440)
                                                                            value_441 = value_440
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_442)
                                                                raise _Return(value_442)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_443 = local_t2p_l33101_d59d12ae6d_365
                                                        value_444 = _Cell(value_443)
                                                        _stmt_stack[-1].append(value_444)
                                                        value_445 = local_t2p_l33073_b1e9a81840_8.get()
                                                        _stmt_stack[-1].append(value_445)
                                                        value_446 = _Cell(value_445)
                                                        _stmt_stack[-1].append(value_446)
                                                        value_447 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_446)
                                                        _stmt_stack[-1].append(value_447)
                                                        value_448 = _Cell(value_447)
                                                        _stmt_stack[-1].append(value_448)
                                                        value_449 = local_t2p_l33069_93f32a2c05_1.get()
                                                        _stmt_stack[-1].append(value_449)
                                                        value_450 = _storage._copy_722c8d56560652(value_449, False)
                                                        _stmt_stack[-1].append(value_450)
                                                        value_451 = _Cell(value_450)
                                                        _stmt_stack[-1].append(value_451)
                                                        value_452 = _Cell("phase")
                                                        _stmt_stack[-1].append(value_452)
                                                        value_453 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_451, value_452)
                                                        _stmt_stack[-1].append(value_453)
                                                        value_454 = _Cell(value_453)
                                                        _stmt_stack[-1].append(value_454)
                                                        value_455 = _Cell("anchor")
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_454, value_455)
                                                        _stmt_stack[-1].append(value_456)
                                                        value_457 = _Cell(value_456)
                                                        _stmt_stack[-1].append(value_457)
                                                        value_458 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_448, value_457)
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = _Cell(value_458)
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_444, value_459)
                                                    with _roots.heap.statement_context:
                                                        value_461 = local_t2p_l33101_d59d12ae6d_365
                                                        value_462 = _Cell(value_461)
                                                        _stmt_stack[-1].append(value_462)
                                                        value_463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_462)
                                                        _stmt_stack[-1].append(value_463)
                                                        value_464 = _Cell(value_463)
                                                        _stmt_stack[-1].append(value_464)
                                                        value_465 = 0.0
                                                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_465,))
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = _Cell(value_466)
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = _Cell("Lt")
                                                        _stmt_stack[-1].append(value_468)
                                                        value_469 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_464, value_467, value_468)
                                                        value_470 = value_469
                                                        value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_470,))
                                                        _stmt_stack[-1].append(value_471)
                                                        value_472 = _Cell(value_471)
                                                        _stmt_stack[-1].append(value_472)
                                                        value_473 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_472)
                                                        if value_473:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_474 = local_t2p_l33069_93f32a2c05_1.get()
                                                                        value_475 = _storage._copy_722c8d56560652(value_474, False)
                                                                        local_t2p_l33106_559a0ae3ad_475 = value_475
                                                                        _roots.scopes[-1].append(local_t2p_l33106_559a0ae3ad_475)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_477 = local_t2p_l33106_559a0ae3ad_475
                                                                        value_478 = _storage._copy_722c8d56560652(value_477, False)
                                                                        _stmt_stack[-1].append(value_478)
                                                                        value_479 = _Cell(value_478)
                                                                        _stmt_stack[-1].append(value_479)
                                                                        value_480 = "write"
                                                                        value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_480,))
                                                                        _stmt_stack[-1].append(value_481)
                                                                        value_482 = _Cell(value_481)
                                                                        _stmt_stack[-1].append(value_482)
                                                                        value_483 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_479, value_482)
                                                                        _stmt_stack[-1].append(value_483)
                                                                        local_t2p_l33107_7bad09d94b_483 = value_483
                                                                        _roots.scopes[-1].append(local_t2p_l33107_7bad09d94b_483)
                                                                    with _roots.heap.statement_context:
                                                                        value_485 = local_t2p_l33106_559a0ae3ad_475
                                                                        value_486 = _storage._copy_722c8d56560652(value_485, False)
                                                                        _stmt_stack[-1].append(value_486)
                                                                        value_487 = _Cell(value_486)
                                                                        _stmt_stack[-1].append(value_487)
                                                                        value_488 = local_t2p_l33107_7bad09d94b_483
                                                                        value_489 = _storage._copy_722c8d56560652(value_488, False)
                                                                        _stmt_stack[-1].append(value_489)
                                                                        value_490 = _Cell(value_489)
                                                                        _stmt_stack[-1].append(value_490)
                                                                        value_491 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_487, value_490)
                                                                        _stmt_stack[-1].append(value_491)
                                                                        local_t2p_l33108_b50add7a81_491 = value_491
                                                                        _roots.scopes[-1].append(local_t2p_l33108_b50add7a81_491)
                                                                    value_493 = local_t2p_l33108_b50add7a81_491
                                                                    value_494 = _storage._copy_722c8d56560652(value_493, False)
                                                                    _stmt_stack[-1].append(value_494)
                                                                    value_495 = _Cell(value_494)
                                                                    _stmt_stack[-1].append(value_495)
                                                                    value_496 = local_t2p_l33106_559a0ae3ad_475
                                                                    value_497 = _storage._copy_722c8d56560652(value_496, False)
                                                                    _stmt_stack[-1].append(value_497)
                                                                    value_498 = _Cell(value_497)
                                                                    _stmt_stack[-1].append(value_498)
                                                                    value_499 = local_t2p_l33107_7bad09d94b_483
                                                                    value_500 = _storage._copy_722c8d56560652(value_499, False)
                                                                    _stmt_stack[-1].append(value_500)
                                                                    value_501 = _Cell(value_500)
                                                                    _stmt_stack[-1].append(value_501)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_502 = _Cell("performance")
                                                                                    _stmt_stack[-1].append(value_502)
                                                                                    value_503 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_503)
                                                                                    value_504 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_502, value_503)
                                                                                    _stmt_stack[-1].append(value_504)
                                                                                    local_t2p_l33109_5feb9d2071_504 = value_504
                                                                                    _roots.scopes[-1].append(local_t2p_l33109_5feb9d2071_504)
                                                                                with _roots.heap.statement_context:
                                                                                    value_506 = local_t2p_l33109_5feb9d2071_504
                                                                                    value_507 = _storage._copy_722c8d56560652(value_506, False)
                                                                                    _stmt_stack[-1].append(value_507)
                                                                                    value_508 = _Cell(value_507)
                                                                                    _stmt_stack[-1].append(value_508)
                                                                                    value_509 = "now"
                                                                                    value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_509,))
                                                                                    _stmt_stack[-1].append(value_510)
                                                                                    value_511 = _Cell(value_510)
                                                                                    _stmt_stack[-1].append(value_511)
                                                                                    value_512 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_508, value_511)
                                                                                    _stmt_stack[-1].append(value_512)
                                                                                    local_t2p_l33110_34c73ea022_512 = value_512
                                                                                    _roots.scopes[-1].append(local_t2p_l33110_34c73ea022_512)
                                                                                with _roots.heap.statement_context:
                                                                                    value_514 = local_t2p_l33109_5feb9d2071_504
                                                                                    value_515 = _storage._copy_722c8d56560652(value_514, False)
                                                                                    _stmt_stack[-1].append(value_515)
                                                                                    value_516 = _Cell(value_515)
                                                                                    _stmt_stack[-1].append(value_516)
                                                                                    value_517 = local_t2p_l33110_34c73ea022_512
                                                                                    value_518 = _storage._copy_722c8d56560652(value_517, False)
                                                                                    _stmt_stack[-1].append(value_518)
                                                                                    value_519 = _Cell(value_518)
                                                                                    _stmt_stack[-1].append(value_519)
                                                                                    value_520 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_516, value_519)
                                                                                    _stmt_stack[-1].append(value_520)
                                                                                    local_t2p_l33111_df93428729_520 = value_520
                                                                                    _roots.scopes[-1].append(local_t2p_l33111_df93428729_520)
                                                                                value_522 = local_t2p_l33111_df93428729_520
                                                                                value_523 = _storage._copy_722c8d56560652(value_522, False)
                                                                                _stmt_stack[-1].append(value_523)
                                                                                value_524 = _Cell(value_523)
                                                                                _stmt_stack[-1].append(value_524)
                                                                                value_525 = local_t2p_l33109_5feb9d2071_504
                                                                                value_526 = _storage._copy_722c8d56560652(value_525, False)
                                                                                _stmt_stack[-1].append(value_526)
                                                                                value_527 = _Cell(value_526)
                                                                                _stmt_stack[-1].append(value_527)
                                                                                value_528 = local_t2p_l33110_34c73ea022_512
                                                                                value_529 = _storage._copy_722c8d56560652(value_528, False)
                                                                                _stmt_stack[-1].append(value_529)
                                                                                value_530 = _Cell(value_529)
                                                                                _stmt_stack[-1].append(value_530)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_531 = _Vector([], 0)
                                                                                        local_t2p_l33112_f77c65888e_531 = _roots.bind(_Cell(value_531))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_533 = _roots.keep(local_t2p_l33112_f77c65888e_531)
                                                                                    value_534 = value_533
                                                                                value_535 = _Cell(value_534)
                                                                                _stmt_stack[-1].append(value_535)
                                                                                value_536 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_524, value_527, value_530, value_535)
                                                                                _stmt_stack[-1].append(value_536)
                                                                                value_537 = value_536
                                                                            value_538 = _Cell(value_537)
                                                                            _stmt_stack[-1].append(value_538)
                                                                            value_539 = _roots.keep(_Vector([value_538], 1))
                                                                            local_t2p_l33113_dc95583b45_539 = _roots.bind(_Cell(value_539))
                                                                        value_541 = _roots.keep(local_t2p_l33113_dc95583b45_539)
                                                                        value_542 = value_541
                                                                    value_543 = _Cell(value_542)
                                                                    _stmt_stack[-1].append(value_543)
                                                                    value_544 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_495, value_498, value_501, value_543)
                                                                    _stmt_stack[-1].append(value_544)
                                                                    value_545 = value_544
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_546 = local_t2p_l33101_d59d12ae6d_365
                                                                value_547 = _Cell(value_546)
                                                                _stmt_stack[-1].append(value_547)
                                                                value_548 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_547)
                                                                _stmt_stack[-1].append(value_548)
                                                                value_549 = _Cell(value_548)
                                                                _stmt_stack[-1].append(value_549)
                                                                value_550 = state.global_packages_client_ui_primitives_src_client_a295e66b48.get()
                                                                _stmt_stack[-1].append(value_550)
                                                                value_551 = _Cell(value_550)
                                                                _stmt_stack[-1].append(value_551)
                                                                value_552 = _Cell("CREATION_START_WINDOW_MS")
                                                                _stmt_stack[-1].append(value_552)
                                                                value_553 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_551, value_552)
                                                                _stmt_stack[-1].append(value_553)
                                                                value_554 = _Cell(value_553)
                                                                _stmt_stack[-1].append(value_554)
                                                                value_555 = _Cell("Le")
                                                                _stmt_stack[-1].append(value_555)
                                                                value_556 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_549, value_554, value_555)
                                                                value_557 = value_556
                                                                value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_557,))
                                                                _stmt_stack[-1].append(value_558)
                                                                value_559 = _Cell(value_558)
                                                                _stmt_stack[-1].append(value_559)
                                                                value_560 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_559)
                                                                if value_560:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_561 = local_t2p_l33069_93f32a2c05_1.get()
                                                                                value_562 = _storage._copy_722c8d56560652(value_561, False)
                                                                                local_t2p_l33114_e7854e5a70_562 = value_562
                                                                                _roots.scopes[-1].append(local_t2p_l33114_e7854e5a70_562)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            try:
                                                                                value_564 = "phase"
                                                                                value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_564,))
                                                                                local_t2p_l33115_87e2368bcc_565 = value_565
                                                                                _roots.scopes[-1].append(local_t2p_l33115_87e2368bcc_565)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_567():
                                                                                        nonlocal local_t2p_l33088_107fb85dd2_201
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_568 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                                                                _stmt_stack[-1].append(value_568)
                                                                                                local_t2p_l33116_f8a8792e36_568 = value_568
                                                                                                _roots.scopes[-1].append(local_t2p_l33116_f8a8792e36_568)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_570 = local_t2p_l33116_f8a8792e36_568
                                                                                                value_571 = _storage._copy_722c8d56560652(value_570, False)
                                                                                                _stmt_stack[-1].append(value_571)
                                                                                                value_572 = _Cell(value_571)
                                                                                                _stmt_stack[-1].append(value_572)
                                                                                                value_573 = local_t2p_l33069_93f32a2c05_1.get()
                                                                                                _stmt_stack[-1].append(value_573)
                                                                                                value_574 = _storage._copy_722c8d56560652(value_573, False)
                                                                                                _stmt_stack[-1].append(value_574)
                                                                                                value_575 = _Cell(value_574)
                                                                                                _stmt_stack[-1].append(value_575)
                                                                                                value_576 = _Cell("phase")
                                                                                                _stmt_stack[-1].append(value_576)
                                                                                                value_577 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_575, value_576)
                                                                                                _stmt_stack[-1].append(value_577)
                                                                                                value_578 = _Cell(value_577)
                                                                                                _stmt_stack[-1].append(value_578)
                                                                                                value_579 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_572, value_578)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_580 = local_t2p_l33116_f8a8792e36_568
                                                                                                value_581 = _storage._copy_722c8d56560652(value_580, False)
                                                                                                _stmt_stack[-1].append(value_581)
                                                                                                value_582 = _Cell(value_581)
                                                                                                _stmt_stack[-1].append(value_582)
                                                                                                value_583 = _Cell("acceptedFrame")
                                                                                                _stmt_stack[-1].append(value_583)
                                                                                                value_584 = local_t2p_l33073_b1e9a81840_8.get()
                                                                                                _stmt_stack[-1].append(value_584)
                                                                                                value_585 = _Cell(value_584)
                                                                                                _stmt_stack[-1].append(value_585)
                                                                                                value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585)
                                                                                                _stmt_stack[-1].append(value_586)
                                                                                                value_587 = _Cell(value_586)
                                                                                                _stmt_stack[-1].append(value_587)
                                                                                                value_588 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_582, value_583, value_587)
                                                                                            value_589 = local_t2p_l33116_f8a8792e36_568
                                                                                            value_590 = _storage._copy_722c8d56560652(value_589, False)
                                                                                            _stmt_stack[-1].append(value_590)
                                                                                            value_591 = value_590
                                                                                        return value_591
                                                                                    value_592 = _roots.keep(value_567())
                                                                                    local_t2p_l33117_6b799a72e1_592 = value_592
                                                                                    _roots.scopes[-1].append(local_t2p_l33117_6b799a72e1_592)
                                                                                with _roots.heap.statement_context:
                                                                                    value_594 = local_t2p_l33114_e7854e5a70_562
                                                                                    value_595 = _storage._copy_722c8d56560652(value_594, False)
                                                                                    _stmt_stack[-1].append(value_595)
                                                                                    value_596 = _Cell(value_595)
                                                                                    _stmt_stack[-1].append(value_596)
                                                                                    value_597 = local_t2p_l33115_87e2368bcc_565
                                                                                    value_598 = _storage._copy_722c8d56560652(value_597, False)
                                                                                    _stmt_stack[-1].append(value_598)
                                                                                    value_599 = _Cell(value_598)
                                                                                    _stmt_stack[-1].append(value_599)
                                                                                    value_600 = local_t2p_l33117_6b799a72e1_592
                                                                                    value_601 = _storage._copy_722c8d56560652(value_600, False)
                                                                                    _stmt_stack[-1].append(value_601)
                                                                                    value_602 = _Cell(value_601)
                                                                                    _stmt_stack[-1].append(value_602)
                                                                                    value_603 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_603)
                                                                                    value_604 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_596, value_599, value_602, value_603)
                                                                                value_605 = local_t2p_l33117_6b799a72e1_592
                                                                                value_606 = _storage._copy_722c8d56560652(value_605, False)
                                                                                _stmt_stack[-1].append(value_606)
                                                                                value_607 = value_606
                                                                            value_608 = _roots.keep(value_607)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_609 = local_t2p_l33069_93f32a2c05_1.get()
                                                                                value_610 = _storage._copy_722c8d56560652(value_609, False)
                                                                                local_t2p_l33118_1a637efee8_610 = value_610
                                                                                _roots.scopes[-1].append(local_t2p_l33118_1a637efee8_610)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_612 = local_t2p_l33118_1a637efee8_610
                                                                                value_613 = _storage._copy_722c8d56560652(value_612, False)
                                                                                _stmt_stack[-1].append(value_613)
                                                                                value_614 = _Cell(value_613)
                                                                                _stmt_stack[-1].append(value_614)
                                                                                value_615 = "restart"
                                                                                value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_615,))
                                                                                _stmt_stack[-1].append(value_616)
                                                                                value_617 = _Cell(value_616)
                                                                                _stmt_stack[-1].append(value_617)
                                                                                value_618 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_614, value_617)
                                                                                _stmt_stack[-1].append(value_618)
                                                                                local_t2p_l33119_63bd656e32_618 = value_618
                                                                                _roots.scopes[-1].append(local_t2p_l33119_63bd656e32_618)
                                                                            with _roots.heap.statement_context:
                                                                                value_620 = local_t2p_l33118_1a637efee8_610
                                                                                value_621 = _storage._copy_722c8d56560652(value_620, False)
                                                                                _stmt_stack[-1].append(value_621)
                                                                                value_622 = _Cell(value_621)
                                                                                _stmt_stack[-1].append(value_622)
                                                                                value_623 = local_t2p_l33119_63bd656e32_618
                                                                                value_624 = _storage._copy_722c8d56560652(value_623, False)
                                                                                _stmt_stack[-1].append(value_624)
                                                                                value_625 = _Cell(value_624)
                                                                                _stmt_stack[-1].append(value_625)
                                                                                value_626 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_622, value_625)
                                                                                _stmt_stack[-1].append(value_626)
                                                                                local_t2p_l33120_f4b3e5e990_626 = value_626
                                                                                _roots.scopes[-1].append(local_t2p_l33120_f4b3e5e990_626)
                                                                            value_628 = local_t2p_l33120_f4b3e5e990_626
                                                                            value_629 = _storage._copy_722c8d56560652(value_628, False)
                                                                            _stmt_stack[-1].append(value_629)
                                                                            value_630 = _Cell(value_629)
                                                                            _stmt_stack[-1].append(value_630)
                                                                            value_631 = local_t2p_l33118_1a637efee8_610
                                                                            value_632 = _storage._copy_722c8d56560652(value_631, False)
                                                                            _stmt_stack[-1].append(value_632)
                                                                            value_633 = _Cell(value_632)
                                                                            _stmt_stack[-1].append(value_633)
                                                                            value_634 = local_t2p_l33119_63bd656e32_618
                                                                            value_635 = _storage._copy_722c8d56560652(value_634, False)
                                                                            _stmt_stack[-1].append(value_635)
                                                                            value_636 = _Cell(value_635)
                                                                            _stmt_stack[-1].append(value_636)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_637 = local_t2p_l33073_b1e9a81840_8.get()
                                                                                    _stmt_stack[-1].append(value_637)
                                                                                    value_638 = _Cell(value_637)
                                                                                    _stmt_stack[-1].append(value_638)
                                                                                    value_639 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_638)
                                                                                    _stmt_stack[-1].append(value_639)
                                                                                    value_640 = _Cell(value_639)
                                                                                    _stmt_stack[-1].append(value_640)
                                                                                    value_641 = _roots.keep(_Vector([value_640], 1))
                                                                                    local_t2p_l33121_85b3edfdc5_641 = _roots.bind(_Cell(value_641))
                                                                                value_643 = _roots.keep(local_t2p_l33121_85b3edfdc5_641)
                                                                                value_644 = value_643
                                                                            value_645 = _Cell(value_644)
                                                                            _stmt_stack[-1].append(value_645)
                                                                            value_646 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_630, value_633, value_636, value_645)
                                                                            _stmt_stack[-1].append(value_646)
                                                                            value_647 = value_646
                                                    with _roots.heap.statement_context:
                                                        value_648 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_648)
                                                        raise _Return(value_648)
                                        value_362()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_649 = local_t2p_l33088_107fb85dd2_201
                                    value_650 = value_649 <= 3
                                    if value_650:
                                        def value_651():
                                            nonlocal local_t2p_l33088_107fb85dd2_201
                                            with _roots.heap.statement_context:
                                                with _roots.heap.statement_context:
                                                    value_652 = local_t2p_l33069_93f32a2c05_1.get()
                                                    _stmt_stack[-1].append(value_652)
                                                    value_653 = _storage._copy_722c8d56560652(value_652, False)
                                                    _stmt_stack[-1].append(value_653)
                                                    value_654 = _Cell(value_653)
                                                    _stmt_stack[-1].append(value_654)
                                                    value_655 = _Cell("phase")
                                                    _stmt_stack[-1].append(value_655)
                                                    value_656 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_654, value_655)
                                                    _stmt_stack[-1].append(value_656)
                                                    value_657 = _Cell(value_656)
                                                    _stmt_stack[-1].append(value_657)
                                                    value_658 = _Cell("reportFrame")
                                                    _stmt_stack[-1].append(value_658)
                                                    value_659 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_657, value_658)
                                                    _stmt_stack[-1].append(value_659)
                                                    value_660 = _Cell(value_659)
                                                    _stmt_stack[-1].append(value_660)
                                                    value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    _stmt_stack[-1].append(value_661)
                                                    value_662 = _Cell(value_661)
                                                    _stmt_stack[-1].append(value_662)
                                                    value_663 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_660, value_662)
                                                    value_664 = value_663
                                                    value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_664,))
                                                    _stmt_stack[-1].append(value_665)
                                                    value_666 = _Cell(value_665)
                                                    _stmt_stack[-1].append(value_666)
                                                    value_667 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_666)
                                                    if value_667:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_668 = local_t2p_l33069_93f32a2c05_1.get()
                                                                    value_669 = _storage._copy_722c8d56560652(value_668, False)
                                                                    local_t2p_l33122_898a7a82c0_669 = value_669
                                                                    _roots.scopes[-1].append(local_t2p_l33122_898a7a82c0_669)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_671 = "phase"
                                                                    value_672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_671,))
                                                                    local_t2p_l33123_f9583065a3_672 = value_672
                                                                    _roots.scopes[-1].append(local_t2p_l33123_f9583065a3_672)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_674 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                                                _stmt_stack[-1].append(value_674)
                                                                                local_t2p_l33124_a2d8052523_674 = value_674
                                                                                _roots.scopes[-1].append(local_t2p_l33124_a2d8052523_674)
                                                                            with _roots.heap.statement_context:
                                                                                value_676 = local_t2p_l33124_a2d8052523_674
                                                                                value_677 = _storage._copy_722c8d56560652(value_676, False)
                                                                                _stmt_stack[-1].append(value_677)
                                                                                value_678 = _Cell(value_677)
                                                                                _stmt_stack[-1].append(value_678)
                                                                                value_679 = local_t2p_l33069_93f32a2c05_1.get()
                                                                                _stmt_stack[-1].append(value_679)
                                                                                value_680 = _storage._copy_722c8d56560652(value_679, False)
                                                                                _stmt_stack[-1].append(value_680)
                                                                                value_681 = _Cell(value_680)
                                                                                _stmt_stack[-1].append(value_681)
                                                                                value_682 = _Cell("phase")
                                                                                _stmt_stack[-1].append(value_682)
                                                                                value_683 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_681, value_682)
                                                                                _stmt_stack[-1].append(value_683)
                                                                                value_684 = _Cell(value_683)
                                                                                _stmt_stack[-1].append(value_684)
                                                                                value_685 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_678, value_684)
                                                                            with _roots.heap.statement_context:
                                                                                value_686 = local_t2p_l33124_a2d8052523_674
                                                                                value_687 = _storage._copy_722c8d56560652(value_686, False)
                                                                                _stmt_stack[-1].append(value_687)
                                                                                value_688 = _Cell(value_687)
                                                                                _stmt_stack[-1].append(value_688)
                                                                                value_689 = _Cell("reportFrame")
                                                                                _stmt_stack[-1].append(value_689)
                                                                                value_690 = local_t2p_l33073_b1e9a81840_8.get()
                                                                                _stmt_stack[-1].append(value_690)
                                                                                value_691 = _Cell(value_690)
                                                                                _stmt_stack[-1].append(value_691)
                                                                                value_692 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_691)
                                                                                _stmt_stack[-1].append(value_692)
                                                                                value_693 = _Cell(value_692)
                                                                                _stmt_stack[-1].append(value_693)
                                                                                value_694 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_688, value_689, value_693)
                                                                            value_695 = local_t2p_l33124_a2d8052523_674
                                                                            value_696 = _storage._copy_722c8d56560652(value_695, False)
                                                                            _stmt_stack[-1].append(value_696)
                                                                            value_697 = value_696
                                                                        local_t2p_l33125_c125179102_697 = value_697
                                                                        _roots.scopes[-1].append(local_t2p_l33125_c125179102_697)
                                                                    with _roots.heap.statement_context:
                                                                        value_699 = local_t2p_l33122_898a7a82c0_669
                                                                        value_700 = _storage._copy_722c8d56560652(value_699, False)
                                                                        _stmt_stack[-1].append(value_700)
                                                                        value_701 = _Cell(value_700)
                                                                        _stmt_stack[-1].append(value_701)
                                                                        value_702 = local_t2p_l33123_f9583065a3_672
                                                                        value_703 = _storage._copy_722c8d56560652(value_702, False)
                                                                        _stmt_stack[-1].append(value_703)
                                                                        value_704 = _Cell(value_703)
                                                                        _stmt_stack[-1].append(value_704)
                                                                        value_705 = local_t2p_l33125_c125179102_697
                                                                        value_706 = _storage._copy_722c8d56560652(value_705, False)
                                                                        _stmt_stack[-1].append(value_706)
                                                                        value_707 = _Cell(value_706)
                                                                        _stmt_stack[-1].append(value_707)
                                                                        value_708 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_708)
                                                                        value_709 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_701, value_704, value_707, value_708)
                                                                    value_710 = local_t2p_l33125_c125179102_697
                                                                    value_711 = _storage._copy_722c8d56560652(value_710, False)
                                                                    _stmt_stack[-1].append(value_711)
                                                                    value_712 = value_711
                                                                value_713 = _roots.keep(value_712)
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_714 = local_t2p_l33069_93f32a2c05_1.get()
                                                                            _stmt_stack[-1].append(value_714)
                                                                            value_715 = _storage._copy_722c8d56560652(value_714, False)
                                                                            _stmt_stack[-1].append(value_715)
                                                                            value_716 = _Cell(value_715)
                                                                            _stmt_stack[-1].append(value_716)
                                                                            value_717 = _Cell("phase")
                                                                            _stmt_stack[-1].append(value_717)
                                                                            value_718 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_716, value_717)
                                                                            _stmt_stack[-1].append(value_718)
                                                                            value_719 = _Cell(value_718)
                                                                            _stmt_stack[-1].append(value_719)
                                                                            value_720 = _Cell("frames")
                                                                            _stmt_stack[-1].append(value_720)
                                                                            value_721 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_719, value_720)
                                                                            _stmt_stack[-1].append(value_721)
                                                                            local_t2p_l33126_db94209e90_721 = value_721
                                                                            _roots.scopes[-1].append(local_t2p_l33126_db94209e90_721)
                                                                        with _roots.heap.statement_context:
                                                                            value_723 = local_t2p_l33126_db94209e90_721
                                                                            value_724 = _storage._copy_722c8d56560652(value_723, False)
                                                                            _stmt_stack[-1].append(value_724)
                                                                            value_725 = _Cell(value_724)
                                                                            _stmt_stack[-1].append(value_725)
                                                                            value_726 = "at"
                                                                            value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_726,))
                                                                            _stmt_stack[-1].append(value_727)
                                                                            value_728 = _Cell(value_727)
                                                                            _stmt_stack[-1].append(value_728)
                                                                            value_729 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_725, value_728)
                                                                            _stmt_stack[-1].append(value_729)
                                                                            local_t2p_l33127_06a8bc838f_729 = value_729
                                                                            _roots.scopes[-1].append(local_t2p_l33127_06a8bc838f_729)
                                                                        with _roots.heap.statement_context:
                                                                            value_731 = local_t2p_l33126_db94209e90_721
                                                                            value_732 = _storage._copy_722c8d56560652(value_731, False)
                                                                            _stmt_stack[-1].append(value_732)
                                                                            value_733 = _Cell(value_732)
                                                                            _stmt_stack[-1].append(value_733)
                                                                            value_734 = local_t2p_l33127_06a8bc838f_729
                                                                            value_735 = _storage._copy_722c8d56560652(value_734, False)
                                                                            _stmt_stack[-1].append(value_735)
                                                                            value_736 = _Cell(value_735)
                                                                            _stmt_stack[-1].append(value_736)
                                                                            value_737 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_733, value_736)
                                                                            _stmt_stack[-1].append(value_737)
                                                                            local_t2p_l33128_72764658cb_737 = value_737
                                                                            _roots.scopes[-1].append(local_t2p_l33128_72764658cb_737)
                                                                        value_739 = local_t2p_l33128_72764658cb_737
                                                                        value_740 = _storage._copy_722c8d56560652(value_739, False)
                                                                        _stmt_stack[-1].append(value_740)
                                                                        value_741 = _Cell(value_740)
                                                                        _stmt_stack[-1].append(value_741)
                                                                        value_742 = local_t2p_l33126_db94209e90_721
                                                                        value_743 = _storage._copy_722c8d56560652(value_742, False)
                                                                        _stmt_stack[-1].append(value_743)
                                                                        value_744 = _Cell(value_743)
                                                                        _stmt_stack[-1].append(value_744)
                                                                        value_745 = local_t2p_l33127_06a8bc838f_729
                                                                        value_746 = _storage._copy_722c8d56560652(value_745, False)
                                                                        _stmt_stack[-1].append(value_746)
                                                                        value_747 = _Cell(value_746)
                                                                        _stmt_stack[-1].append(value_747)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_748 = 1.0
                                                                                value_749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_748,))
                                                                                _stmt_stack[-1].append(value_749)
                                                                                value_750 = _Cell(value_749)
                                                                                _stmt_stack[-1].append(value_750)
                                                                                value_751 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_750)
                                                                                _stmt_stack[-1].append(value_751)
                                                                                value_752 = _Cell(value_751)
                                                                                _stmt_stack[-1].append(value_752)
                                                                                value_753 = _roots.keep(_Vector([value_752], 1))
                                                                                local_t2p_l33129_67484c8799_753 = _roots.bind(_Cell(value_753))
                                                                            value_755 = _roots.keep(local_t2p_l33129_67484c8799_753)
                                                                            value_756 = value_755
                                                                        value_757 = _Cell(value_756)
                                                                        _stmt_stack[-1].append(value_757)
                                                                        value_758 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_741, value_744, value_747, value_757)
                                                                        _stmt_stack[-1].append(value_758)
                                                                        value_759 = value_758
                                                                    value_760 = _Cell(value_759)
                                                                    _stmt_stack[-1].append(value_760)
                                                                    value_761 = local_t2p_l33073_b1e9a81840_8.get()
                                                                    _stmt_stack[-1].append(value_761)
                                                                    value_762 = _Cell(value_761)
                                                                    _stmt_stack[-1].append(value_762)
                                                                    value_763 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_762)
                                                                    _stmt_stack[-1].append(value_763)
                                                                    value_764 = _Cell(value_763)
                                                                    _stmt_stack[-1].append(value_764)
                                                                    value_765 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_760, value_764)
                                                                    value_766 = value_765
                                                                    value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_766,))
                                                                    _stmt_stack[-1].append(value_767)
                                                                    local_t2p_l33130_e7c38af1be_767 = value_767
                                                                    _roots.scopes[-1].append(local_t2p_l33130_e7c38af1be_767)
                                                                value_769 = local_t2p_l33130_e7c38af1be_767
                                                                value_770 = _storage._copy_722c8d56560652(value_769, False)
                                                                _stmt_stack[-1].append(value_770)
                                                                value_771 = _Cell(value_770)
                                                                _stmt_stack[-1].append(value_771)
                                                                value_772 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_771)
                                                                if value_772:
                                                                    value_774 = _Cell("packages_client_ui_primitives_src_client_ongoingLoaderClock_ts:1640")
                                                                    _stmt_stack[-1].append(value_774)
                                                                    value_775 = _Cell("reportedOnLateFrame")
                                                                    _stmt_stack[-1].append(value_775)
                                                                    value_776 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_776)
                                                                    value_777 = _Cell("")
                                                                    _stmt_stack[-1].append(value_777)
                                                                    value_778 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_778)
                                                                    value_779 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_779)
                                                                    def value_780():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn_packages_client_ui_primitives_src_client_c31aead9b2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_780()
                                                                        return _Function(fn_packages_client_ui_primitives_src_client_c31aead9b2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_c31aead9b2), (state, ))
                                                                    value_781 = _roots.keep(value_780())
                                                                    value_782 = _Cell(value_781)
                                                                    _stmt_stack[-1].append(value_782)
                                                                    value_783 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_774, value_775, value_776, value_777, value_778, value_779, value_782)
                                                                    _stmt_stack[-1].append(value_783)
                                                                    value_784 = _Cell(value_783)
                                                                    _stmt_stack[-1].append(value_784)
                                                                    value_785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_785)
                                                                    value_786 = _Cell(value_785)
                                                                    _stmt_stack[-1].append(value_786)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_787 = local_t2p_l33069_93f32a2c05_1.get()
                                                                            _stmt_stack[-1].append(value_787)
                                                                            value_788 = _storage._copy_722c8d56560652(value_787, False)
                                                                            _stmt_stack[-1].append(value_788)
                                                                            value_789 = _Cell(value_788)
                                                                            _stmt_stack[-1].append(value_789)
                                                                            value_790 = _Cell("phase")
                                                                            _stmt_stack[-1].append(value_790)
                                                                            value_791 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_789, value_790)
                                                                            _stmt_stack[-1].append(value_791)
                                                                            value_792 = _Cell(value_791)
                                                                            _stmt_stack[-1].append(value_792)
                                                                            value_793 = _Cell("frames")
                                                                            _stmt_stack[-1].append(value_793)
                                                                            value_794 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_792, value_793)
                                                                            _stmt_stack[-1].append(value_794)
                                                                            value_795 = _Cell(value_794)
                                                                            _stmt_stack[-1].append(value_795)
                                                                            value_796 = local_t2p_l33073_b1e9a81840_8.get()
                                                                            _stmt_stack[-1].append(value_796)
                                                                            value_797 = _Cell(value_796)
                                                                            _stmt_stack[-1].append(value_797)
                                                                            value_798 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_797)
                                                                            _stmt_stack[-1].append(value_798)
                                                                            value_799 = _Cell(value_798)
                                                                            _stmt_stack[-1].append(value_799)
                                                                            value_800 = _roots.keep(_Vector([value_795, value_799], 2))
                                                                            local_t2p_l33131_cd4afd83b0_800 = _roots.bind(_Cell(value_800))
                                                                        value_802 = _roots.keep(local_t2p_l33131_cd4afd83b0_800)
                                                                        value_803 = value_802
                                                                    value_804 = _Cell(value_803)
                                                                    _stmt_stack[-1].append(value_804)
                                                                    value_805 = _Cell("reportedOnLateFrame")
                                                                    _stmt_stack[-1].append(value_805)
                                                                    value_806 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_806)
                                                                    value_807 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_784, value_786, value_804, value_805, value_806)
                                                                    _stmt_stack[-1].append(value_807)
                                                                    value_773 = value_807
                                                                else:
                                                                    value_808 = local_t2p_l33130_e7c38af1be_767
                                                                    value_809 = _storage._copy_722c8d56560652(value_808, False)
                                                                    _stmt_stack[-1].append(value_809)
                                                                    value_773 = value_809
                                                                value_810 = _roots.keep(value_773)
                                                            value_811 = _Cell(value_810)
                                                            _stmt_stack[-1].append(value_811)
                                                            value_812 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_811)
                                                            if value_812:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_813 = local_t2p_l33069_93f32a2c05_1.get()
                                                                            value_814 = _storage._copy_722c8d56560652(value_813, False)
                                                                            local_t2p_l33132_6b7f628166_814 = value_814
                                                                            _roots.scopes[-1].append(local_t2p_l33132_6b7f628166_814)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_816 = local_t2p_l33132_6b7f628166_814
                                                                            value_817 = _storage._copy_722c8d56560652(value_816, False)
                                                                            _stmt_stack[-1].append(value_817)
                                                                            value_818 = _Cell(value_817)
                                                                            _stmt_stack[-1].append(value_818)
                                                                            value_819 = "restart"
                                                                            value_820 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_819,))
                                                                            _stmt_stack[-1].append(value_820)
                                                                            value_821 = _Cell(value_820)
                                                                            _stmt_stack[-1].append(value_821)
                                                                            value_822 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_818, value_821)
                                                                            _stmt_stack[-1].append(value_822)
                                                                            local_t2p_l33133_f2b022f6ab_822 = value_822
                                                                            _roots.scopes[-1].append(local_t2p_l33133_f2b022f6ab_822)
                                                                        with _roots.heap.statement_context:
                                                                            value_824 = local_t2p_l33132_6b7f628166_814
                                                                            value_825 = _storage._copy_722c8d56560652(value_824, False)
                                                                            _stmt_stack[-1].append(value_825)
                                                                            value_826 = _Cell(value_825)
                                                                            _stmt_stack[-1].append(value_826)
                                                                            value_827 = local_t2p_l33133_f2b022f6ab_822
                                                                            value_828 = _storage._copy_722c8d56560652(value_827, False)
                                                                            _stmt_stack[-1].append(value_828)
                                                                            value_829 = _Cell(value_828)
                                                                            _stmt_stack[-1].append(value_829)
                                                                            value_830 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_826, value_829)
                                                                            _stmt_stack[-1].append(value_830)
                                                                            local_t2p_l33134_291e1d383c_830 = value_830
                                                                            _roots.scopes[-1].append(local_t2p_l33134_291e1d383c_830)
                                                                        value_832 = local_t2p_l33134_291e1d383c_830
                                                                        value_833 = _storage._copy_722c8d56560652(value_832, False)
                                                                        _stmt_stack[-1].append(value_833)
                                                                        value_834 = _Cell(value_833)
                                                                        _stmt_stack[-1].append(value_834)
                                                                        value_835 = local_t2p_l33132_6b7f628166_814
                                                                        value_836 = _storage._copy_722c8d56560652(value_835, False)
                                                                        _stmt_stack[-1].append(value_836)
                                                                        value_837 = _Cell(value_836)
                                                                        _stmt_stack[-1].append(value_837)
                                                                        value_838 = local_t2p_l33133_f2b022f6ab_822
                                                                        value_839 = _storage._copy_722c8d56560652(value_838, False)
                                                                        _stmt_stack[-1].append(value_839)
                                                                        value_840 = _Cell(value_839)
                                                                        _stmt_stack[-1].append(value_840)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_841 = local_t2p_l33073_b1e9a81840_8.get()
                                                                                _stmt_stack[-1].append(value_841)
                                                                                value_842 = _Cell(value_841)
                                                                                _stmt_stack[-1].append(value_842)
                                                                                value_843 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_842)
                                                                                _stmt_stack[-1].append(value_843)
                                                                                value_844 = _Cell(value_843)
                                                                                _stmt_stack[-1].append(value_844)
                                                                                value_845 = _roots.keep(_Vector([value_844], 1))
                                                                                local_t2p_l33135_4df49450d1_845 = _roots.bind(_Cell(value_845))
                                                                            value_847 = _roots.keep(local_t2p_l33135_4df49450d1_845)
                                                                            value_848 = value_847
                                                                        value_849 = _Cell(value_848)
                                                                        _stmt_stack[-1].append(value_849)
                                                                        value_850 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_834, value_837, value_840, value_849)
                                                                        _stmt_stack[-1].append(value_850)
                                                                        value_851 = value_850
                                                            else:
                                                                pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_852 = local_t2p_l33073_b1e9a81840_8.get()
                                                            _stmt_stack[-1].append(value_852)
                                                            value_853 = _Cell(value_852)
                                                            _stmt_stack[-1].append(value_853)
                                                            value_854 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_853)
                                                            _stmt_stack[-1].append(value_854)
                                                            value_855 = _Cell(value_854)
                                                            _stmt_stack[-1].append(value_855)
                                                            value_856 = local_t2p_l33069_93f32a2c05_1.get()
                                                            _stmt_stack[-1].append(value_856)
                                                            value_857 = _storage._copy_722c8d56560652(value_856, False)
                                                            _stmt_stack[-1].append(value_857)
                                                            value_858 = _Cell(value_857)
                                                            _stmt_stack[-1].append(value_858)
                                                            value_859 = _Cell("phase")
                                                            _stmt_stack[-1].append(value_859)
                                                            value_860 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_858, value_859)
                                                            _stmt_stack[-1].append(value_860)
                                                            value_861 = _Cell(value_860)
                                                            _stmt_stack[-1].append(value_861)
                                                            value_862 = _Cell("reportFrame")
                                                            _stmt_stack[-1].append(value_862)
                                                            value_863 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_861, value_862)
                                                            _stmt_stack[-1].append(value_863)
                                                            value_864 = _Cell(value_863)
                                                            _stmt_stack[-1].append(value_864)
                                                            value_865 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_855, value_864)
                                                            value_866 = not (value_865)
                                                            value_867 = value_866
                                                            value_868 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_867,))
                                                            _stmt_stack[-1].append(value_868)
                                                            value_869 = _Cell(value_868)
                                                            _stmt_stack[-1].append(value_869)
                                                            value_870 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_869)
                                                            if value_870:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_871 = local_t2p_l33069_93f32a2c05_1.get()
                                                                            value_872 = _storage._copy_722c8d56560652(value_871, False)
                                                                            local_t2p_l33136_81444e2b57_872 = value_872
                                                                            _roots.scopes[-1].append(local_t2p_l33136_81444e2b57_872)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_874 = local_t2p_l33136_81444e2b57_872
                                                                            value_875 = _storage._copy_722c8d56560652(value_874, False)
                                                                            _stmt_stack[-1].append(value_875)
                                                                            value_876 = _Cell(value_875)
                                                                            _stmt_stack[-1].append(value_876)
                                                                            value_877 = "restart"
                                                                            value_878 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_877,))
                                                                            _stmt_stack[-1].append(value_878)
                                                                            value_879 = _Cell(value_878)
                                                                            _stmt_stack[-1].append(value_879)
                                                                            value_880 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_876, value_879)
                                                                            _stmt_stack[-1].append(value_880)
                                                                            local_t2p_l33137_9a5559d3ca_880 = value_880
                                                                            _roots.scopes[-1].append(local_t2p_l33137_9a5559d3ca_880)
                                                                        with _roots.heap.statement_context:
                                                                            value_882 = local_t2p_l33136_81444e2b57_872
                                                                            value_883 = _storage._copy_722c8d56560652(value_882, False)
                                                                            _stmt_stack[-1].append(value_883)
                                                                            value_884 = _Cell(value_883)
                                                                            _stmt_stack[-1].append(value_884)
                                                                            value_885 = local_t2p_l33137_9a5559d3ca_880
                                                                            value_886 = _storage._copy_722c8d56560652(value_885, False)
                                                                            _stmt_stack[-1].append(value_886)
                                                                            value_887 = _Cell(value_886)
                                                                            _stmt_stack[-1].append(value_887)
                                                                            value_888 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_884, value_887)
                                                                            _stmt_stack[-1].append(value_888)
                                                                            local_t2p_l33138_6edeec52a6_888 = value_888
                                                                            _roots.scopes[-1].append(local_t2p_l33138_6edeec52a6_888)
                                                                        value_890 = local_t2p_l33138_6edeec52a6_888
                                                                        value_891 = _storage._copy_722c8d56560652(value_890, False)
                                                                        _stmt_stack[-1].append(value_891)
                                                                        value_892 = _Cell(value_891)
                                                                        _stmt_stack[-1].append(value_892)
                                                                        value_893 = local_t2p_l33136_81444e2b57_872
                                                                        value_894 = _storage._copy_722c8d56560652(value_893, False)
                                                                        _stmt_stack[-1].append(value_894)
                                                                        value_895 = _Cell(value_894)
                                                                        _stmt_stack[-1].append(value_895)
                                                                        value_896 = local_t2p_l33137_9a5559d3ca_880
                                                                        value_897 = _storage._copy_722c8d56560652(value_896, False)
                                                                        _stmt_stack[-1].append(value_897)
                                                                        value_898 = _Cell(value_897)
                                                                        _stmt_stack[-1].append(value_898)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_899 = local_t2p_l33073_b1e9a81840_8.get()
                                                                                _stmt_stack[-1].append(value_899)
                                                                                value_900 = _Cell(value_899)
                                                                                _stmt_stack[-1].append(value_900)
                                                                                value_901 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_900)
                                                                                _stmt_stack[-1].append(value_901)
                                                                                value_902 = _Cell(value_901)
                                                                                _stmt_stack[-1].append(value_902)
                                                                                value_903 = _roots.keep(_Vector([value_902], 1))
                                                                                local_t2p_l33139_b97d210046_903 = _roots.bind(_Cell(value_903))
                                                                            value_905 = _roots.keep(local_t2p_l33139_b97d210046_903)
                                                                            value_906 = value_905
                                                                        value_907 = _Cell(value_906)
                                                                        _stmt_stack[-1].append(value_907)
                                                                        value_908 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_892, value_895, value_898, value_907)
                                                                        _stmt_stack[-1].append(value_908)
                                                                        value_909 = value_908
                                                            else:
                                                                pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_910)
                                                    raise _Return(value_910)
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
                                        value_651()
                                    else:
                                        pass
                            except _Thrown as value_204:
                                if value_204.type_key == "_exception_11efafe1fea7bd":
                                    with _roots.heap.scope_context:
                                        local_t2p_l33140_f6ca8fbde1_910 = _roots.bind(_Cell(value_204.value))
                                else:
                                    raise
                        except BaseException as value_204:
                            value_203 = value_204
                        if not isinstance(value_203, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_203):
                                    pass
                            except BaseException as value_204:
                                value_203 = value_204
                        if value_203 is not None:
                            raise value_203
            _stmt_stack.append([])
            try:
                value_912 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_912)
                raise _Return(value_912)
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

def fn_packages_client_ui_primitives_src_client_cc5c4541f6(state, local_t2p_l33141_9ec4c62214_0, local_t2p_l33142_38ea987748_1, local_t2p_l33143_9318b6aafd_2, local_t2p_l33144_a5b3bb42cb_3, local_t2p_l33145_c9035dc3ea_4, local_t2p_l33146_4735f4f6ff_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_cc5c4541f6"
    with state._heap.frame(state, (local_t2p_l33141_9ec4c62214_0, local_t2p_l33142_38ea987748_1, local_t2p_l33143_9318b6aafd_2, local_t2p_l33144_a5b3bb42cb_3, local_t2p_l33145_c9035dc3ea_4, local_t2p_l33146_4735f4f6ff_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l33141_9ec4c62214_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l33142_38ea987748_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l33146_4735f4f6ff_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l33143_9318b6aafd_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l33144_a5b3bb42cb_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_packages_client_ui_primitives_src_client_858dedd1a5(state, value_8, value_11, value_13, value_16, value_19)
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

_linked_fn_packages_client_ui_primitives_src_client_eb009ddcb0 = False
def fn_packages_client_ui_primitives_src_client_eb009ddcb0(state, local_t2p_l33147_671592113f_0, local_t2p_l33148_b315a5130b_1, local_t2p_l33149_b428edd477_2, local_t2p_l33150_eb5a9428d0_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_eb009ddcb0"
    global _linked_fn_packages_client_ui_primitives_src_client_eb009ddcb0, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_eb009ddcb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_eb009ddcb0 = True
    with state._heap.frame(state, (local_t2p_l33147_671592113f_0, local_t2p_l33148_b315a5130b_1, local_t2p_l33149_b428edd477_2, local_t2p_l33150_eb5a9428d0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("element")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_7, value_8, value_10)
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
                value_12 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("anchorFrame")
                _stmt_stack[-1].append(value_15)
                value_16 = 0.0
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_14, value_15, value_18)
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
                value_20 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("sampleFrame")
                _stmt_stack[-1].append(value_23)
                value_24 = 0.0
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_22, value_23, value_26)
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
                value_28 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("interrupted")
                _stmt_stack[-1].append(value_31)
                value_32 = False
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_30, value_31, value_34)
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
                value_36 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("phase")
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l33151_adac6e96a1_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l33151_adac6e96a1_40)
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
                        value_42 = local_t2p_l33151_adac6e96a1_40
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("kind")
                        _stmt_stack[-1].append(value_45)
                        value_46 = "creating"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, value_45, value_48)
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
                    value_50 = local_t2p_l33151_adac6e96a1_40
                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_38, value_39, value_53)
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
                value_55 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("sample")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(1.0)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l33147_671592113f_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_packages_client_ui_primitives_src_client_12e7549710(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _storage._copy_722c8d56560652(value_72, True)
                        value_74 = _Cell(value_73)
                        return value_69(value_71, value_74)
                    return _Function(fn_packages_client_ui_primitives_src_client_12e7549710, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_12e7549710), (state, capture0, capture1,))
                value_75 = _roots.keep(value_69(value_65, value_68))
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_59, value_60, value_61, value_62, value_63, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_57, value_58, value_78)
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
                value_80 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _storage._copy_722c8d56560652(value_80, False)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("onCancel")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(0.0)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(False)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(True)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l33147_671592113f_0.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _storage._copy_722c8d56560652(value_91, False)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                def value_94(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_packages_client_ui_primitives_src_client_818009e86e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_95 = capture0.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture1.get()
                        value_98 = _storage._copy_722c8d56560652(value_97, True)
                        value_99 = _Cell(value_98)
                        return value_94(value_96, value_99)
                    return _Function(fn_packages_client_ui_primitives_src_client_818009e86e, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_818009e86e), (state, capture0, capture1,))
                value_100 = _roots.keep(value_94(value_90, value_93))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_84, value_85, value_86, value_87, value_88, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_82, value_83, value_103)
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
                value_105 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _storage._copy_722c8d56560652(value_105, False)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("onStart")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(0.0)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(False)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l33147_671592113f_0.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l33148_b315a5130b_1.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _storage._copy_722c8d56560652(value_116, False)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                def value_119(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_packages_client_ui_primitives_src_client_cc5c4541f6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_120 = capture0.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture1.get()
                        value_123 = _storage._copy_722c8d56560652(value_122, True)
                        value_124 = _Cell(value_123)
                        return value_119(value_121, value_124)
                    return _Function(fn_packages_client_ui_primitives_src_client_cc5c4541f6, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_cc5c4541f6), (state, capture0, capture1,))
                value_125 = _roots.keep(value_119(value_115, value_118))
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_109, value_110, value_111, value_112, value_113, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_107, value_108, value_128)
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
                    try:
                        value_130 = local_t2p_l33148_b315a5130b_1.get()
                        value_131 = _storage._copy_722c8d56560652(value_130, False)
                        local_t2p_l33152_5faf280685_131 = value_131
                        _roots.scopes[-1].append(local_t2p_l33152_5faf280685_131)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_133 = "element"
                        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                        local_t2p_l33153_4fbd12df7f_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l33153_4fbd12df7f_134)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_136 = local_t2p_l33149_b428edd477_2.get()
                            value_137 = _storage._copy_722c8d56560652(value_136, False)
                            local_t2p_l33154_009329a580_137 = value_137
                            _roots.scopes[-1].append(local_t2p_l33154_009329a580_137)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_139 = local_t2p_l33152_5faf280685_131
                            value_140 = _storage._copy_722c8d56560652(value_139, False)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l33153_4fbd12df7f_134
                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l33154_009329a580_137
                            value_146 = _storage._copy_722c8d56560652(value_145, False)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(True)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_141, value_144, value_147, value_148)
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
                        value_150 = local_t2p_l33154_009329a580_137
                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                        _stmt_stack[-1].append(value_151)
                        value_152 = value_151
                    value_153 = _roots.keep(value_152)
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
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_154)
                return value_154
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_829b010d8e = False
def fn_packages_client_ui_primitives_src_client_829b010d8e(state, local_t2p_l33155_1ef5d81829_0, local_t2p_l33156_29512bffc1_1, local_t2p_l33157_23e73d882a_2, local_t2p_l33158_99c852a411_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_829b010d8e"
    global _linked_fn_packages_client_ui_primitives_src_client_829b010d8e, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_829b010d8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_829b010d8e = True
    with state._heap.frame(state, (local_t2p_l33155_1ef5d81829_0, local_t2p_l33156_29512bffc1_1, local_t2p_l33157_23e73d882a_2, local_t2p_l33158_99c852a411_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33155_1ef5d81829_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l33156_29512bffc1_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l33157_23e73d882a_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l33158_99c852a411_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_eb009ddcb0(state, value_6, value_9, value_14, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

def fn_packages_client_ui_primitives_src_client_7ff51060d5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7ff51060d5"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_81a645d2b9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_ui_primitives_src_client_0cb2e8b5a0(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0cb2e8b5a0"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_10ba8e6f72.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_36a977d2c0 = False
def fn_packages_client_ui_primitives_src_client_36a977d2c0(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_36a977d2c0"
    global _linked_fn_packages_client_ui_primitives_src_client_36a977d2c0, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_36a977d2c0:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_36a977d2c0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_81a645d2b9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_47efc6a77a(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_ui_primitives_src_client_47efc6a77a, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_47efc6a77a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_8c2701e277(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_ui_primitives_src_client_8c2701e277, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_8c2701e277), (state, ))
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
                value_10 = state.global_packages_client_ui_primitives_src_client_81a645d2b9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_25a210a271(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_ui_primitives_src_client_25a210a271, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_25a210a271), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_7511e8968a(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_ui_primitives_src_client_7511e8968a, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_7511e8968a), (state, ))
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

_linked_fn_packages_client_ui_primitives_src_client_70be01ff05 = False
def fn_packages_client_ui_primitives_src_client_70be01ff05(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_70be01ff05"
    global _linked_fn_packages_client_ui_primitives_src_client_70be01ff05, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_70be01ff05:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_70be01ff05 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("LOADER_PERIOD_MS")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_e38a2ea0f4 = False
def fn_packages_client_ui_primitives_src_client_e38a2ea0f4(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e38a2ea0f4"
    global _linked_fn_packages_client_ui_primitives_src_client_e38a2ea0f4, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_e38a2ea0f4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_e38a2ea0f4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("PHASE_PROPERTY")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_12dc7a6e00 = False
def fn_packages_client_ui_primitives_src_client_12dc7a6e00(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_12dc7a6e00"
    global _linked_fn_packages_client_ui_primitives_src_client_12dc7a6e00, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_12dc7a6e00:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_12dc7a6e00 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("RESTART_ATTRIBUTE")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_5ef50fd742 = False
def fn_packages_client_ui_primitives_src_client_5ef50fd742(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5ef50fd742"
    global _linked_fn_packages_client_ui_primitives_src_client_5ef50fd742, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_5ef50fd742:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_5ef50fd742 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("CREATION_START_WINDOW_MS")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_3bb76d8cef = False
def fn_packages_client_ui_primitives_src_client_3bb76d8cef(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3bb76d8cef"
    global _linked_fn_packages_client_ui_primitives_src_client_3bb76d8cef, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_3bb76d8cef:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_3bb76d8cef = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("CADENCE_SAMPLES")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_8b2131fa0c = False
def fn_packages_client_ui_primitives_src_client_8b2131fa0c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8b2131fa0c"
    global _linked_fn_packages_client_ui_primitives_src_client_8b2131fa0c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8b2131fa0c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8b2131fa0c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("MAX_FIRST_FRAME_GAP_RATIO")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_d7f08dcf43 = False
def fn_packages_client_ui_primitives_src_client_d7f08dcf43(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d7f08dcf43"
    global _linked_fn_packages_client_ui_primitives_src_client_d7f08dcf43, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_d7f08dcf43:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_d7f08dcf43 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("FIRST_FRAME_GAP_EPSILON_MS")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_01294e355f = False
def fn_packages_client_ui_primitives_src_client_01294e355f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_01294e355f"
    global _linked_fn_packages_client_ui_primitives_src_client_01294e355f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_01294e355f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_01294e355f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("MAX_REPORT_FRAME_INDEX")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_2aaa274dd2 = False
def fn_packages_client_ui_primitives_src_client_2aaa274dd2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2aaa274dd2"
    global _linked_fn_packages_client_ui_primitives_src_client_2aaa274dd2, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_2aaa274dd2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_2aaa274dd2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("SAME_FRAME_TOLERANCE_MS")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_db77d8cf89 = False
def fn_packages_client_ui_primitives_src_client_db77d8cf89(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_db77d8cf89"
    global _linked_fn_packages_client_ui_primitives_src_client_db77d8cf89, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_db77d8cf89:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_db77d8cf89 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("OngoingLoaderClock")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_packages_client_ui_primitives_src_client_536132affd = False
def fn_packages_client_ui_primitives_src_client_536132affd(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_536132affd"
    global _linked_fn_packages_client_ui_primitives_src_client_536132affd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_536132affd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_536132affd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72906_c17ceccea4_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72906_c17ceccea4_1)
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

def fn_packages_client_ui_primitives_src_client_9b7227975a(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_9b7227975a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_36a977d2c0(state)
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

def fn_packages_client_ui_primitives_src_client_dc16877f9d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_dc16877f9d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_70be01ff05(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_9a8ec84613(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9a8ec84613"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_e38a2ea0f4(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_70f166ff30(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_70f166ff30"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_12dc7a6e00(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_034e0dbfa0(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_034e0dbfa0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_5ef50fd742(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_abbe695640(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_abbe695640"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_3bb76d8cef(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_c2900036d5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c2900036d5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_8b2131fa0c(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_be06c57063(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_be06c57063"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_d7f08dcf43(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_b2774eb4d4(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b2774eb4d4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_01294e355f(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_966481fd15(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_966481fd15"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_2aaa274dd2(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_010e8f37cf(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_010e8f37cf"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_db77d8cf89(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_a3aea5017c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a3aea5017c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_536132affd(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

def fn_packages_client_ui_primitives_src_client_41af0b823d(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_41af0b823d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_9b7227975a(state)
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
