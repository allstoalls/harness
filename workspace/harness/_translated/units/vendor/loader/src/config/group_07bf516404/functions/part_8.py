# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a = False
def fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_db75954e930e, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_5 as unit_db75954e930e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a = True
    with state._heap.frame(state, (local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l63_db453540ac_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l63_db453540ac_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l64_adcd6ff785_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l64_adcd6ff785_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_reject"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l65_f9c133897b_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l64_adcd6ff785_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l65_f9c133897b_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l66_5e235f308e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l66_5e235f308e_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l64_adcd6ff785_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l65_f9c133897b_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l63_db453540ac_1.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("options_894")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l63_db453540ac_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("issues_941")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_32, value_37], 2))
                            local_t2p_l67_c324e1f797_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l67_c324e1f797_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_23, value_25, value_27, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l63_db453540ac_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l62_b3013a9588_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0):
                    def invoke(argument1):
                        return unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285(state, capture0, _Cell(argument1))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        return value_51(value_53)
                    return _Function(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285, invoke, clone, state._function_code(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285), (state, capture0,))
                value_54 = _roots.keep(value_51(value_50))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327(state, local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327, unit_259fa5880ff7, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327 = True
    with state._heap.frame(state, (local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l247_8ba40fafca_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l248_babe08786a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l248_babe08786a_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l248_babe08786a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "remove"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l249_fdaedc4341_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l248_babe08786a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l249_fdaedc4341_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l250_56655f14ae_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l250_56655f14ae_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l250_56655f14ae_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l248_babe08786a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l249_fdaedc4341_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l247_8ba40fafca_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("id_3659")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _roots.keep(_Vector([value_32], 1))
                            local_t2p_l251_ee109d0e5e_33 = _roots.bind(_Cell(value_33))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l251_ee109d0e5e_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_23, value_25, value_27, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l247_8ba40fafca_3.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l244_a1c0e986e2_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l245_2dbae27358_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l246_0cb76d6b74_2.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        return value_48(value_51, value_53, value_55)
                    return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea), (state, capture0, capture1, capture2,))
                value_56 = _roots.keep(value_48(value_43, value_45, value_47))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_57)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d = False
def fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d, unit_8996efbea591, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d = True
    with state._heap.frame(state, (local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("oldConfig_3220")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l357_942e417ea2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
