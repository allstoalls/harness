# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, local_t2p_l195_c327a541d6_4, local_t2p_l196_c7afb23433_5, local_t2p_l197_205f8a75d2_6, local_t2p_l198_da5bf2b888_7, local_t2p_l199_7c77063e68_8):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4, unit_1e1d5992a89a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4 = True
    with state._heap.frame(state, (local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, local_t2p_l195_c327a541d6_4, local_t2p_l196_c7afb23433_5, local_t2p_l197_205f8a75d2_6, local_t2p_l198_da5bf2b888_7, local_t2p_l199_7c77063e68_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l191_cb775d94fb_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l192_b4c235048b_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l193_447a231ebb_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l194_cfeac37c04_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l195_c327a541d6_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l199_7c77063e68_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l196_c7afb23433_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l197_205f8a75d2_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_fn_9676_d3cbd710c3(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__f53b951f50 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__f53b951f50(state, local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__f53b951f50"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__f53b951f50, unit_5b13a77dc822, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__f53b951f50:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__f53b951f50 = True
    with state._heap.frame(state, (local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l259_a965fa378c_3.get()
                        local_t2p_l260_14554628c3_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l260_14554628c3_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l260_14554628c3_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = True
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l260_14554628c3_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l261_2cf8e99793_14 = value_14
                _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_17, value_18, value_19)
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
                        value_24 = local_t2p_l257_5f50f1db47_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("ctx")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_29 = local_t2p_l257_5f50f1db47_1.get()
                                        local_t2p_l262_1a84a42345_29 = value_29
                                        _roots.scopes[-1].append(local_t2p_l262_1a84a42345_29)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l262_1a84a42345_29
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = "_getImpl"
                                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_32, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        local_t2p_l263_8a9df07565_36 = value_36
                                        _roots.scopes[-1].append(local_t2p_l263_8a9df07565_36)
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l262_1a84a42345_29
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l263_8a9df07565_36
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_39, value_41)
                                        _stmt_stack[-1].append(value_42)
                                        local_t2p_l264_f5e4a8caf5_42 = value_42
                                        _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_42)
                                    value_44 = local_t2p_l264_f5e4a8caf5_42
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l262_1a84a42345_29
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l263_8a9df07565_36
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_50 = local_t2p_l258_e93f55970c_2.get()
                                            value_51 = _Cell(value_50)
                                            value_52 = local_t2p_l261_2cf8e99793_14
                                            value_53 = _Cell(value_52)
                                            value_54 = _Vector([value_51, value_53], 2)
                                            local_t2p_l265_b22032509d_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_56 = _roots.keep(local_t2p_l265_b22032509d_54)
                                        value_57 = value_56
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_45, value_47, value_49, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = value_59
                                local_t2p_l266_fee92970db_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l266_fee92970db_60)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_62 = local_t2p_l266_fee92970db_60
                            value_63 = value_62.tag
                            value_64 = value_63 == 0
                            value_65 = value_64
                            if not value_64:
                                value_66 = local_t2p_l266_fee92970db_60
                                value_67 = value_66.tag
                                value_68 = value_67 == 1
                                value_65 = value_68
                            if value_65:
                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_70)
                                value_69 = value_70
                            else:
                                value_71 = local_t2p_l266_fee92970db_60
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell("value")
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_72, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_69 = value_74
                            value_75 = _roots.keep(value_69)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _roots.keep(_Vector([value_28, value_76], 2))
                        local_t2p_l267_652bd99482_77 = _roots.bind(_Cell(value_77))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l267_652bd99482_77)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_21, value_23, value_81, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                _roots.operands[0].append(value_84)
                return value_84
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_85)
                return value_85
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_65fbb65ba5 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_65fbb65ba5(state, local_t2p_l692_134db50d7d_0, local_t2p_l693_291882e2f9_1, local_t2p_l694_4663863b8a_2, local_t2p_l695_c036deef79_3, local_t2p_l696_cdc11a75b6_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_65fbb65ba5"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_65fbb65ba5, unit_3d0c4d3b503e, unit_a28d0c353178, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_65fbb65ba5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_65fbb65ba5 = True
    with state._heap.frame(state, (local_t2p_l692_134db50d7d_0, local_t2p_l693_291882e2f9_1, local_t2p_l694_4663863b8a_2, local_t2p_l695_c036deef79_3, local_t2p_l696_cdc11a75b6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l696_cdc11a75b6_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l696_cdc11a75b6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("@t2:async:16626:16638:arrayPattern")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_395758___7ce8ff7356(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l696_cdc11a75b6_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l692_134db50d7d_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l693_291882e2f9_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l694_4663863b8a_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l695_c036deef79_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        return value_27(value_30, value_33, value_35, value_37)
                    return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42), (state, capture0, capture1, capture2, capture3,))
                value_38 = _roots.keep(value_27(value_20, value_22, value_24, value_26))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2629e840ed = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_2629e840ed(state, local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1, local_t2p_l699_7be156771c_2, local_t2p_l700_7aaa304b72_3, local_t2p_l701_5f794eb7c4_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_2629e840ed"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2629e840ed, unit_978244ecfe9e, unit_a28d0c353178, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2629e840ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2629e840ed = True
    with state._heap.frame(state, (local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1, local_t2p_l699_7be156771c_2, local_t2p_l700_7aaa304b72_3, local_t2p_l701_5f794eb7c4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l701_5f794eb7c4_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:16626:16638:arrayPattern")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(2.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureFinish_39668_eb092583ed(state, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l701_5f794eb7c4_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l697_7c5a81d2ed_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l698_842daee19c_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l699_7be156771c_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l700_7aaa304b72_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_b8bb196a87(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture3.get()
                        value_33 = _Cell(value_32)
                        return value_23(value_26, value_29, value_31, value_33)
                    return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_b8bb196a87, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_b8bb196a87), (state, capture0, capture1, capture2, capture3,))
                value_34 = _roots.keep(value_23(value_16, value_18, value_20, value_22))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(1.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_14, value_35, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c(state, local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1, local_t2p_l724_f6c3da6884_2, local_t2p_l725_4c74794d5e_3, local_t2p_l726_e7c44aaf9c_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c, unit_a28d0c353178, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c = True
    with state._heap.frame(state, (local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1, local_t2p_l724_f6c3da6884_2, local_t2p_l725_4c74794d5e_3, local_t2p_l726_e7c44aaf9c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l726_e7c44aaf9c_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l726_e7c44aaf9c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("entries is not iterable")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_7, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l726_e7c44aaf9c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l722_eadf510c11_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l723_b1605f31d7_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l724_f6c3da6884_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l725_4c74794d5e_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_generat_e5528ab643(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_generat_e5528ab643, invoke, clone, state._function_code(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_generat_e5528ab643), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f(state, local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3, local_t2p_l759_cb36c8a1f3_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f, unit_621a3ceec29a, unit_978244ecfe9e, unit_a28d0c353178, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f = True
    with state._heap.frame(state, (local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3, local_t2p_l759_cb36c8a1f3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l759_cb36c8a1f3_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("getTarget")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(2.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l758_dbb6fcd482_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l755_ee96717f92_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        return value_17(value_19, value_22)
                    return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d), (state, capture0, capture1,))
                value_23 = _roots.keep(value_17(value_14, value_16))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_8, value_9, value_10, value_11, value_12, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l759_cb36c8a1f3_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l755_ee96717f92_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l756_af3588b420_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l757_7ae637eae5_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l758_dbb6fcd482_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_2144603ac1(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture3.get()
                        value_48 = _Cell(value_47)
                        return value_38(value_41, value_44, value_46, value_48)
                    return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_2144603ac1, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_2144603ac1), (state, capture0, capture1, capture2, capture3,))
                value_49 = _roots.keep(value_38(value_31, value_33, value_35, value_37))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_50)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_76_65864f8900 = False
def fn_vendor_cordis_src_reflect_ts_t2p_ctor_76_65864f8900(state, local_t2p_l916_39a91f0ae6_0, local_t2p_l917_2f1829726b_1, local_t2p_l918_0317907e44_2, local_t2p_l919_656cf0cafa_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_ctor_76_65864f8900"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_76_65864f8900, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_76_65864f8900:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_76_65864f8900 = True
    with state._heap.frame(state, (local_t2p_l916_39a91f0ae6_0, local_t2p_l917_2f1829726b_1, local_t2p_l918_0317907e44_2, local_t2p_l919_656cf0cafa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l917_2f1829726b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("ctx")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l918_0317907e44_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSet_44042____d29d29a115(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l917_2f1829726b_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("store")
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Object")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l920_69fd72e8f7_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l920_69fd72e8f7_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l920_69fd72e8f7_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "create"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l921_7b8cf40a5a_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l921_7b8cf40a5a_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l920_69fd72e8f7_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l921_7b8cf40a5a_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l922_ec6882db8b_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l922_ec6882db8b_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l922_ec6882db8b_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l920_69fd72e8f7_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l921_7b8cf40a5a_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_38], 1)
                            local_t2p_l923_8eaca52f49_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l923_8eaca52f49_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_32, value_34, value_36, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefineClassField_36216__eb4880240d(state, value_12, value_13, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l917_2f1829726b_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("props")
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = _Cell("Object")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(True)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l924_90476d8159_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l924_90476d8159_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l924_90476d8159_53
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "create"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l925_62f5dd8f2e_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l924_90476d8159_53
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l925_62f5dd8f2e_60
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_63, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l926_b296909323_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l926_b296909323_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = local_t2p_l926_b296909323_66
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l924_90476d8159_53
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l925_62f5dd8f2e_60
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    with _roots.heap.scope_context:
                        try:
                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_75 = _Cell(value_74)
                            value_76 = _Vector([value_75], 1)
                            local_t2p_l927_7bd715d3ff_76 = _roots.bind(_Cell(value_76))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l927_7bd715d3ff_76)
                        value_79 = value_78
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_69, value_71, value_73, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefineClassField_36216__eb4880240d(state, value_49, value_50, value_83)
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l917_2f1829726b_1.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("_implCounter")
                _stmt_stack[-1].append(value_87)
                value_88 = 0.0
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefineClassField_36216__eb4880240d(state, value_86, value_87, value_90)
            except (_Return, _Thrown) as _stmt_error:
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
                value_92 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_95)
                value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_93, value_94, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l917_2f1829726b_1.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("symbols")
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("symbols")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_103, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("tracker")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_111)
                                local_t2p_l928_9ea648a8e3_111 = value_111
                                _roots.scopes[-1].append(local_t2p_l928_9ea648a8e3_111)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_113 = local_t2p_l928_9ea648a8e3_111
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell("property")
                                _stmt_stack[-1].append(value_115)
                                value_116 = "ctx"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_114, value_115, value_118)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_120 = local_t2p_l928_9ea648a8e3_111
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("noShadow")
                                _stmt_stack[-1].append(value_122)
                                value_123 = True
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_121, value_122, value_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_127 = local_t2p_l928_9ea648a8e3_111
                            value_128 = value_127
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _roots.keep(_Vector([value_101, value_110, value_129], 3))
                        local_t2p_l929_04d031ed53_130 = _roots.bind(_Cell(value_130))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = _roots.keep(local_t2p_l929_04d031ed53_130)
                    value_133 = value_132
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_97, value_99, value_134, value_135, value_136)
                _stmt_stack[-1].append(value_137)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_138 = local_t2p_l917_2f1829726b_1.get()
                        local_t2p_l930_8fc8a77fd2_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l930_8fc8a77fd2_138)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_140 = local_t2p_l930_8fc8a77fd2_138
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = "mixin"
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_141, value_144)
                        _stmt_stack[-1].append(value_145)
                        local_t2p_l931_ee078de018_145 = value_145
                        _roots.scopes[-1].append(local_t2p_l931_ee078de018_145)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_147 = local_t2p_l930_8fc8a77fd2_138
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l931_ee078de018_145
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_148, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l932_91bedf4b7a_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l932_91bedf4b7a_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = local_t2p_l932_91bedf4b7a_151
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l930_8fc8a77fd2_138
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = local_t2p_l931_ee078de018_145
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_159 = "reflect"
                            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            with _roots.heap.scope_context:
                                try:
                                    value_162 = "get"
                                    value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                    value_164 = _Cell(value_163)
                                    value_165 = "set"
                                    value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                    value_167 = _Cell(value_166)
                                    value_168 = "provide"
                                    value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                                    value_170 = _Cell(value_169)
                                    value_171 = "accessor"
                                    value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                                    value_173 = _Cell(value_172)
                                    value_174 = "mixin"
                                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                    value_176 = _Cell(value_175)
                                    value_177 = _Vector([value_164, value_167, value_170, value_173, value_176], 5)
                                    local_t2p_l933_33669da8e1_177 = _roots.bind(_Cell(value_177))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_179 = _roots.keep(local_t2p_l933_33669da8e1_177)
                                value_180 = value_179
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _roots.keep(_Vector([value_161, value_183], 2))
                            local_t2p_l934_aad8be63d6_184 = _roots.bind(_Cell(value_184))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_186 = _roots.keep(local_t2p_l934_aad8be63d6_184)
                        value_187 = value_186
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_154, value_156, value_158, value_188)
                    _stmt_stack[-1].append(value_189)
                    value_190 = value_189
            except (_Return, _Thrown) as _stmt_error:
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
                        value_191 = local_t2p_l917_2f1829726b_1.get()
                        local_t2p_l935_a115a2bb49_191 = value_191
                        _roots.scopes[-1].append(local_t2p_l935_a115a2bb49_191)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_193 = local_t2p_l935_a115a2bb49_191
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = "mixin"
                        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_194, value_197)
                        _stmt_stack[-1].append(value_198)
                        local_t2p_l936_06c9f58fca_198 = value_198
                        _roots.scopes[-1].append(local_t2p_l936_06c9f58fca_198)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_200 = local_t2p_l935_a115a2bb49_191
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l936_06c9f58fca_198
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_201, value_203)
                        _stmt_stack[-1].append(value_204)
                        local_t2p_l937_05a72c8605_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l937_05a72c8605_204)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_206 = local_t2p_l937_05a72c8605_204
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = local_t2p_l935_a115a2bb49_191
                    value_209 = _Cell(value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = local_t2p_l936_06c9f58fca_198
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_212 = "fiber"
                            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            with _roots.heap.scope_context:
                                try:
                                    value_215 = "runtime"
                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                    value_217 = _Cell(value_216)
                                    value_218 = "effect"
                                    value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                    value_220 = _Cell(value_219)
                                    value_221 = _Vector([value_217, value_220], 2)
                                    local_t2p_l938_4acf75f896_221 = _roots.bind(_Cell(value_221))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_223 = _roots.keep(local_t2p_l938_4acf75f896_221)
                                value_224 = value_223
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _roots.keep(_Vector([value_214, value_227], 2))
                            local_t2p_l939_cbe7f05893_228 = _roots.bind(_Cell(value_228))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_230 = _roots.keep(local_t2p_l939_cbe7f05893_228)
                        value_231 = value_230
                    value_232 = _Cell(value_231)
                    _stmt_stack[-1].append(value_232)
                    value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_207, value_209, value_211, value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = value_233
            except (_Return, _Thrown) as _stmt_error:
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
                        value_235 = local_t2p_l917_2f1829726b_1.get()
                        local_t2p_l940_d44095e315_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l940_d44095e315_235)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_237 = local_t2p_l940_d44095e315_235
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = "mixin"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_238, value_241)
                        _stmt_stack[-1].append(value_242)
                        local_t2p_l941_c4eb588b19_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l941_c4eb588b19_242)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_244 = local_t2p_l940_d44095e315_235
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l941_c4eb588b19_242
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_245, value_247)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l942_ac09700e8a_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l942_ac09700e8a_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_250 = local_t2p_l942_ac09700e8a_248
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = local_t2p_l940_d44095e315_235
                    value_253 = _Cell(value_252)
                    _stmt_stack[-1].append(value_253)
                    value_254 = local_t2p_l941_c4eb588b19_242
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_256 = "registry"
                            value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                            _stmt_stack[-1].append(value_257)
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            with _roots.heap.scope_context:
                                try:
                                    value_259 = "inject"
                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                    value_261 = _Cell(value_260)
                                    value_262 = "plugin"
                                    value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                                    value_264 = _Cell(value_263)
                                    value_265 = _Vector([value_261, value_264], 2)
                                    local_t2p_l943_4bfd2f2df0_265 = _roots.bind(_Cell(value_265))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_267 = _roots.keep(local_t2p_l943_4bfd2f2df0_265)
                                value_268 = value_267
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = _roots.keep(_Vector([value_258, value_271], 2))
                            local_t2p_l944_216d3a158f_272 = _roots.bind(_Cell(value_272))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_274 = _roots.keep(local_t2p_l944_216d3a158f_272)
                        value_275 = value_274
                    value_276 = _Cell(value_275)
                    _stmt_stack[-1].append(value_276)
                    value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_251, value_253, value_255, value_276)
                    _stmt_stack[-1].append(value_277)
                    value_278 = value_277
            except (_Return, _Thrown) as _stmt_error:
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
                        value_279 = local_t2p_l917_2f1829726b_1.get()
                        local_t2p_l945_8ae1cd3c16_279 = value_279
                        _roots.scopes[-1].append(local_t2p_l945_8ae1cd3c16_279)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_281 = local_t2p_l945_8ae1cd3c16_279
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = "mixin"
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_282, value_285)
                        _stmt_stack[-1].append(value_286)
                        local_t2p_l946_98d75d0a2a_286 = value_286
                        _roots.scopes[-1].append(local_t2p_l946_98d75d0a2a_286)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_288 = local_t2p_l945_8ae1cd3c16_279
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = local_t2p_l946_98d75d0a2a_286
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_289, value_291)
                        _stmt_stack[-1].append(value_292)
                        local_t2p_l947_dfaeb78d22_292 = value_292
                        _roots.scopes[-1].append(local_t2p_l947_dfaeb78d22_292)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_294 = local_t2p_l947_dfaeb78d22_292
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = local_t2p_l945_8ae1cd3c16_279
                    value_297 = _Cell(value_296)
                    _stmt_stack[-1].append(value_297)
                    value_298 = local_t2p_l946_98d75d0a2a_286
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_300 = "events"
                            value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                            _stmt_stack[-1].append(value_301)
                            value_302 = _Cell(value_301)
                            _stmt_stack[-1].append(value_302)
                            with _roots.heap.scope_context:
                                try:
                                    value_303 = "on"
                                    value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                                    value_305 = _Cell(value_304)
                                    value_306 = "once"
                                    value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                                    value_308 = _Cell(value_307)
                                    value_309 = "parallel"
                                    value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                                    value_311 = _Cell(value_310)
                                    value_312 = "emit"
                                    value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                    value_314 = _Cell(value_313)
                                    value_315 = "serial"
                                    value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
                                    value_317 = _Cell(value_316)
                                    value_318 = "bail"
                                    value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                                    value_320 = _Cell(value_319)
                                    value_321 = "waterfall"
                                    value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                    value_323 = _Cell(value_322)
                                    value_324 = _Vector([value_305, value_308, value_311, value_314, value_317, value_320, value_323], 7)
                                    local_t2p_l948_6a49b6293e_324 = _roots.bind(_Cell(value_324))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_326 = _roots.keep(local_t2p_l948_6a49b6293e_324)
                                value_327 = value_326
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = _roots.keep(_Vector([value_302, value_330], 2))
                            local_t2p_l949_8b2ab5495f_331 = _roots.bind(_Cell(value_331))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_333 = _roots.keep(local_t2p_l949_8b2ab5495f_331)
                        value_334 = value_333
                    value_335 = _Cell(value_334)
                    _stmt_stack[-1].append(value_335)
                    value_336 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_295, value_297, value_299, value_335)
                    _stmt_stack[-1].append(value_336)
                    value_337 = value_336
            except (_Return, _Thrown) as _stmt_error:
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
                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_338)
                return value_338
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_export__61e23170e3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_export__61e23170e3(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_export__61e23170e3"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__61e23170e3, unit_238e0cd6cc14, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__61e23170e3:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__61e23170e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_reflect_ts:6684")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("locate")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_e8aea14cef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_e8aea14cef, invoke, clone, state._function_code(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_e8aea14cef), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_e64255e319(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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
