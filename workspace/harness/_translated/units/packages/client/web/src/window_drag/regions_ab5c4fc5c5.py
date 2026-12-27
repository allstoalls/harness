# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_window_drag_regi_e762c4bc32 = False
def fn_packages_client_web_src_window_drag_regi_e762c4bc32(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5):
    "Generated function: fn_packages_client_web_src_window_drag_regi_e762c4bc32"
    global _linked_fn_packages_client_web_src_window_drag_regi_e762c4bc32, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_window_drag_regi_e762c4bc32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_window_drag_regi_e762c4bc32 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l5_b0cb50bf84_4.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("x")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("Ge")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsRelational_357403____dadea94a1a(state, value_8, value_13, value_14)
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l7_cf2c831fd4_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            try:
                                value_19 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_19:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_20 = local_t2p_l7_cf2c831fd4_17.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_21)
                                    if value_22:
                                        def value_23():
                                            with _roots.heap.statement_context:
                                                value_24 = local_t2p_l5_b0cb50bf84_4.get()
                                                _stmt_stack[-1].append(value_24)
                                                value_25 = _Cell(value_24)
                                                _stmt_stack[-1].append(value_25)
                                                value_26 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell(value_26)
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = _Cell("x")
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = _Cell(value_31)
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = _Cell("width")
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_32, value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell(value_34)
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_30, value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell("Lt")
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsRelational_357403____dadea94a1a(state, value_25, value_37, value_38)
                                                value_40 = value_39
                                                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_40,))
                                                _stmt_stack[-1].append(value_41)
                                                local_t2p_l7_cf2c831fd4_17.value = value_41
                                        value_23()
                                    else:
                                        def value_42():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_42()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l7_cf2c831fd4_17.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_44)
                                    if value_45:
                                        def value_46():
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l6_67104717c4_5.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = _Cell("y")
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _Cell(value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell("Ge")
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsRelational_357403____dadea94a1a(state, value_48, value_53, value_54)
                                                value_56 = value_55
                                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_56,))
                                                _stmt_stack[-1].append(value_57)
                                                local_t2p_l7_cf2c831fd4_17.value = value_57
                                        value_46()
                                    else:
                                        def value_58():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_58()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_59 = local_t2p_l7_cf2c831fd4_17.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_60)
                                    if value_61:
                                        def value_62():
                                            with _roots.heap.statement_context:
                                                value_63 = local_t2p_l6_67104717c4_5.get()
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell(value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = _Cell("y")
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_66, value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = _Cell(value_68)
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell("height")
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_71, value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_69, value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell(value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _Cell("Lt")
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsRelational_357403____dadea94a1a(state, value_64, value_76, value_77)
                                                value_79 = value_78
                                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_79,))
                                                _stmt_stack[-1].append(value_80)
                                                local_t2p_l7_cf2c831fd4_17.value = value_80
                                        value_62()
                                    else:
                                        def value_81():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_81()
                                except (_Return, _Thrown) as _stmt_error:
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l7_cf2c831fd4_17.get()
                    _stmt_stack[-1].append(value_82)
                    value_83 = value_82
                _roots.operands[0].append(value_83)
                return value_83
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_38441140ad = False
def fn_packages_client_web_src_window_drag_regi_38441140ad(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, local_t2p_l13_7c5e0b83ce_5):
    "Generated function: fn_packages_client_web_src_window_drag_regi_38441140ad"
    global _linked_fn_packages_client_web_src_window_drag_regi_38441140ad, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_38441140ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_38441140ad = True
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, local_t2p_l13_7c5e0b83ce_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("draggable")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l14_1e0578a88a_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l14_1e0578a88a_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = False
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l11_3de17e38ad_3.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l15_c11a0aeb31_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l15_c11a0aeb31_19.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(0.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_22, value_23)
                        local_t2p_l16_0ee134e0ea_24 = value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_28 = local_t2p_l16_0ee134e0ea_24
                                            value_29 = value_28 >= 0.0
                                            value_30 = value_29
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_30:
                                            break
                                        try:
                                            def value_31():
                                                nonlocal local_t2p_l16_0ee134e0ea_24
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l15_c11a0aeb31_19.get()
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = local_t2p_l16_0ee134e0ea_24
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_33, value_35)
                                                        _stmt_stack[-1].append(value_36)
                                                        local_t2p_l17_abcbcd630c_36 = value_36
                                                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_36)
                                                    with _roots.heap.statement_context:
                                                        value_38 = _Cell("packages_client_web_src_window_drag_regions_ts:3314")
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = _Cell("containsPoint")
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = _Cell(3.0)
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = _Cell("")
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = _Cell(True)
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(True)
                                                        _stmt_stack[-1].append(value_43)
                                                        def value_44():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return fn_packages_client_web_src_window_drag_regi_528819cec8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_44()
                                                            return _Function(fn_packages_client_web_src_window_drag_regi_528819cec8, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_528819cec8), (state, ))
                                                        value_45 = _roots.keep(value_44())
                                                        value_46 = _Cell(value_45)
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_38, value_39, value_40, value_41, value_42, value_43, value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_51 = local_t2p_l17_abcbcd630c_36
                                                                value_52 = _Cell(value_51)
                                                                value_53 = local_t2p_l12_ce5cecb714_4.get()
                                                                value_54 = _Cell(value_53)
                                                                value_55 = local_t2p_l13_7c5e0b83ce_5.get()
                                                                value_56 = _Cell(value_55)
                                                                value_57 = _Vector([value_52, value_54, value_56], 3)
                                                                local_t2p_l18_8601e4b9fd_57 = _roots.bind(_Cell(value_57))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_59 = _roots.keep(local_t2p_l18_8601e4b9fd_57)
                                                            value_60 = value_59
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell("containsPoint")
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(True)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_48, value_50, value_61, value_62, value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_65)
                                                        if value_66:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_67 = local_t2p_l17_abcbcd630c_36
                                                                            value_68 = _Cell(value_67)
                                                                            _stmt_stack[-1].append(value_68)
                                                                            value_69 = _Cell("draggable")
                                                                            _stmt_stack[-1].append(value_69)
                                                                            value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_68, value_69)
                                                                            _stmt_stack[-1].append(value_70)
                                                                            local_t2p_l19_4c1a73dcb3_70 = value_70
                                                                            _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_70)
                                                                        with _roots.heap.statement_context:
                                                                            value_72 = local_t2p_l14_1e0578a88a_9.get()
                                                                            _stmt_stack[-1].append(value_72)
                                                                            value_73 = _Cell(value_72)
                                                                            _stmt_stack[-1].append(value_73)
                                                                            value_74 = local_t2p_l19_4c1a73dcb3_70
                                                                            value_75 = _Cell(value_74)
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_73, value_75)
                                                                        value_77 = local_t2p_l19_4c1a73dcb3_70
                                                                        value_78 = value_77
                                                                    value_79 = _roots.keep(value_78)
                                                        else:
                                                            pass
                                            value_31()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_80():
                                                nonlocal local_t2p_l16_0ee134e0ea_24
                                                _stmt_stack.append([])
                                                try:
                                                    value_81 = local_t2p_l15_c11a0aeb31_19.get()
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = local_t2p_l16_0ee134e0ea_24
                                                    value_84 = value_83 + 1.0
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_82, value_85)
                                                    local_t2p_l16_0ee134e0ea_24 = value_86
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_80()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_27:
                                if value_27.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l20_414de710bd_86 = _roots.bind(_Cell(value_27.value))
                                        with _roots.heap.statement_context:
                                            value_88 = None
                                            try:
                                                try:
                                                    def value_90():
                                                        nonlocal local_t2p_l16_0ee134e0ea_24
                                                        with _roots.heap.statement_context:
                                                            value_91 = local_t2p_l15_c11a0aeb31_19.get()
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = _Cell(value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_92)
                                                    value_90()
                                                except _Thrown as value_89:
                                                    if value_89.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l21_5df930dc86_93 = _roots.bind(_Cell(value_89.value))
                                                    else:
                                                        raise
                                            except BaseException as value_89:
                                                value_88 = value_89
                                            if not isinstance(value_88, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_88):
                                                        pass
                                                except BaseException as value_89:
                                                    value_88 = value_89
                                            if value_88 is not None:
                                                raise value_88
                                        _stmt_stack.append([])
                                        try:
                                            value_95 = local_t2p_l20_414de710bd_86.get()
                                            _stmt_stack[-1].append(value_95)
                                            raise _Thrown("_exception_1aae260824799b", value_95, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_27:
                            value_26 = value_27
                        if not isinstance(value_26, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_26):
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = local_t2p_l15_c11a0aeb31_19.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_97)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_27:
                                value_26 = value_27
                        if value_26 is not None:
                            raise value_26
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l14_1e0578a88a_9.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                _stmt_stack[-1].append(value_101)
                raise _Return(value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_102)
                raise _Return(value_102)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef = False
def fn_packages_client_web_src_window_drag_regi_368dd8d7ef(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_368dd8d7ef"
    global _linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_window_drag_regi_e2fe69e513.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = "data-window-drag"
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_3,))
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
                value_7 = state.global_packages_client_web_src_window_drag_regi_5f799400ee.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = "data-window-drag-recall"
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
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
                value_13 = state.global_packages_client_web_src_window_drag_regi_d88a27cd3c.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_15 = "button"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                                value_17 = _Cell(value_16)
                                value_18 = "a"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_18,))
                                value_20 = _Cell(value_19)
                                value_21 = "input"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_21,))
                                value_23 = _Cell(value_22)
                                value_24 = "select"
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_24,))
                                value_26 = _Cell(value_25)
                                value_27 = "textarea"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                                value_29 = _Cell(value_28)
                                value_30 = "summary"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                                value_32 = _Cell(value_31)
                                value_33 = "[contenteditable='true']"
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_33,))
                                value_35 = _Cell(value_34)
                                value_36 = "[tabindex]"
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_36,))
                                value_38 = _Cell(value_37)
                                value_39 = "[role='dialog']"
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_39,))
                                value_41 = _Cell(value_40)
                                value_42 = "[role='alertdialog']"
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_42,))
                                value_44 = _Cell(value_43)
                                value_45 = "[role='menu']"
                                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_45,))
                                value_47 = _Cell(value_46)
                                value_48 = "[role='listbox']"
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_48,))
                                value_50 = _Cell(value_49)
                                value_51 = "[role='tooltip']"
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_51,))
                                value_53 = _Cell(value_52)
                                value_54 = "[role='button']"
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_54,))
                                value_56 = _Cell(value_55)
                                value_57 = "[role='link']"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_57,))
                                value_59 = _Cell(value_58)
                                value_60 = "[role='tab']"
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_60,))
                                value_62 = _Cell(value_61)
                                value_63 = "[role='menuitem']"
                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_63,))
                                value_65 = _Cell(value_64)
                                value_66 = "[role='menuitemcheckbox']"
                                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_66,))
                                value_68 = _Cell(value_67)
                                value_69 = "[role='menuitemradio']"
                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_69,))
                                value_71 = _Cell(value_70)
                                value_72 = "[role='option']"
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_72,))
                                value_74 = _Cell(value_73)
                                value_75 = "[role='checkbox']"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_75,))
                                value_77 = _Cell(value_76)
                                value_78 = "[role='radio']"
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                                value_80 = _Cell(value_79)
                                value_81 = "[role='switch']"
                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_81,))
                                value_83 = _Cell(value_82)
                                value_84 = "[role='slider']"
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_84,))
                                value_86 = _Cell(value_85)
                                value_87 = "[role='combobox']"
                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_87,))
                                value_89 = _Cell(value_88)
                                value_90 = "[role='textbox']"
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_90,))
                                value_92 = _Cell(value_91)
                                value_93 = _Vector([value_17, value_20, value_23, value_26, value_29, value_32, value_35, value_38, value_41, value_44, value_47, value_50, value_53, value_56, value_59, value_62, value_65, value_68, value_71, value_74, value_77, value_80, value_83, value_86, value_89, value_92], 26)
                                local_t2p_l22_ac72df1520_93 = _roots.bind(_Cell(value_93))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_95 = _roots.keep(local_t2p_l22_ac72df1520_93)
                            value_96 = value_95
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l23_70c7383ef8_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_100 = local_t2p_l23_70c7383ef8_98
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = "join"
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_102,))
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_101, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l24_80c640f929_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l24_80c640f929_105)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_107 = local_t2p_l23_70c7383ef8_98
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l24_80c640f929_105
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_108, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l25_e68f9c066f_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = local_t2p_l25_e68f9c066f_111
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = local_t2p_l23_70c7383ef8_98
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = local_t2p_l24_80c640f929_105
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    with _roots.heap.scope_context:
                        try:
                            value_119 = ", "
                            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_119,))
                            value_121 = _Cell(value_120)
                            value_122 = _Vector([value_121], 1)
                            local_t2p_l26_3953cfda15_122 = _roots.bind(_Cell(value_122))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_124 = _roots.keep(local_t2p_l26_3953cfda15_122)
                        value_125 = value_124
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_114, value_116, value_118, value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_129)
                value_131 = value_130
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_131,))
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_133)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_packages_client_web_src_window_drag_regi_8ec0af775a(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_8ec0af775a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l27_bbe1d21ecf_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l27_bbe1d21ecf_1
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

_linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f = False
def fn_packages_client_web_src_window_drag_regi_040e9fe13f(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_040e9fe13f"
    global _linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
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
                value_4 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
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
                value_7 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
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

_linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d = False
def fn_packages_client_web_src_window_drag_regi_b3930ab59d(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_b3930ab59d"
    global _linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("DRAG_MARK")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("DRAG_MARK_1699")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_ed3ca0d596(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_web_src_window_drag_regi_ed3ca0d596, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_ed3ca0d596), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("RECALL_MARK")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("RECALL_MARK_2068")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_87001041d8(state)
                    def clone():
                        return value_14()
                    return _Function(fn_packages_client_web_src_window_drag_regi_87001041d8, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_87001041d8), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("INTERACTIVE_SELECTOR")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("INTERACTIVE_SELECTOR_2476")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_ec79a8fce6(state)
                    def clone():
                        return value_23()
                    return _Function(fn_packages_client_web_src_window_drag_regi_ec79a8fce6, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_ec79a8fce6), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("containsPoint")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("containsPoint_3314")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_f4cf142bb5(state)
                    def clone():
                        return value_32()
                    return _Function(fn_packages_client_web_src_window_drag_regi_f4cf142bb5, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_f4cf142bb5), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("isDraggableAt")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("isDraggableAt_3827")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_283cddb696(state)
                    def clone():
                        return value_41()
                    return _Function(fn_packages_client_web_src_window_drag_regi_283cddb696, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_283cddb696), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45], 5))
                local_t2p_l28_fa5f01525c_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l28_fa5f01525c_46
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_window_drag_regi_c82e27a9c6(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_c82e27a9c6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l29_4c5d1997b2_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l29_4c5d1997b2_1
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

_linked_fn_packages_client_web_src_window_drag_regi_528819cec8 = False
def fn_packages_client_web_src_window_drag_regi_528819cec8(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3):
    "Generated function: fn_packages_client_web_src_window_drag_regi_528819cec8"
    global _linked_fn_packages_client_web_src_window_drag_regi_528819cec8, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_regi_528819cec8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_regi_528819cec8 = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31_c45a39a612_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l33_2273933e52_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l33_2273933e52_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l33_2273933e52_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l33_2273933e52_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_packages_client_web_src_window_drag_regi_e762c4bc32(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

def fn_packages_client_web_src_window_drag_regi_fb6161a583(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_fb6161a583"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_window_drag_regi_ed3ca0d596(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_ed3ca0d596"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_window_drag_regi_e2fe69e513.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_window_drag_regi_87001041d8(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_87001041d8"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_window_drag_regi_5f799400ee.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_window_drag_regi_ec79a8fce6(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_ec79a8fce6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_window_drag_regi_d88a27cd3c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_window_drag_regi_f4cf142bb5 = False
def fn_packages_client_web_src_window_drag_regi_f4cf142bb5(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_f4cf142bb5"
    global _linked_fn_packages_client_web_src_window_drag_regi_f4cf142bb5, unit_c5fed1039dd5
    if not _linked_fn_packages_client_web_src_window_drag_regi_f4cf142bb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_web_src_window_drag_regi_f4cf142bb5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_web_src_window_drag_regions_ts:3314")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("containsPoint")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_web_src_window_drag_regi_528819cec8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_web_src_window_drag_regi_528819cec8, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_528819cec8), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_packages_client_web_src_window_drag_regi_202c391160 = False
def fn_packages_client_web_src_window_drag_regi_202c391160(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3):
    "Generated function: fn_packages_client_web_src_window_drag_regi_202c391160"
    global _linked_fn_packages_client_web_src_window_drag_regi_202c391160, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_regi_202c391160:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_regi_202c391160 = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37_91a9f6584d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l37_91a9f6584d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l37_91a9f6584d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l37_91a9f6584d_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_packages_client_web_src_window_drag_regi_38441140ad(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_regi_283cddb696 = False
def fn_packages_client_web_src_window_drag_regi_283cddb696(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_283cddb696"
    global _linked_fn_packages_client_web_src_window_drag_regi_283cddb696, unit_c5fed1039dd5
    if not _linked_fn_packages_client_web_src_window_drag_regi_283cddb696:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_web_src_window_drag_regi_283cddb696 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_web_src_window_drag_regions_ts:3827")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isDraggableAt")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_web_src_window_drag_regi_202c391160(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_web_src_window_drag_regi_202c391160, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_202c391160), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_packages_client_web_src_window_drag_regi_118b141a05 = False
def fn_packages_client_web_src_window_drag_regi_118b141a05(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_118b141a05"
    global _linked_fn_packages_client_web_src_window_drag_regi_118b141a05, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_118b141a05:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_118b141a05 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_8ec0af775a(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_web_src_window_drag_regi_8ec0af775a, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_8ec0af775a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_368dd8d7ef(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_web_src_window_drag_regi_368dd8d7ef, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_368dd8d7ef), (state, ))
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
                value_10 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_b3930ab59d(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_web_src_window_drag_regi_b3930ab59d, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_b3930ab59d), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_regi_c82e27a9c6(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_web_src_window_drag_regi_c82e27a9c6, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_c82e27a9c6), (state, ))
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
            _stmt_stack.append([])
            try:
                value_19 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/web/src/window-drag/regions.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_regi_837e91f8aa = False
def fn_packages_client_web_src_window_drag_regi_837e91f8aa(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_837e91f8aa"
    global _linked_fn_packages_client_web_src_window_drag_regi_837e91f8aa, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_837e91f8aa:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_837e91f8aa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("DRAG_MARK")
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

_linked_fn_packages_client_web_src_window_drag_regi_9fd7c02dd6 = False
def fn_packages_client_web_src_window_drag_regi_9fd7c02dd6(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_9fd7c02dd6"
    global _linked_fn_packages_client_web_src_window_drag_regi_9fd7c02dd6, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_9fd7c02dd6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_9fd7c02dd6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("RECALL_MARK")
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

_linked_fn_packages_client_web_src_window_drag_regi_2c28681411 = False
def fn_packages_client_web_src_window_drag_regi_2c28681411(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_2c28681411"
    global _linked_fn_packages_client_web_src_window_drag_regi_2c28681411, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_2c28681411:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_2c28681411 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("INTERACTIVE_SELECTOR")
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

_linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02 = False
def fn_packages_client_web_src_window_drag_regi_1dc30e9e02(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_1dc30e9e02"
    global _linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02 = True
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

def fn_packages_client_web_src_window_drag_regi_8bdf8fe051(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_8bdf8fe051"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_web_src_window_drag_regi_118b141a05(state)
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
