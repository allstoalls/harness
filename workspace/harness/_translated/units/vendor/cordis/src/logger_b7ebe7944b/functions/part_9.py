# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d = False
def fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d, unit_c5fed1039dd5, unit_cf188636877f
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d = True
    with state._heap.frame(state, (local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l135_096085a258_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l136_ae846fa7aa_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l137_81d478ef98_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l137_81d478ef98_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l137_81d478ef98_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(2.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l137_81d478ef98_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(3.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797(state, value_5, value_7, value_12, value_17, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908 = False
def fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908, unit_232313f05355, unit_276400ce220d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_58f9b655bc45, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908 = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("hash")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l142_7614050236_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = _Cell("colors")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l143_6d81c35155_11 = value_11
                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l142_7614050236_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = 0.0
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("i")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(True)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l144_afba9a0f90_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l144_afba9a0f90_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = 0.0
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l144_afba9a0f90_21.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l144_afba9a0f90_21.value = value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l144_afba9a0f90_21.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l140_e536a2cffc_2.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("length")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell("Lt")
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_35, value_40, value_41)
                                value_43 = value_42
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_45)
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
                            if not value_47:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_48():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l142_7614050236_7.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = 3.0
                                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1(state, value_52, value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l142_7614050236_7.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_57, value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_64 = local_t2p_l140_e536a2cffc_2.get()
                                                            local_t2p_l145_0cd52f4c23_64 = value_64
                                                            _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_64)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_66 = local_t2p_l145_0cd52f4c23_64
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = "charCodeAt"
                                                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = _Cell(value_69)
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            local_t2p_l146_e0c98ecf34_71 = value_71
                                                            _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_71)
                                                        with _roots.heap.statement_context:
                                                            value_73 = local_t2p_l145_0cd52f4c23_64
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = local_t2p_l146_e0c98ecf34_71
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                                                            _stmt_stack[-1].append(value_77)
                                                            local_t2p_l147_f90dc91665_77 = value_77
                                                            _roots.scopes[-1].append(local_t2p_l147_f90dc91665_77)
                                                        value_79 = local_t2p_l147_f90dc91665_77
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = local_t2p_l145_0cd52f4c23_64
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = local_t2p_l146_e0c98ecf34_71
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_85 = local_t2p_l144_afba9a0f90_21.get()
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = _Cell(value_85)
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = _Cell(value_87)
                                                                _stmt_stack[-1].append(value_88)
                                                                value_89 = _roots.keep(_Vector([value_88], 1))
                                                                local_t2p_l148_6d4368a803_89 = _roots.bind(_Cell(value_89))
                                                            value_91 = _roots.keep(local_t2p_l148_6d4368a803_89)
                                                            value_92 = value_91
                                                        value_93 = _Cell(value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = value_94
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_63, value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = 13.0
                                                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_98, value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    local_t2p_l149_a3697c3e83_102 = value_102
                                                    _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_102)
                                                _stmt_stack.append([])
                                                try:
                                                    value_104 = local_t2p_l142_7614050236_7.get()
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = local_t2p_l149_a3697c3e83_102
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_105, value_107)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_109 = local_t2p_l149_a3697c3e83_102
                                                value_110 = value_109
                                            return value_110
                                        value_111 = _roots.keep(value_48())
                                        value_112 = value_111
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_113():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_114 = local_t2p_l142_7614050236_7.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = _Cell("hash")
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_115, value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    local_t2p_l150_e87f8ce08f_117 = value_117
                                                    _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_117)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_119 = local_t2p_l150_e87f8ce08f_117
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = 0.0
                                                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_121,))
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_120, value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                        local_t2p_l151_9fc4f6207a_124 = value_124
                                                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_124)
                                                    with _roots.heap.statement_context:
                                                        value_126 = local_t2p_l142_7614050236_7.get()
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = local_t2p_l151_9fc4f6207a_124
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_127, value_129)
                                                    value_131 = local_t2p_l151_9fc4f6207a_124
                                                    value_132 = value_131
                                                value_133 = _roots.keep(value_132)
                                            return value_133
                                        value_134 = _roots.keep(value_113())
                                        value_135 = value_134
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l144_afba9a0f90_21.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_137)
                                    _stmt_stack[-1].append(value_138)
                                    local_t2p_l144_afba9a0f90_21.value = value_138
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_139 = local_t2p_l144_afba9a0f90_21.get()
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell("i")
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_140, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_143)
                                            _stmt_stack[-1].append(value_144)
                                            local_t2p_l152_3241db987f_144 = value_144
                                            _roots.scopes[-1].append(local_t2p_l152_3241db987f_144)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_146 = local_t2p_l152_3241db987f_144
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_147, value_148)
                                            _stmt_stack[-1].append(value_149)
                                            local_t2p_l153_32630c5be0_149 = value_149
                                            _roots.scopes[-1].append(local_t2p_l153_32630c5be0_149)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_151 = local_t2p_l144_afba9a0f90_21.get()
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = local_t2p_l153_32630c5be0_149
                                            value_154 = _Cell(value_153)
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_152, value_154)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_156 = local_t2p_l152_3241db987f_144
                                        value_157 = value_156
                                except (_Return, _Thrown) as _stmt_error:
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
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_158 = local_t2p_l143_6d81c35155_11
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l141_870182163f_3.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_161)
                value_163 = not (value_162)
                value_164 = value_163
                value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_164,))
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_166)
                if value_167:
                    with _roots.heap.scope_context:
                        try:
                            value_169 = _Vector([], 0)
                            local_t2p_l154_d6377fcd0c_169 = _roots.bind(_Cell(value_169))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_171 = _roots.keep(local_t2p_l154_d6377fcd0c_169)
                        value_172 = value_171
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_173)
                    _stmt_stack[-1].append(value_174)
                    value_168 = value_174
                else:
                    value_175 = local_t2p_l141_870182163f_3.get()
                    _stmt_stack[-1].append(value_175)
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = 2.0
                    value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_177,))
                    _stmt_stack[-1].append(value_178)
                    value_179 = _Cell(value_178)
                    _stmt_stack[-1].append(value_179)
                    value_180 = _Cell("Ge")
                    _stmt_stack[-1].append(value_180)
                    value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_176, value_179, value_180)
                    value_182 = value_181
                    value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                    _stmt_stack[-1].append(value_183)
                    value_184 = _Cell(value_183)
                    _stmt_stack[-1].append(value_184)
                    value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_184)
                    if value_185:
                        value_187 = state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7.get()
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell("c256")
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_188, value_189)
                        _stmt_stack[-1].append(value_190)
                        value_186 = value_190
                    else:
                        value_191 = state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34.get()
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell("c16")
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_192, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_186 = value_194
                    value_168 = value_186
                value_195 = _Cell(value_168)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_159, value_195)
            except (_Return, _Thrown) as _stmt_error:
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
                value_197 = local_t2p_l143_6d81c35155_11
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_201 = _Cell("Math")
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(True)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_201, value_202)
                        _stmt_stack[-1].append(value_203)
                        local_t2p_l155_a896252f35_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_203)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_205 = local_t2p_l155_a896252f35_203
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = "abs"
                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_206, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l156_cfe87aebb9_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_210)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_212 = local_t2p_l155_a896252f35_203
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l156_cfe87aebb9_210
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_213, value_215)
                        _stmt_stack[-1].append(value_216)
                        local_t2p_l157_50fb04dc1b_216 = value_216
                        _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_216)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_218 = local_t2p_l157_50fb04dc1b_216
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = local_t2p_l155_a896252f35_203
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = local_t2p_l156_cfe87aebb9_210
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_224 = local_t2p_l142_7614050236_7.get()
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _roots.keep(_Vector([value_227], 1))
                            local_t2p_l158_d72a5b5a82_228 = _roots.bind(_Cell(value_228))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_230 = _roots.keep(local_t2p_l158_d72a5b5a82_228)
                        value_231 = value_230
                    value_232 = _Cell(value_231)
                    _stmt_stack[-1].append(value_232)
                    value_233 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_219, value_221, value_223, value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = value_233
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = local_t2p_l143_6d81c35155_11
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell("length")
                _stmt_stack[-1].append(value_240)
                value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_232313f05355.fn_t2p_rt_core_ts_jsRemainder_366830____c82243c4b1(state, value_235, value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_200, value_244)
                _stmt_stack[-1].append(value_245)
                _roots.operands[0].append(value_245)
                return value_245
            except (_Return, _Thrown) as _stmt_error:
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
                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_246)
                return value_246
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59 = False
def fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59, unit_4d89f1d7a209, unit_8072cb8ae5db, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59 = True
    with state._heap.frame(state, (local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l432_a407c87dff_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("ctx")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l434_82ee72bd7a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l434_82ee72bd7a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "effect"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l435_db9aa165d2_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l435_db9aa165d2_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l434_82ee72bd7a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l435_db9aa165d2_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l436_f9299e6a57_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l436_f9299e6a57_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l436_f9299e6a57_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l434_82ee72bd7a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l435_db9aa165d2_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = _Cell("")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(0.0)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(True)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l431_a3c7a6ae7b_0.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l432_a407c87dff_1.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l433_9754cc4ce1_2.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            def value_39(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_40 = capture0.get()
                                    value_41 = _Cell(value_40)
                                    value_42 = capture1.get()
                                    value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                                    value_44 = _Cell(value_43)
                                    value_45 = capture2.get()
                                    value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                                    value_47 = _Cell(value_46)
                                    return value_39(value_41, value_44, value_47)
                                return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b), (state, capture0, capture1, capture2,))
                            value_48 = _roots.keep(value_39(value_34, value_36, value_38))
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_28, value_29, value_30, value_31, value_32, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = "ctx.logger.exporter()"
                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_51, value_54], 2))
                            local_t2p_l437_889804e607_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l437_889804e607_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d = False
def fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d(state, local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1, local_t2p_l509_30ff9f5cf5_2, local_t2p_l510_f728cb540b_3):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_ffc8b0d74469
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_f as unit_ffc8b0d74469
        _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d = True
    with state._heap.frame(state, (local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1, local_t2p_l509_30ff9f5cf5_2, local_t2p_l510_f728cb540b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l508_c00033ee7a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("bufferSize")
                _stmt_stack[-1].append(value_7)
                value_8 = 1000.0
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_6, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l508_c00033ee7a_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("buffer")
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l511_fda375da5f_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l511_fda375da5f_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_13, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l508_c00033ee7a_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("ctx")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_24, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l508_c00033ee7a_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("_snMessage")
                _stmt_stack[-1].append(value_31)
                value_32 = 0.0
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_30, value_31, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l508_c00033ee7a_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("_snExporter")
                _stmt_stack[-1].append(value_38)
                value_39 = 0.0
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_37, value_38, value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l508_c00033ee7a_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("exporters")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("Map")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        value_50 = _Vector([], 0)
                        local_t2p_l512_06d1e42187_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l512_06d1e42187_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_49, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_44, value_45, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = _Cell("tracker")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l513_e75f8ec5d5_60 = value_60
                _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_60)
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = _Cell("self")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l514_a1b60fd3d9_64 = value_64
                _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l513_e75f8ec5d5_60
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l515_5a7553e71f_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l515_5a7553e71f_68
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("property")
                        _stmt_stack[-1].append(value_72)
                        value_73 = "ctx"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_75)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = local_t2p_l515_5a7553e71f_68
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("noShadow")
                        _stmt_stack[-1].append(value_79)
                        value_80 = True
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_78, value_79, value_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = local_t2p_l515_5a7553e71f_68
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_86)
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l514_a1b60fd3d9_64
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("createCallable")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("createCallable")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_91, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_98 = "logger"
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("joinPrototype")
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("joinPrototype")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_102, value_103, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_109 = _Cell("Object")
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(True)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                                        _stmt_stack[-1].append(value_111)
                                        local_t2p_l516_ae30b01bc5_111 = value_111
                                        _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_111)
                                    with _roots.heap.statement_context:
                                        value_113 = local_t2p_l516_ae30b01bc5_111
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = "getPrototypeOf"
                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        local_t2p_l517_0d317d136f_118 = value_118
                                        _roots.scopes[-1].append(local_t2p_l517_0d317d136f_118)
                                    with _roots.heap.statement_context:
                                        value_120 = local_t2p_l516_ae30b01bc5_111
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l517_0d317d136f_118
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                                        _stmt_stack[-1].append(value_124)
                                        local_t2p_l518_0660c091ee_124 = value_124
                                        _roots.scopes[-1].append(local_t2p_l518_0660c091ee_124)
                                    value_126 = local_t2p_l518_0660c091ee_124
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l516_ae30b01bc5_111
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l517_0d317d136f_118
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_132 = local_t2p_l508_c00033ee7a_1.get()
                                            value_133 = _Cell(value_132)
                                            value_134 = _Vector([value_133], 1)
                                            local_t2p_l519_8cffd8b1b1_134 = _roots.bind(_Cell(value_134))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_136 = _roots.keep(local_t2p_l519_8cffd8b1b1_134)
                                        value_137 = value_136
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = value_139
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = _Cell("Function")
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(True)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_142, value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell("prototype")
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _roots.keep(_Vector([value_141, value_148], 2))
                                local_t2p_l520_24a0ed1c81_149 = _roots.bind(_Cell(value_149))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_151 = _roots.keep(local_t2p_l520_24a0ed1c81_149)
                            value_152 = value_151
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell("joinPrototype")
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(True)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_106, value_108, value_153, value_154, value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l513_e75f8ec5d5_60
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _roots.keep(_Vector([value_100, value_157, value_161], 3))
                        local_t2p_l521_fb7dbd9e24_162 = _roots.bind(_Cell(value_162))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_164 = _roots.keep(local_t2p_l521_fb7dbd9e24_162)
                    value_165 = value_164
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("createCallable")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(True)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_95, value_97, value_166, value_167, value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_170)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_172 = _Cell("Object")
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(True)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_172, value_173)
                        _stmt_stack[-1].append(value_174)
                        local_t2p_l522_60f1e343f3_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_174)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_176 = local_t2p_l522_60f1e343f3_174
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = "assign"
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_177, value_180)
                        _stmt_stack[-1].append(value_181)
                        local_t2p_l523_dc52ff6926_181 = value_181
                        _roots.scopes[-1].append(local_t2p_l523_dc52ff6926_181)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_183 = local_t2p_l522_60f1e343f3_174
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l523_dc52ff6926_181
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_184, value_186)
                        _stmt_stack[-1].append(value_187)
                        local_t2p_l524_fe15ee999e_187 = value_187
                        _roots.scopes[-1].append(local_t2p_l524_fe15ee999e_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = local_t2p_l524_fe15ee999e_187
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l522_60f1e343f3_174
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l523_dc52ff6926_181
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l514_a1b60fd3d9_64
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l508_c00033ee7a_1.get()
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _roots.keep(_Vector([value_198, value_200], 2))
                            local_t2p_l525_a3d70e171d_201 = _roots.bind(_Cell(value_201))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_203 = _roots.keep(local_t2p_l525_a3d70e171d_201)
                        value_204 = value_203
                    value_205 = _Cell(value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_190, value_192, value_194, value_205)
                    _stmt_stack[-1].append(value_206)
                    value_207 = value_206
            except (_Return, _Thrown) as _stmt_error:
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
                        value_208 = local_t2p_l514_a1b60fd3d9_64
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l526_573d1a5220_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_210)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_212 = "ctx"
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        local_t2p_l527_e0c5459c24_213 = value_213
                        _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_213)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_215 = local_t2p_l509_30ff9f5cf5_2.get()
                            local_t2p_l528_c499f3437c_215 = value_215
                            _roots.scopes[-1].append(local_t2p_l528_c499f3437c_215)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_217 = local_t2p_l526_573d1a5220_210
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = local_t2p_l527_e0c5459c24_213
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = local_t2p_l528_c499f3437c_215
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell(True)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_218, value_220, value_222, value_223)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_225 = local_t2p_l528_c499f3437c_215
                        value_226 = value_225
                    value_227 = _roots.keep(value_226)
            except (_Return, _Thrown) as _stmt_error:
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
                value_228 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_231)
                value_232 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_229, value_230, value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_236 = local_t2p_l514_a1b60fd3d9_64
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell("symbols")
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell("symbols")
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_241, value_242, value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell("tracker")
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_245, value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = local_t2p_l513_e75f8ec5d5_60
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _roots.keep(_Vector([value_239, value_248, value_252], 3))
                        local_t2p_l529_e1ecbfe862_253 = _roots.bind(_Cell(value_253))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_255 = _roots.keep(local_t2p_l529_e1ecbfe862_253)
                    value_256 = value_255
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(True)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_233, value_235, value_257, value_258, value_259)
                _stmt_stack[-1].append(value_260)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_261 = local_t2p_l514_a1b60fd3d9_64
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262)
                        _stmt_stack[-1].append(value_263)
                        local_t2p_l530_ba9203539e_263 = value_263
                        _roots.scopes[-1].append(local_t2p_l530_ba9203539e_263)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_265 = local_t2p_l530_ba9203539e_263
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = "exporter"
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_266, value_269)
                        _stmt_stack[-1].append(value_270)
                        local_t2p_l531_fc838e851f_270 = value_270
                        _roots.scopes[-1].append(local_t2p_l531_fc838e851f_270)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_272 = local_t2p_l530_ba9203539e_263
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = local_t2p_l531_fc838e851f_270
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_273, value_275)
                        _stmt_stack[-1].append(value_276)
                        local_t2p_l532_691e756ac2_276 = value_276
                        _roots.scopes[-1].append(local_t2p_l532_691e756ac2_276)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_278 = local_t2p_l532_691e756ac2_276
                    value_279 = _Cell(value_278)
                    _stmt_stack[-1].append(value_279)
                    value_280 = local_t2p_l530_ba9203539e_263
                    value_281 = _Cell(value_280)
                    _stmt_stack[-1].append(value_281)
                    value_282 = local_t2p_l531_fc838e851f_270
                    value_283 = _Cell(value_282)
                    _stmt_stack[-1].append(value_283)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_284 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_284)
                                    local_t2p_l533_ecda6dd5e5_284 = value_284
                                    _roots.scopes[-1].append(local_t2p_l533_ecda6dd5e5_284)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_286 = local_t2p_l533_ecda6dd5e5_284
                                    value_287 = _Cell(value_286)
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = _Cell("colors")
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = 3.0
                                    value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_289,))
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _Cell(value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_287, value_288, value_291)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_293 = local_t2p_l533_ecda6dd5e5_284
                                    value_294 = _Cell(value_293)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell("export")
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = _Cell("export")
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell("")
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell(False)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = _Cell(True)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = local_t2p_l507_974132fc1e_0.get()
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = local_t2p_l514_a1b60fd3d9_64
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    def value_305(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_306 = capture0.get()
                                            value_307 = _Cell(value_306)
                                            value_308 = capture1.get()
                                            value_309 = _Cell(value_308)
                                            return value_305(value_307, value_309)
                                        return _Function(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea, invoke, clone, state._function_code(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea), (state, capture0, capture1,))
                                    value_310 = _roots.keep(value_305(value_302, value_304))
                                    value_311 = _Cell(value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_296, value_297, value_298, value_299, value_300, value_311)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = _Cell(value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_294, value_295, value_313)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_315 = local_t2p_l533_ecda6dd5e5_284
                                value_316 = value_315
                            value_317 = _Cell(value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = _roots.keep(_Vector([value_317], 1))
                            local_t2p_l534_4bfc2a95c8_318 = _roots.bind(_Cell(value_318))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_320 = _roots.keep(local_t2p_l534_4bfc2a95c8_318)
                        value_321 = value_320
                    value_322 = _Cell(value_321)
                    _stmt_stack[-1].append(value_322)
                    value_323 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_279, value_281, value_283, value_322)
                    _stmt_stack[-1].append(value_323)
                    value_324 = value_323
            except (_Return, _Thrown) as _stmt_error:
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
                value_325 = local_t2p_l514_a1b60fd3d9_64
                value_326 = _Cell(value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326)
                _stmt_stack[-1].append(value_327)
                _roots.operands[0].append(value_327)
                return value_327
            except (_Return, _Thrown) as _stmt_error:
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
                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_328)
                return value_328
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a = False
def fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
