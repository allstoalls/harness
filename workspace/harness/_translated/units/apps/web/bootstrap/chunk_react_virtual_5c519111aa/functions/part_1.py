# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e = False
def fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, local_t2p_l50_a93244f920_4, local_t2p_l51_495981ac44_5, local_t2p_l52_4223434bf1_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e, unit_c5fed1039dd5, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, local_t2p_l50_a93244f920_4, local_t2p_l51_495981ac44_5, local_t2p_l52_4223434bf1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l47_e24738c294_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l48_6e13c3f6c3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l52_4223434bf1_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l49_dfa465f779_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l50_a93244f920_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l51_495981ac44_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l52_4223434bf1_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l52_4223434bf1_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l52_4223434bf1_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(2.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d = False
def fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l315_124c45f2b1_2, local_t2p_l316_152145f1e3_3, local_t2p_l317_421895d534_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d, unit_8ce6fe68a7a5, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d = True
    with state._heap.frame(state, (local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l315_124c45f2b1_2, local_t2p_l316_152145f1e3_3, local_t2p_l317_421895d534_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l317_421895d534_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l314_1c638b37ab_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l315_124c45f2b1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l317_421895d534_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea = False
def fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea(state, local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l373_fd1ef3ff75_6, local_t2p_l374_9ec5c4477e_7, local_t2p_l375_d66d67585e_8, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea = True
    with state._heap.frame(state, (local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l373_fd1ef3ff75_6, local_t2p_l374_9ec5c4477e_7, local_t2p_l375_d66d67585e_8, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("_a")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l378_4cbf8bf8ea_14 = value_14
                _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l378_4cbf8bf8ea_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("state")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l379_bc5cb47596_23 = value_23
                _roots.scopes[-1].append(local_t2p_l379_bc5cb47596_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("shouldRerender")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l380_2a14d53fa9_27 = value_27
                _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l379_bc5cb47596_23
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l371_6ecd3c440e_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("current")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l380_2a14d53fa9_27
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = True
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l379_bc5cb47596_23
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("enabled")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = _Cell("range")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(False)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_53, value_54)
                            _stmt_stack[-1].append(value_55)
                            local_t2p_l381_1f63369ed3_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_57 = _Cell("prev")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            local_t2p_l382_eec980ca0d_59 = _roots.bind(_Cell(value_59))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l372_e9c71ca793_5.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            with _roots.heap.scope_context:
                                try:
                                    value_67 = local_t2p_l376_fb16f85676_9.get()
                                    value_68 = _Cell(value_67)
                                    value_69 = _Vector([value_68], 1)
                                    local_t2p_l383_c3ad26a57c_69 = _roots.bind(_Cell(value_69))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_71 = _roots.keep(local_t2p_l383_c3ad26a57c_69)
                                value_72 = value_71
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("applyDirectStyles")
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_64, value_66, value_73, value_74, value_75)
                            _stmt_stack[-1].append(value_76)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_77 = local_t2p_l381_1f63369ed3_55.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l376_fb16f85676_9.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell("range")
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_83)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_85 = local_t2p_l382_eec980ca0d_59.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l379_bc5cb47596_23
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell("prevRange")
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_93)
                        except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_95():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_96 = local_t2p_l382_eec980ca0d_59.get()
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_99)
                                                    value_101 = not (value_100)
                                                    value_102 = value_101
                                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                                                    _stmt_stack[-1].append(value_103)
                                                    local_t2p_l384_0b8bfe78f7_103 = _roots.bind(_Cell(value_103))
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_105 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_105:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_106 = local_t2p_l384_0b8bfe78f7_103.get()
                                                                _stmt_stack[-1].append(value_106)
                                                                value_107 = _Cell(value_106)
                                                                _stmt_stack[-1].append(value_107)
                                                                value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_107)
                                                                value_109 = not (value_108)
                                                                if value_109:
                                                                    with _roots.heap.statement_context:
                                                                        value_110 = local_t2p_l382_eec980ca0d_59.get()
                                                                        _stmt_stack[-1].append(value_110)
                                                                        value_111 = _Cell(value_110)
                                                                        _stmt_stack[-1].append(value_111)
                                                                        value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                                                                        _stmt_stack[-1].append(value_112)
                                                                        value_113 = _Cell(value_112)
                                                                        _stmt_stack[-1].append(value_113)
                                                                        value_114 = _Cell("isScrolling")
                                                                        _stmt_stack[-1].append(value_114)
                                                                        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_113, value_114)
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = _Cell(value_115)
                                                                        _stmt_stack[-1].append(value_116)
                                                                        value_117 = local_t2p_l376_fb16f85676_9.get()
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = _Cell(value_117)
                                                                        _stmt_stack[-1].append(value_118)
                                                                        value_119 = _Cell("isScrolling")
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = _Cell(value_120)
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_116, value_121)
                                                                        value_123 = not (value_122)
                                                                        value_124 = value_123
                                                                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                                                                        _stmt_stack[-1].append(value_125)
                                                                        local_t2p_l384_0b8bfe78f7_103.value = value_125
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_126 = local_t2p_l384_0b8bfe78f7_103.get()
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = _Cell(value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_127)
                                                                value_129 = not (value_128)
                                                                if value_129:
                                                                    with _roots.heap.statement_context:
                                                                        value_130 = local_t2p_l382_eec980ca0d_59.get()
                                                                        _stmt_stack[-1].append(value_130)
                                                                        value_131 = _Cell(value_130)
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = _Cell(value_132)
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell("startIndex")
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                                                                        _stmt_stack[-1].append(value_135)
                                                                        value_136 = _Cell(value_135)
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = local_t2p_l381_1f63369ed3_55.get()
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = _Cell(value_137)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _Cell(value_139)
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = _Cell(value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_140, value_142)
                                                                        value_144 = value_143
                                                                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = _Cell(value_145)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                                                        if value_147:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_149 = 0.0
                                                                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_149,))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_151)
                                                                                value_152 = value_151
                                                                            value_148 = value_152
                                                                        else:
                                                                            value_153 = local_t2p_l381_1f63369ed3_55.get()
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = _Cell(value_153)
                                                                            _stmt_stack[-1].append(value_154)
                                                                            value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154)
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = _Cell(value_155)
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = _Cell("startIndex")
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_156, value_157)
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_148 = value_158
                                                                        value_159 = _Cell(value_148)
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_136, value_159)
                                                                        value_161 = not (value_160)
                                                                        value_162 = value_161
                                                                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                                                                        _stmt_stack[-1].append(value_163)
                                                                        local_t2p_l384_0b8bfe78f7_103.value = value_163
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_164 = local_t2p_l384_0b8bfe78f7_103.get()
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_165)
                                                                value_167 = not (value_166)
                                                                if value_167:
                                                                    with _roots.heap.statement_context:
                                                                        value_168 = local_t2p_l382_eec980ca0d_59.get()
                                                                        _stmt_stack[-1].append(value_168)
                                                                        value_169 = _Cell(value_168)
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_171 = _Cell(value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = _Cell("endIndex")
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_171, value_172)
                                                                        _stmt_stack[-1].append(value_173)
                                                                        value_174 = _Cell(value_173)
                                                                        _stmt_stack[-1].append(value_174)
                                                                        value_175 = local_t2p_l381_1f63369ed3_55.get()
                                                                        _stmt_stack[-1].append(value_175)
                                                                        value_176 = _Cell(value_175)
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                                                                        _stmt_stack[-1].append(value_177)
                                                                        value_178 = _Cell(value_177)
                                                                        _stmt_stack[-1].append(value_178)
                                                                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = _Cell(value_179)
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_178, value_180)
                                                                        value_182 = value_181
                                                                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = _Cell(value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_184)
                                                                        if value_185:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_187 = 0.0
                                                                                    value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_187,))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_189)
                                                                                value_190 = value_189
                                                                            value_186 = value_190
                                                                        else:
                                                                            value_191 = local_t2p_l381_1f63369ed3_55.get()
                                                                            _stmt_stack[-1].append(value_191)
                                                                            value_192 = _Cell(value_191)
                                                                            _stmt_stack[-1].append(value_192)
                                                                            value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                                                                            _stmt_stack[-1].append(value_193)
                                                                            value_194 = _Cell(value_193)
                                                                            _stmt_stack[-1].append(value_194)
                                                                            value_195 = _Cell("endIndex")
                                                                            _stmt_stack[-1].append(value_195)
                                                                            value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_186 = value_196
                                                                        value_197 = _Cell(value_186)
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_174, value_197)
                                                                        value_199 = not (value_198)
                                                                        value_200 = value_199
                                                                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
                                                                        _stmt_stack[-1].append(value_201)
                                                                        local_t2p_l384_0b8bfe78f7_103.value = value_201
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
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
                                                value_202 = local_t2p_l384_0b8bfe78f7_103.get()
                                                _stmt_stack[-1].append(value_202)
                                                value_203 = value_202
                                            return value_203
                                        value_204 = _roots.keep(value_95())
                                        local_t2p_l385_56d5c46ce1_204 = value_204
                                        _roots.scopes[-1].append(local_t2p_l385_56d5c46ce1_204)
                                    _stmt_stack.append([])
                                    try:
                                        value_206 = local_t2p_l380_2a14d53fa9_27
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = local_t2p_l385_56d5c46ce1_204
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_207, value_209)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_211 = local_t2p_l385_56d5c46ce1_204
                                    value_212 = value_211
                                value_213 = _roots.keep(value_212)
                        with _roots.heap.statement_context:
                            value_214 = local_t2p_l380_2a14d53fa9_27
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_217)
                            if value_218:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_219 = local_t2p_l379_bc5cb47596_23
                                            value_220 = _Cell(value_219)
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                                            _stmt_stack[-1].append(value_221)
                                            local_t2p_l386_24bcf44e94_221 = _roots.bind(_Cell(value_221))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_223 = "prevRange"
                                            value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                            local_t2p_l387_4172b1a838_224 = _roots.bind(_Cell(value_224))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_226():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_227 = local_t2p_l381_1f63369ed3_55.get()
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = _Cell(value_227)
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_230)
                                                    if value_231:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_233 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_233)
                                                                local_t2p_l388_6f31287587_233 = value_233
                                                                _roots.scopes[-1].append(local_t2p_l388_6f31287587_233)
                                                            with _roots.heap.statement_context:
                                                                value_235 = local_t2p_l388_6f31287587_233
                                                                value_236 = _Cell(value_235)
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = _Cell("startIndex")
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = local_t2p_l381_1f63369ed3_55.get()
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = _Cell(value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                value_241 = _Cell(value_240)
                                                                _stmt_stack[-1].append(value_241)
                                                                value_242 = _Cell("startIndex")
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_241, value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = _Cell(value_243)
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_236, value_237, value_244)
                                                            with _roots.heap.statement_context:
                                                                value_246 = local_t2p_l388_6f31287587_233
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = _Cell("endIndex")
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = local_t2p_l381_1f63369ed3_55.get()
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = _Cell("endIndex")
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_252, value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_247, value_248, value_255)
                                                            with _roots.heap.statement_context:
                                                                value_257 = local_t2p_l388_6f31287587_233
                                                                value_258 = _Cell(value_257)
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell("isScrolling")
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = local_t2p_l376_fb16f85676_9.get()
                                                                _stmt_stack[-1].append(value_260)
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = _Cell("isScrolling")
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = _Cell(value_263)
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_258, value_259, value_264)
                                                            value_266 = local_t2p_l388_6f31287587_233
                                                            value_267 = value_266
                                                        value_232 = value_267
                                                    else:
                                                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_268)
                                                        value_232 = value_268
                                                    local_t2p_l389_3da7494dc8_268 = value_232
                                                    _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_268)
                                                _stmt_stack.append([])
                                                try:
                                                    value_270 = local_t2p_l386_24bcf44e94_221.get()
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = _Cell(value_270)
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = local_t2p_l387_4172b1a838_224.get()
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = _Cell(value_272)
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = local_t2p_l389_3da7494dc8_268
                                                    value_275 = _Cell(value_274)
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = _Cell(True)
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_271, value_273, value_275, value_276)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_278 = local_t2p_l389_3da7494dc8_268
                                                value_279 = value_278
                                            return value_279
                                        value_280 = _roots.keep(value_226())
                                        value_281 = value_280
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_282 = local_t2p_l380_2a14d53fa9_27
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_285)
                if value_286:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_287 = local_t2p_l368_362cc58a57_1.get()
                                local_t2p_l390_a7b6cdc305_287 = value_287
                                _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_287)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_289 = local_t2p_l390_a7b6cdc305_287
                            value_290 = _Cell(value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_290)
                            if value_291:
                                value_293 = local_t2p_l377_3c3776ac74_10.get()
                                _stmt_stack[-1].append(value_293)
                                value_292 = value_293
                            else:
                                value_294 = local_t2p_l390_a7b6cdc305_287
                                value_292 = value_294
                            value_295 = _roots.keep(value_292)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_296)
                        if value_297:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_298 = 0.0
                                        value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_298,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_300 = local_t2p_l367_14d9630820_0.get()
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell("flushSync")
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_303, value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = value_305
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_308)
                                value_309 = _Cell(value_308)
                                _stmt_stack[-1].append(value_309)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_310 = local_t2p_l370_2b87c65c33_3.get()
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = _Cell(value_310)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311)
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _Cell(value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _roots.keep(_Vector([value_313], 1))
                                        local_t2p_l391_0a6d4143c5_314 = _roots.bind(_Cell(value_314))
                                    value_316 = _roots.keep(local_t2p_l391_0a6d4143c5_314)
                                    value_317 = value_316
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = _Cell("")
                                _stmt_stack[-1].append(value_319)
                                value_320 = _Cell(False)
                                _stmt_stack[-1].append(value_320)
                                value_321 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_307, value_309, value_318, value_319, value_320)
                                _stmt_stack[-1].append(value_321)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_322 = local_t2p_l370_2b87c65c33_3.get()
                                _stmt_stack[-1].append(value_322)
                                value_323 = _Cell(value_322)
                                _stmt_stack[-1].append(value_323)
                                value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                _stmt_stack[-1].append(value_324)
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_326)
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                with _roots.heap.scope_context:
                                    try:
                                        value_328 = _Vector([], 0)
                                        local_t2p_l392_0156687b58_328 = _roots.bind(_Cell(value_328))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_330 = _roots.keep(local_t2p_l392_0156687b58_328)
                                    value_331 = value_330
                                value_332 = _Cell(value_331)
                                _stmt_stack[-1].append(value_332)
                                value_333 = _Cell("rerender")
                                _stmt_stack[-1].append(value_333)
                                value_334 = _Cell(True)
                                _stmt_stack[-1].append(value_334)
                                value_335 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_325, value_327, value_332, value_333, value_334)
                                _stmt_stack[-1].append(value_335)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_336 = local_t2p_l369_94f30f14f9_2.get()
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell("onChange")
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_337, value_338)
                                    _stmt_stack[-1].append(value_339)
                                    local_t2p_l393_684f42a4bb_339 = value_339
                                    _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_339)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_341 = local_t2p_l378_4cbf8bf8ea_14
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = local_t2p_l393_684f42a4bb_339
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_342, value_344)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_346 = local_t2p_l393_684f42a4bb_339
                                value_347 = value_346
                            value_348 = _roots.keep(value_347)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_350)
                        value_351 = _Cell(value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_349, value_351)
                        value_353 = value_352
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_353,))
                        _stmt_stack[-1].append(value_354)
                        local_t2p_l394_ee865972b1_354 = value_354
                        _roots.scopes[-1].append(local_t2p_l394_ee865972b1_354)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_356 = local_t2p_l394_ee865972b1_354
                    value_357 = _Cell(value_356)
                    _stmt_stack[-1].append(value_357)
                    value_358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_357)
                    if value_358:
                        value_360 = local_t2p_l394_ee865972b1_354
                        value_359 = value_360
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_361 = local_t2p_l378_4cbf8bf8ea_14
                                value_362 = _Cell(value_361)
                                _stmt_stack[-1].append(value_362)
                                value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                                _stmt_stack[-1].append(value_363)
                                local_t2p_l395_a63f6b0a08_363 = value_363
                                _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_363)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_365 = local_t2p_l395_a63f6b0a08_363
                                value_366 = _Cell(value_365)
                                _stmt_stack[-1].append(value_366)
                                value_367 = "call"
                                value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                                _stmt_stack[-1].append(value_368)
                                value_369 = _Cell(value_368)
                                _stmt_stack[-1].append(value_369)
                                value_370 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_366, value_369)
                                _stmt_stack[-1].append(value_370)
                                local_t2p_l396_9ca710b6bd_370 = value_370
                                _roots.scopes[-1].append(local_t2p_l396_9ca710b6bd_370)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_372 = local_t2p_l395_a63f6b0a08_363
                                value_373 = _Cell(value_372)
                                _stmt_stack[-1].append(value_373)
                                value_374 = local_t2p_l396_9ca710b6bd_370
                                value_375 = _Cell(value_374)
                                _stmt_stack[-1].append(value_375)
                                value_376 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_373, value_375)
                                _stmt_stack[-1].append(value_376)
                                local_t2p_l397_42544d1d8d_376 = value_376
                                _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_376)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_378 = local_t2p_l397_42544d1d8d_376
                            value_379 = _Cell(value_378)
                            _stmt_stack[-1].append(value_379)
                            value_380 = local_t2p_l395_a63f6b0a08_363
                            value_381 = _Cell(value_380)
                            _stmt_stack[-1].append(value_381)
                            value_382 = local_t2p_l396_9ca710b6bd_370
                            value_383 = _Cell(value_382)
                            _stmt_stack[-1].append(value_383)
                            with _roots.heap.scope_context:
                                try:
                                    value_384 = local_t2p_l369_94f30f14f9_2.get()
                                    value_385 = _Cell(value_384)
                                    value_386 = local_t2p_l376_fb16f85676_9.get()
                                    value_387 = _Cell(value_386)
                                    value_388 = local_t2p_l377_3c3776ac74_10.get()
                                    value_389 = _Cell(value_388)
                                    value_390 = _Vector([value_385, value_387, value_389], 3)
                                    local_t2p_l398_6356d2a8f4_390 = _roots.bind(_Cell(value_390))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_392 = _roots.keep(local_t2p_l398_6356d2a8f4_390)
                                value_393 = value_392
                            value_394 = _Cell(value_393)
                            _stmt_stack[-1].append(value_394)
                            value_395 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_379, value_381, value_383, value_394)
                            _stmt_stack[-1].append(value_395)
                            value_396 = value_395
                        value_359 = value_396
                    value_397 = _roots.keep(value_359)
            except (_Return, _Thrown) as _stmt_error:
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
                value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_398)
                return value_398
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87 = False
def fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87(state, local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1, local_t2p_l411_d1da75cbbd_2, local_t2p_l412_d6f2a82f83_3, local_t2p_l413_db0194291d_4, local_t2p_l414_2e85eb511f_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87 = True
    with state._heap.frame(state, (local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1, local_t2p_l411_d1da75cbbd_2, local_t2p_l412_d6f2a82f83_3, local_t2p_l413_db0194291d_4, local_t2p_l414_2e85eb511f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("state")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l415_301f0c8f2d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l415_301f0c8f2d_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l409_9f61996219_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("current")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_21 = local_t2p_l415_301f0c8f2d_9
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l416_80449e707c_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l416_80449e707c_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = "container"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        local_t2p_l417_d86c330bbb_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_26)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l414_2e85eb511f_5.get()
                            local_t2p_l418_86f5d81ddc_28 = value_28
                            _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_28)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l416_80449e707c_23
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l417_d86c330bbb_26
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l418_86f5d81ddc_28
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_31, value_33, value_35, value_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = local_t2p_l418_86f5d81ddc_28
                        value_39 = value_38
                    value_40 = _roots.keep(value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l415_301f0c8f2d_9
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l419_2e543eb58d_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = "lastSize"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        local_t2p_l420_2323411c5e_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l420_2323411c5e_46)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l421_8683cd7679_48 = value_48
                            _roots.scopes[-1].append(local_t2p_l421_8683cd7679_48)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l419_2e543eb58d_43
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l420_2323411c5e_46
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l421_8683cd7679_48
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_51, value_53, value_55, value_56)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = local_t2p_l421_8683cd7679_48
                        value_59 = value_58
                    value_60 = _roots.keep(value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_61 = local_t2p_l414_2e85eb511f_5.get()
                        local_t2p_l422_e0d8907585_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l422_e0d8907585_61)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l422_e0d8907585_61
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                    if value_65:
                        value_67 = local_t2p_l415_301f0c8f2d_9
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("enabled")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_66 = value_72
                    else:
                        value_73 = local_t2p_l422_e0d8907585_61
                        value_66 = value_73
                    value_74 = _roots.keep(value_66)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_75)
                if value_76:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_77 = _Cell("total")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_77, value_78)
                            _stmt_stack[-1].append(value_79)
                            local_t2p_l423_fc274b76e1_79 = value_79
                            _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_79)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_81 = _Cell("axis")
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(False)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_81, value_82)
                            _stmt_stack[-1].append(value_83)
                            local_t2p_l424_7b20a309d4_83 = value_83
                            _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_83)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_85 = local_t2p_l423_fc274b76e1_79
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l410_988862de5b_1.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l425_ecf64a3b95_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l425_ecf64a3b95_89
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = "getTotalSize"
                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    local_t2p_l426_7af04a8f4d_96 = value_96
                                    _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l425_ecf64a3b95_89
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l426_7af04a8f4d_96
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    local_t2p_l427_7597dba74e_102 = value_102
                                    _roots.scopes[-1].append(local_t2p_l427_7597dba74e_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_104 = local_t2p_l427_7597dba74e_102
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l425_ecf64a3b95_89
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l426_7af04a8f4d_96
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_110 = _Vector([], 0)
                                        local_t2p_l428_bb839307d8_110 = _roots.bind(_Cell(value_110))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_112 = _roots.keep(local_t2p_l428_bb839307d8_110)
                                    value_113 = value_112
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = value_115
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_117)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_119 = local_t2p_l415_301f0c8f2d_9
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    local_t2p_l429_566fb868c4_121 = value_121
                                    _roots.scopes[-1].append(local_t2p_l429_566fb868c4_121)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_123 = "lastSize"
                                    value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                    local_t2p_l430_688a88d892_124 = value_124
                                    _roots.scopes[-1].append(local_t2p_l430_688a88d892_124)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_126 = local_t2p_l423_fc274b76e1_79
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                        _stmt_stack[-1].append(value_128)
                                        local_t2p_l431_a3c7a6ae7b_128 = value_128
                                        _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_128)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_130 = local_t2p_l429_566fb868c4_121
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = local_t2p_l430_688a88d892_124
                                        value_133 = _Cell(value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = local_t2p_l431_a3c7a6ae7b_128
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(True)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_131, value_133, value_135, value_136)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_138 = local_t2p_l431_a3c7a6ae7b_128
                                    value_139 = value_138
                                value_140 = _roots.keep(value_139)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_141 = local_t2p_l424_7b20a309d4_83
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l410_988862de5b_1.get()
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell("options")
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_146, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell("horizontal")
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_152)
                            if value_153:
                                value_155 = "width"
                                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                                _stmt_stack[-1].append(value_156)
                                value_154 = value_156
                            else:
                                value_157 = "height"
                                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                _stmt_stack[-1].append(value_158)
                                value_154 = value_158
                            value_159 = _Cell(value_154)
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_142, value_159)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_161 = local_t2p_l414_2e85eb511f_5.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell("style")
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                                    _stmt_stack[-1].append(value_164)
                                    local_t2p_l432_a407c87dff_164 = value_164
                                    _roots.scopes[-1].append(local_t2p_l432_a407c87dff_164)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_166 = local_t2p_l424_7b20a309d4_83
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                                    _stmt_stack[-1].append(value_168)
                                    local_t2p_l433_9754cc4ce1_168 = value_168
                                    _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_168)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    _stmt_stack.append([])
                                    try:
                                        value_170 = ""
                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = local_t2p_l423_fc274b76e1_79
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = "px"
                                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = _Cell(value_180)
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_178, value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = _Cell(value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_172, value_183)
                                        _stmt_stack[-1].append(value_184)
                                        local_t2p_l434_82ee72bd7a_184 = value_184
                                        _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_184)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_186 = local_t2p_l432_a407c87dff_164
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = local_t2p_l433_9754cc4ce1_168
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = local_t2p_l434_82ee72bd7a_184
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _Cell(True)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_187, value_189, value_191, value_192)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_194 = local_t2p_l434_82ee72bd7a_184
                                    value_195 = value_194
                                value_196 = _roots.keep(value_195)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_197)
                return value_197
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a = False
def fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a(state, local_t2p_l502_99e128b1e4_0, local_t2p_l503_ed16e6bea3_1, local_t2p_l504_6040cb87d3_2, local_t2p_l505_c54c4e8bce_3, local_t2p_l506_edb8dfdf9f_4, local_t2p_l507_974132fc1e_5, local_t2p_l508_c00033ee7a_6, local_t2p_l509_30ff9f5cf5_7, local_t2p_l510_f728cb540b_8):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a, unit_232313f05355, unit_30ef3e2726d9, unit_3d0c4d3b503e, unit_4029e073410b, unit_408a44ecdc23, unit_4d89f1d7a209, unit_4e31027b0653, unit_73e301235121, unit_8bbb157562b1, unit_8e3a9c397fa9, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_aeda36f2ade4, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a = True
    with state._heap.frame(state, (local_t2p_l502_99e128b1e4_0, local_t2p_l503_ed16e6bea3_1, local_t2p_l504_6040cb87d3_2, local_t2p_l505_c54c4e8bce_3, local_t2p_l506_edb8dfdf9f_4, local_t2p_l507_974132fc1e_5, local_t2p_l508_c00033ee7a_6, local_t2p_l509_30ff9f5cf5_7, local_t2p_l510_f728cb540b_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l510_f728cb540b_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructurable_395932___4a7d06e0ff(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l511_fda375da5f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l511_fda375da5f_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l511_fda375da5f_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("useFlushSync")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l512_06d1e42187_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l512_06d1e42187_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = local_t2p_l512_06d1e42187_17
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._equal_e18b50ad06c684(value_19, value_20)
                    if value_21:
                        value_23 = True
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_22 = value_24
                    else:
                        value_25 = local_t2p_l512_06d1e42187_17
                        value_22 = value_25
                    value_26 = _roots.keep(value_22)
                local_t2p_l513_e75f8ec5d5_26 = value_26
                _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_28 = local_t2p_l511_fda375da5f_12
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("directDomUpdates")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l514_a1b60fd3d9_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l514_a1b60fd3d9_31
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_34)
                    value_35 = _storage._equal_e18b50ad06c684(value_33, value_34)
                    if value_35:
                        value_37 = False
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        value_36 = value_38
                    else:
                        value_39 = local_t2p_l514_a1b60fd3d9_31
                        value_36 = value_39
                    value_40 = _roots.keep(value_36)
                local_t2p_l515_5a7553e71f_40 = value_40
                _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_42 = local_t2p_l511_fda375da5f_12
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("directDomUpdatesMode")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l516_ae30b01bc5_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l516_ae30b01bc5_45
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_48)
                    value_49 = _storage._equal_e18b50ad06c684(value_47, value_48)
                    if value_49:
                        value_51 = "transform"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_50 = value_52
                    else:
                        value_53 = local_t2p_l516_ae30b01bc5_45
                        value_50 = value_53
                    value_54 = _roots.keep(value_50)
                local_t2p_l517_0d317d136f_54 = value_54
                _roots.scopes[-1].append(local_t2p_l517_0d317d136f_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l511_fda375da5f_12
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = "directDomUpdatesMode"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        value_60 = _Cell(value_59)
                        value_61 = "directDomUpdates"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        value_63 = _Cell(value_62)
                        value_64 = "useFlushSync"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        value_66 = _Cell(value_65)
                        value_67 = _Vector([value_60, value_63, value_66], 3)
                        local_t2p_l518_0660c091ee_67 = _roots.bind(_Cell(value_67))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l518_0660c091ee_67)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectRest_399658____e815a659df(state, value_57, value_71)
                _stmt_stack[-1].append(value_72)
                local_t2p_l519_8cffd8b1b1_72 = value_72
                _roots.scopes[-1].append(local_t2p_l519_8cffd8b1b1_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = _Cell("rerender")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(False)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l520_24a0ed1c81_76 = value_76
                _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = _Cell("directRef")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(False)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                local_t2p_l521_fb7dbd9e24_80 = value_80
                _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = _Cell("applyContainerSize")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(False)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                local_t2p_l522_60f1e343f3_84 = value_84
                _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = _Cell("applyDirectStyles")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(False)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l523_dc52ff6926_88 = value_88
                _roots.scopes[-1].append(local_t2p_l523_dc52ff6926_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(False)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_90, value_91)
                _stmt_stack[-1].append(value_92)
                local_t2p_l524_fe15ee999e_92 = value_92
                _roots.scopes[-1].append(local_t2p_l524_fe15ee999e_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = _Cell("instance")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(False)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_94, value_95)
                _stmt_stack[-1].append(value_96)
                local_t2p_l525_a3d70e171d_96 = value_96
                _roots.scopes[-1].append(local_t2p_l525_a3d70e171d_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l520_24a0ed1c81_76
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l502_99e128b1e4_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l526_573d1a5220_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l526_573d1a5220_102
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = "useReducer"
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_105, value_108)
                        _stmt_stack[-1].append(value_109)
                        local_t2p_l527_e0c5459c24_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l526_573d1a5220_102
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l527_e0c5459c24_109
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_112, value_114)
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l528_c499f3437c_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l528_c499f3437c_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = local_t2p_l528_c499f3437c_115
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = local_t2p_l526_573d1a5220_102
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = local_t2p_l527_e0c5459c24_109
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_123 = _Cell("")
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(1.0)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell("x=>x+1")
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(False)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(True)
                            _stmt_stack[-1].append(value_127)
                            def value_128():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_128()
                                return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba), (state, ))
                            value_129 = _roots.keep(value_128())
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_123, value_124, value_125, value_126, value_127, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = 0.0
                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_133,))
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _roots.keep(_Vector([value_132, value_135], 2))
                            local_t2p_l529_e1ecbfe862_136 = _roots.bind(_Cell(value_136))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_138 = _roots.keep(local_t2p_l529_e1ecbfe862_136)
                        value_139 = value_138
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_118, value_120, value_122, value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = value_141
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = 1.0
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_144,))
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_143, value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l521_fb7dbd9e24_80
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l502_99e128b1e4_0.get()
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l530_ba9203539e_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l530_ba9203539e_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l530_ba9203539e_154
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = "useRef"
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l531_fc838e851f_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l531_fc838e851f_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l530_ba9203539e_154
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l531_fc838e851f_161
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l532_691e756ac2_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l532_691e756ac2_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = local_t2p_l532_691e756ac2_167
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = local_t2p_l530_ba9203539e_154
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l531_fc838e851f_161
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_175 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_175)
                                    local_t2p_l533_ecda6dd5e5_175 = value_175
                                    _roots.scopes[-1].append(local_t2p_l533_ecda6dd5e5_175)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_177 = local_t2p_l533_ecda6dd5e5_175
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell("enabled")
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = local_t2p_l515_5a7553e71f_40
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_178, value_179, value_181)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_183 = local_t2p_l533_ecda6dd5e5_175
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell("mode")
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l517_0d317d136f_54
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_184, value_185, value_187)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l533_ecda6dd5e5_175
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell("container")
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_190, value_191, value_193)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_195 = local_t2p_l533_ecda6dd5e5_175
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell("lastSize")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_196, value_197, value_199)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_201 = local_t2p_l533_ecda6dd5e5_175
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell("lastPositions")
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell("WeakMap")
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(True)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_204, value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_208 = _Vector([], 0)
                                            local_t2p_l534_4bfc2a95c8_208 = _roots.bind(_Cell(value_208))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_210 = _roots.keep(local_t2p_l534_4bfc2a95c8_208)
                                        value_211 = value_210
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_207, value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_202, value_203, value_214)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_216 = local_t2p_l533_ecda6dd5e5_175
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell("prevRange")
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_217, value_218, value_220)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_222 = local_t2p_l533_ecda6dd5e5_175
                                value_223 = value_222
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = _roots.keep(_Vector([value_224], 1))
                            local_t2p_l535_ce7ac7303c_225 = _roots.bind(_Cell(value_225))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_227 = _roots.keep(local_t2p_l535_ce7ac7303c_225)
                        value_228 = value_227
                    value_229 = _Cell(value_228)
                    _stmt_stack[-1].append(value_229)
                    value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_229)
                    _stmt_stack[-1].append(value_230)
                    value_231 = value_230
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_151, value_232)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_234 = local_t2p_l521_fb7dbd9e24_80
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell("current")
                        _stmt_stack[-1].append(value_238)
                        value_239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_237, value_238)
                        _stmt_stack[-1].append(value_239)
                        local_t2p_l536_9efe786c56_239 = value_239
                        _roots.scopes[-1].append(local_t2p_l536_9efe786c56_239)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_241 = "enabled"
                        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                        local_t2p_l537_b6bbef3564_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l537_b6bbef3564_242)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_244 = local_t2p_l515_5a7553e71f_40
                            local_t2p_l538_5b7157ca52_244 = value_244
                            _roots.scopes[-1].append(local_t2p_l538_5b7157ca52_244)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_246 = local_t2p_l536_9efe786c56_239
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l537_b6bbef3564_242
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = local_t2p_l538_5b7157ca52_244
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = _Cell(True)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_247, value_249, value_251, value_252)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_254 = local_t2p_l538_5b7157ca52_244
                        value_255 = value_254
                    value_256 = _roots.keep(value_255)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_257 = local_t2p_l521_fb7dbd9e24_80
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell("current")
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_260, value_261)
                        _stmt_stack[-1].append(value_262)
                        local_t2p_l539_8d81df9e6d_262 = value_262
                        _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_262)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_264 = "mode"
                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                        local_t2p_l540_bee0969299_265 = value_265
                        _roots.scopes[-1].append(local_t2p_l540_bee0969299_265)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_267 = local_t2p_l517_0d317d136f_54
                            local_t2p_l541_21c83f85b0_267 = value_267
                            _roots.scopes[-1].append(local_t2p_l541_21c83f85b0_267)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_269 = local_t2p_l539_8d81df9e6d_262
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = local_t2p_l540_bee0969299_265
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = local_t2p_l541_21c83f85b0_267
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell(True)
                            _stmt_stack[-1].append(value_275)
                            value_276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_270, value_272, value_274, value_275)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_277 = local_t2p_l541_21c83f85b0_267
                        value_278 = value_277
                    value_279 = _roots.keep(value_278)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_280 = local_t2p_l522_60f1e343f3_84
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell("applyContainerSize")
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell(1.0)
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell("instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;const totalSize=instance2.getTotalSize();if(totalSize!==state.lastSize){state.lastSize=totalSize;const sizeAxis=instance2.options.horizontal?`width`:`height`;state.container.style[sizeAxis]=`${totalSize}px`}}")
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(False)
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell(True)
                _stmt_stack[-1].append(value_286)
                value_287 = local_t2p_l521_fb7dbd9e24_80
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                def value_289(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_290 = capture0.get()
                        value_291 = _Cell(value_290)
                        return value_289(value_291)
                    return _Function(fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d), (state, capture0,))
                value_292 = _roots.keep(value_289(value_288))
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_282, value_283, value_284, value_285, value_286, value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_281, value_295)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_297 = local_t2p_l523_dc52ff6926_88
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell("applyDirectStyles")
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(1.0)
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell("instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;applyContainerSize(instance2);const horizontal=!!instance2.options.horizontal;const useTransform=state.mode===`transform`;const posAxis=horizontal?`left`:`top`;const scrollMargin=instance2.options.scrollMargin;const items=instance2.getVirtualItems();for(const item of items){const next=item.start-scrollMargin;const el=instance2.elementsCache.get(item.key);if(!el)continue;if(state.lastPositions.get(el)===next)continue;state.lastPositions.set(el,next);if(useTransform)el.style.transform=horizontal?`translate3d(${next}px, 0, 0)`:`translate3d(0, ${next}px, 0)`;else el.style[posAxis]=`${next}px`}}")
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell(False)
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell(True)
                _stmt_stack[-1].append(value_303)
                value_304 = local_t2p_l521_fb7dbd9e24_80
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = local_t2p_l522_60f1e343f3_84
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                def value_308(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_309 = capture0.get()
                        value_310 = _Cell(value_309)
                        value_311 = capture1.get()
                        value_312 = _Cell(value_311)
                        return value_308(value_310, value_312)
                    return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b), (state, capture0, capture1,))
                value_313 = _roots.keep(value_308(value_305, value_307))
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_299, value_300, value_301, value_302, value_303, value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_298, value_316)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_318 = local_t2p_l524_fe15ee999e_92
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_320 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_320)
                        local_t2p_l542_38d677de85_320 = value_320
                        _roots.scopes[-1].append(local_t2p_l542_38d677de85_320)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_322 = local_t2p_l542_38d677de85_320
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = local_t2p_l519_8cffd8b1b1_72
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_323, value_325)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_327 = local_t2p_l542_38d677de85_320
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell("onChange")
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell("onChange")
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(2.0)
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell("(instance2,sync)=>{var _a;const state=directRef.current;let shouldRerender=true;if(state.enabled){applyDirectStyles(instance2);const range=instance2.range;const prev=state.prevRange;shouldRerender=!prev||prev.isScrolling!==instance2.isScrolling||prev.startIndex!==(range==null?void 0:range.startIndex)||prev.endIndex!==(range==null?void 0:range.endIndex);if(shouldRerender)state.prevRange=range?{startIndex:range.startIndex,endIndex:range.endIndex,isScrolling:instance2.isScrolling}:null}if(shouldRerender)if(useFlushSync&&sync)(0,react_dom.flushSync)(rerender);else rerender();(_a=options.onChange)==null||_a.call(options,instance2,sync)}")
                        _stmt_stack[-1].append(value_332)
                        value_333 = _Cell(False)
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(True)
                        _stmt_stack[-1].append(value_334)
                        value_335 = local_t2p_l503_ed16e6bea3_1.get()
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = local_t2p_l513_e75f8ec5d5_26
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = local_t2p_l519_8cffd8b1b1_72
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = local_t2p_l520_24a0ed1c81_76
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = local_t2p_l521_fb7dbd9e24_80
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = local_t2p_l523_dc52ff6926_88
                        value_346 = _Cell(value_345)
                        _stmt_stack[-1].append(value_346)
                        def value_347(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6, argument7, argument8, argument9):
                                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                            def clone():
                                value_348 = capture0.get()
                                value_349 = _Cell(value_348)
                                value_350 = capture1.get()
                                value_351 = _storage._copy_e18b50ad06c684(value_350, True)
                                value_352 = _Cell(value_351)
                                value_353 = capture2.get()
                                value_354 = _storage._copy_e18b50ad06c684(value_353, True)
                                value_355 = _Cell(value_354)
                                value_356 = capture3.get()
                                value_357 = _Cell(value_356)
                                value_358 = capture4.get()
                                value_359 = _Cell(value_358)
                                value_360 = capture5.get()
                                value_361 = _Cell(value_360)
                                return value_347(value_349, value_352, value_355, value_357, value_359, value_361)
                            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_362 = _roots.keep(value_347(value_336, value_338, value_340, value_342, value_344, value_346))
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_330, value_331, value_332, value_333, value_334, value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_328, value_329, value_365)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_367 = local_t2p_l542_38d677de85_320
                    value_368 = value_367
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_319, value_369)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_371 = local_t2p_l502_99e128b1e4_0.get()
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_372)
                        _stmt_stack[-1].append(value_373)
                        local_t2p_l543_2f6cc98940_373 = value_373
                        _roots.scopes[-1].append(local_t2p_l543_2f6cc98940_373)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_375 = local_t2p_l543_2f6cc98940_373
                        value_376 = _Cell(value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = "useState"
                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_376, value_379)
                        _stmt_stack[-1].append(value_380)
                        local_t2p_l544_4bfd037262_380 = value_380
                        _roots.scopes[-1].append(local_t2p_l544_4bfd037262_380)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_382 = local_t2p_l543_2f6cc98940_373
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = local_t2p_l544_4bfd037262_380
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_383, value_385)
                        _stmt_stack[-1].append(value_386)
                        local_t2p_l545_923cc8f8e1_386 = value_386
                        _roots.scopes[-1].append(local_t2p_l545_923cc8f8e1_386)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_388 = local_t2p_l545_923cc8f8e1_386
                    value_389 = _Cell(value_388)
                    _stmt_stack[-1].append(value_389)
                    value_390 = local_t2p_l543_2f6cc98940_373
                    value_391 = _Cell(value_390)
                    _stmt_stack[-1].append(value_391)
                    value_392 = local_t2p_l544_4bfd037262_380
                    value_393 = _Cell(value_392)
                    _stmt_stack[-1].append(value_393)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_394 = _Cell("")
                            _stmt_stack[-1].append(value_394)
                            value_395 = _Cell(0.0)
                            _stmt_stack[-1].append(value_395)
                            value_396 = _Cell("()=>{const v=new Virtualizer(resolvedOptions);return Object.assign(v,{containerRef:node=>{const state=directRef.current;state.container=node;state.lastSize=null;if(node&&state.enabled){const total=v.getTotalSize();state.lastSize=total;const axis=v.options.horizontal?`width`:`height`;node.style[axis]=`${total}px`}}})}")
                            _stmt_stack[-1].append(value_396)
                            value_397 = _Cell(False)
                            _stmt_stack[-1].append(value_397)
                            value_398 = _Cell(True)
                            _stmt_stack[-1].append(value_398)
                            value_399 = local_t2p_l504_6040cb87d3_2.get()
                            _stmt_stack[-1].append(value_399)
                            value_400 = _Cell(value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = local_t2p_l521_fb7dbd9e24_80
                            value_402 = _Cell(value_401)
                            _stmt_stack[-1].append(value_402)
                            value_403 = local_t2p_l524_fe15ee999e_92
                            value_404 = _Cell(value_403)
                            _stmt_stack[-1].append(value_404)
                            def value_405(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_406 = capture0.get()
                                    value_407 = _Cell(value_406)
                                    value_408 = capture1.get()
                                    value_409 = _Cell(value_408)
                                    value_410 = capture2.get()
                                    value_411 = _Cell(value_410)
                                    return value_405(value_407, value_409, value_411)
                                return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1), (state, capture0, capture1, capture2,))
                            value_412 = _roots.keep(value_405(value_400, value_402, value_404))
                            value_413 = _Cell(value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_394, value_395, value_396, value_397, value_398, value_413)
                            _stmt_stack[-1].append(value_414)
                            value_415 = _Cell(value_414)
                            _stmt_stack[-1].append(value_415)
                            value_416 = _roots.keep(_Vector([value_415], 1))
                            local_t2p_l546_a6850d7b55_416 = _roots.bind(_Cell(value_416))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_418 = _roots.keep(local_t2p_l546_a6850d7b55_416)
                        value_419 = value_418
                    value_420 = _Cell(value_419)
                    _stmt_stack[-1].append(value_420)
                    value_421 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_389, value_391, value_393, value_420)
                    _stmt_stack[-1].append(value_421)
                    value_422 = value_421
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_423)
                _stmt_stack[-1].append(value_424)
                local_t2p_l547_9596fa1b52_424 = _roots.bind(_Cell(value_424))
            except (_Return, _Thrown) as _stmt_error:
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
                value_426 = local_t2p_l525_a3d70e171d_96
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l548_ea772ff224_427 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_429 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_431 = local_t2p_l547_9596fa1b52_424.get()
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = _Cell(value_431)
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_432, value_433)
                                    _stmt_stack[-1].append(value_434)
                                    local_t2p_l548_ea772ff224_427.value = value_434
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_430:
                                if value_430.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l549_ee579b0f4e_434 = _roots.bind(_Cell(value_430.value))
                                        with _roots.heap.statement_context:
                                            value_436 = None
                                            try:
                                                try:
                                                    def value_438():
                                                        with _roots.heap.statement_context:
                                                            value_439 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_441 = local_t2p_l547_9596fa1b52_424.get()
                                                                        _stmt_stack[-1].append(value_441)
                                                                        value_442 = _Cell(value_441)
                                                                        _stmt_stack[-1].append(value_442)
                                                                        value_443 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_442)
                                                                except _Thrown as value_440:
                                                                    if value_440.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l550_f2642d36b1_443 = _roots.bind(_Cell(value_440.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_440:
                                                                value_439 = value_440
                                                            if not isinstance(value_439, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_439):
                                                                        pass
                                                                except BaseException as value_440:
                                                                    value_439 = value_440
                                                            if value_439 is not None:
                                                                raise value_439
                                                    value_438()
                                                except _Thrown as value_437:
                                                    if value_437.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l551_4aa9d21e64_444 = _roots.bind(_Cell(value_437.value))
                                                    else:
                                                        raise
                                            except BaseException as value_437:
                                                value_436 = value_437
                                            if not isinstance(value_436, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_436):
                                                        pass
                                                except BaseException as value_437:
                                                    value_436 = value_437
                                            if value_436 is not None:
                                                raise value_436
                                        _stmt_stack.append([])
                                        try:
                                            value_446 = local_t2p_l549_ee579b0f4e_434.get()
                                            _stmt_stack[-1].append(value_446)
                                            raise _Thrown("_exception_e18b50ad06c684", value_446, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_430:
                            value_429 = value_430
                        if not isinstance(value_429, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_429):
                                    pass
                            except BaseException as value_430:
                                value_429 = value_430
                        if value_429 is not None:
                            raise value_429
                    value_447 = local_t2p_l548_ea772ff224_427.get()
                    _stmt_stack[-1].append(value_447)
                    value_448 = value_447
                value_449 = _Cell(value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_427, value_449)
            _stmt_stack.append([])
            try:
                value_451 = local_t2p_l547_9596fa1b52_424.get()
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell(value_451)
                _stmt_stack[-1].append(value_452)
                value_453 = _Cell(1.0)
                _stmt_stack[-1].append(value_453)
                value_454 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_452, value_453)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_455 = local_t2p_l525_a3d70e171d_96
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_456)
                        _stmt_stack[-1].append(value_457)
                        local_t2p_l552_26016538c9_457 = value_457
                        _roots.scopes[-1].append(local_t2p_l552_26016538c9_457)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_459 = local_t2p_l552_26016538c9_457
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = "setOptions"
                        value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_461,))
                        _stmt_stack[-1].append(value_462)
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_460, value_463)
                        _stmt_stack[-1].append(value_464)
                        local_t2p_l553_2a47907632_464 = value_464
                        _roots.scopes[-1].append(local_t2p_l553_2a47907632_464)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_466 = local_t2p_l552_26016538c9_457
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = local_t2p_l553_2a47907632_464
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_467, value_469)
                        _stmt_stack[-1].append(value_470)
                        local_t2p_l554_0f472eb6b2_470 = value_470
                        _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_470)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_472 = local_t2p_l554_0f472eb6b2_470
                    value_473 = _Cell(value_472)
                    _stmt_stack[-1].append(value_473)
                    value_474 = local_t2p_l552_26016538c9_457
                    value_475 = _Cell(value_474)
                    _stmt_stack[-1].append(value_475)
                    value_476 = local_t2p_l553_2a47907632_464
                    value_477 = _Cell(value_476)
                    _stmt_stack[-1].append(value_477)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_478 = local_t2p_l524_fe15ee999e_92
                            value_479 = _Cell(value_478)
                            _stmt_stack[-1].append(value_479)
                            value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479)
                            _stmt_stack[-1].append(value_480)
                            value_481 = _Cell(value_480)
                            _stmt_stack[-1].append(value_481)
                            value_482 = _roots.keep(_Vector([value_481], 1))
                            local_t2p_l555_dfdcbc3755_482 = _roots.bind(_Cell(value_482))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_484 = _roots.keep(local_t2p_l555_dfdcbc3755_482)
                        value_485 = value_484
                    value_486 = _Cell(value_485)
                    _stmt_stack[-1].append(value_486)
                    value_487 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_473, value_475, value_477, value_486)
                    _stmt_stack[-1].append(value_487)
                    value_488 = value_487
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_489 = local_t2p_l505_c54c4e8bce_3.get()
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490)
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell(value_491)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_493)
                value_494 = _Cell(value_493)
                _stmt_stack[-1].append(value_494)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_495 = _Cell("")
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell(0.0)
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("()=>{return instance._didMount()}")
                        _stmt_stack[-1].append(value_497)
                        value_498 = _Cell(False)
                        _stmt_stack[-1].append(value_498)
                        value_499 = _Cell(True)
                        _stmt_stack[-1].append(value_499)
                        value_500 = local_t2p_l525_a3d70e171d_96
                        value_501 = _Cell(value_500)
                        _stmt_stack[-1].append(value_501)
                        def value_502(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_503 = capture0.get()
                                value_504 = _Cell(value_503)
                                return value_502(value_504)
                            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8), (state, capture0,))
                        value_505 = _roots.keep(value_502(value_501))
                        value_506 = _Cell(value_505)
                        _stmt_stack[-1].append(value_506)
                        value_507 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_495, value_496, value_497, value_498, value_499, value_506)
                        _stmt_stack[-1].append(value_507)
                        value_508 = _Cell(value_507)
                        _stmt_stack[-1].append(value_508)
                        with _roots.heap.scope_context:
                            try:
                                value_509 = _Vector([], 0)
                                local_t2p_l556_15b400df29_509 = _roots.bind(_Cell(value_509))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_511 = _roots.keep(local_t2p_l556_15b400df29_509)
                            value_512 = value_511
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_513)
                        _stmt_stack[-1].append(value_514)
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        value_516 = _roots.keep(_Vector([value_508, value_515], 2))
                        local_t2p_l557_e2803761bd_516 = _roots.bind(_Cell(value_516))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_518 = _roots.keep(local_t2p_l557_e2803761bd_516)
                    value_519 = value_518
                value_520 = _Cell(value_519)
                _stmt_stack[-1].append(value_520)
                value_521 = _Cell("useIsomorphicLayoutEffect")
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell(True)
                _stmt_stack[-1].append(value_522)
                value_523 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_492, value_494, value_520, value_521, value_522)
                _stmt_stack[-1].append(value_523)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_524 = local_t2p_l505_c54c4e8bce_3.get()
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell(value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_525)
                _stmt_stack[-1].append(value_526)
                value_527 = _Cell(value_526)
                _stmt_stack[-1].append(value_527)
                value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_528)
                value_529 = _Cell(value_528)
                _stmt_stack[-1].append(value_529)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_530 = _Cell("")
                        _stmt_stack[-1].append(value_530)
                        value_531 = _Cell(0.0)
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell("()=>{applyContainerSize(instance);return instance._willUpdate()}")
                        _stmt_stack[-1].append(value_532)
                        value_533 = _Cell(False)
                        _stmt_stack[-1].append(value_533)
                        value_534 = _Cell(True)
                        _stmt_stack[-1].append(value_534)
                        value_535 = local_t2p_l522_60f1e343f3_84
                        value_536 = _Cell(value_535)
                        _stmt_stack[-1].append(value_536)
                        value_537 = local_t2p_l525_a3d70e171d_96
                        value_538 = _Cell(value_537)
                        _stmt_stack[-1].append(value_538)
                        def value_539(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_540 = capture0.get()
                                value_541 = _Cell(value_540)
                                value_542 = capture1.get()
                                value_543 = _Cell(value_542)
                                return value_539(value_541, value_543)
                            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194), (state, capture0, capture1,))
                        value_544 = _roots.keep(value_539(value_536, value_538))
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_530, value_531, value_532, value_533, value_534, value_545)
                        _stmt_stack[-1].append(value_546)
                        value_547 = _Cell(value_546)
                        _stmt_stack[-1].append(value_547)
                        value_548 = _roots.keep(_Vector([value_547], 1))
                        local_t2p_l558_a50ee4c0e6_548 = _roots.bind(_Cell(value_548))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_550 = _roots.keep(local_t2p_l558_a50ee4c0e6_548)
                    value_551 = value_550
                value_552 = _Cell(value_551)
                _stmt_stack[-1].append(value_552)
                value_553 = _Cell("useIsomorphicLayoutEffect")
                _stmt_stack[-1].append(value_553)
                value_554 = _Cell(True)
                _stmt_stack[-1].append(value_554)
                value_555 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_527, value_529, value_552, value_553, value_554)
                _stmt_stack[-1].append(value_555)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_556 = local_t2p_l505_c54c4e8bce_3.get()
                _stmt_stack[-1].append(value_556)
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_557)
                _stmt_stack[-1].append(value_558)
                value_559 = _Cell(value_558)
                _stmt_stack[-1].append(value_559)
                value_560 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(value_560)
                _stmt_stack[-1].append(value_561)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_562 = _Cell("")
                        _stmt_stack[-1].append(value_562)
                        value_563 = _Cell(0.0)
                        _stmt_stack[-1].append(value_563)
                        value_564 = _Cell("()=>{applyDirectStyles(instance)}")
                        _stmt_stack[-1].append(value_564)
                        value_565 = _Cell(False)
                        _stmt_stack[-1].append(value_565)
                        value_566 = _Cell(True)
                        _stmt_stack[-1].append(value_566)
                        value_567 = local_t2p_l523_dc52ff6926_88
                        value_568 = _Cell(value_567)
                        _stmt_stack[-1].append(value_568)
                        value_569 = local_t2p_l525_a3d70e171d_96
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        def value_571(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35318___7755b074dc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_572 = capture0.get()
                                value_573 = _Cell(value_572)
                                value_574 = capture1.get()
                                value_575 = _Cell(value_574)
                                return value_571(value_573, value_575)
                            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35318___7755b074dc, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35318___7755b074dc), (state, capture0, capture1,))
                        value_576 = _roots.keep(value_571(value_568, value_570))
                        value_577 = _Cell(value_576)
                        _stmt_stack[-1].append(value_577)
                        value_578 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_562, value_563, value_564, value_565, value_566, value_577)
                        _stmt_stack[-1].append(value_578)
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        value_580 = _roots.keep(_Vector([value_579], 1))
                        local_t2p_l559_2c535902bc_580 = _roots.bind(_Cell(value_580))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_582 = _roots.keep(local_t2p_l559_2c535902bc_580)
                    value_583 = value_582
                value_584 = _Cell(value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = _Cell("useIsomorphicLayoutEffect")
                _stmt_stack[-1].append(value_585)
                value_586 = _Cell(True)
                _stmt_stack[-1].append(value_586)
                value_587 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_559, value_561, value_584, value_585, value_586)
                _stmt_stack[-1].append(value_587)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_588 = local_t2p_l525_a3d70e171d_96
                value_589 = _Cell(value_588)
                _stmt_stack[-1].append(value_589)
                value_590 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_589)
                _stmt_stack[-1].append(value_590)
                raise _Return(value_590)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_591)
                raise _Return(value_591)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13(state, local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, _leaf_result))

_linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1(state, local_t2p_l811_dbc73851c1_0, local_t2p_l812_8be75d12a9_1, local_t2p_l813_c80be2be52_2, local_t2p_l814_96e50a172b_3, local_t2p_l815_2b5c5f8886_4, local_t2p_l816_7a38bb7514_5, local_t2p_l817_3c945fe32a_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1 = True
    with state._heap.frame(state, (local_t2p_l811_dbc73851c1_0, local_t2p_l812_8be75d12a9_1, local_t2p_l813_c80be2be52_2, local_t2p_l814_96e50a172b_3, local_t2p_l815_2b5c5f8886_4, local_t2p_l816_7a38bb7514_5, local_t2p_l817_3c945fe32a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("entry")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l818_9c61db4393_10 = value_10
                _roots.scopes[-1].append(local_t2p_l818_9c61db4393_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l818_9c61db4393_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l814_96e50a172b_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = 0.0
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l818_9c61db4393_10
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_25, value_27)
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                if value_32:
                    with _roots.heap.scope_context:
                        try:
                            value_34 = 0.0
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_36)
                        value_37 = value_36
                    value_33 = value_37
                else:
                    value_38 = local_t2p_l818_9c61db4393_10
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell("borderBoxSize")
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_33 = value_43
                value_44 = _Cell(value_33)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                if value_45:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = _Cell("box")
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(False)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            local_t2p_l819_ac1b72ef0e_48 = _roots.bind(_Cell(value_48))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l819_ac1b72ef0e_48.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l818_9c61db4393_10
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("borderBoxSize")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = 0.0
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_58, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_63)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_65 = local_t2p_l819_ac1b72ef0e_48.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                            if value_69:
                                with _roots.heap.statement_context:
                                    value_70 = local_t2p_l813_c80be2be52_2.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_76():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_77)
                                                        local_t2p_l820_155c17c366_77 = value_77
                                                        _roots.scopes[-1].append(local_t2p_l820_155c17c366_77)
                                                    with _roots.heap.statement_context:
                                                        value_79 = local_t2p_l820_155c17c366_77
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _Cell("width")
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = local_t2p_l819_ac1b72ef0e_48.get()
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = _Cell(value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell("inlineSize")
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_80, value_81, value_88)
                                                    with _roots.heap.statement_context:
                                                        value_90 = local_t2p_l820_155c17c366_77
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell("height")
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = local_t2p_l819_ac1b72ef0e_48.get()
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = _Cell("blockSize")
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_99)
                                                    value_101 = local_t2p_l820_155c17c366_77
                                                    value_102 = value_101
                                                return value_102
                                            value_103 = _roots.keep(value_76())
                                            value_104 = _Cell(value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _roots.keep(_Vector([value_104], 1))
                                            local_t2p_l821_1fd1a58e33_105 = _roots.bind(_Cell(value_105))
                                        value_107 = _roots.keep(local_t2p_l821_1fd1a58e33_105)
                                        value_108 = value_107
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell("handler")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(True)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_73, value_75, value_109, value_110, value_111)
                                    _stmt_stack[-1].append(value_112)
                                try:
                                    value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _roots.operands[0].append(value_113)
                                    return value_113
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l813_c80be2be52_2.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l811_dbc73851c1_0.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l812_8be75d12a9_1.get()
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _roots.keep(_Vector([value_129], 1))
                                local_t2p_l822_2e65f76d5d_130 = _roots.bind(_Cell(value_130))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_132 = _roots.keep(local_t2p_l822_2e65f76d5d_130)
                            value_133 = value_132
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("getRect")
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(True)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_123, value_125, value_134, value_135, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _roots.keep(_Vector([value_138], 1))
                        local_t2p_l823_f61a35aebc_139 = _roots.bind(_Cell(value_139))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_141 = _roots.keep(local_t2p_l823_f61a35aebc_139)
                    value_142 = value_141
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("handler")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(True)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_117, value_119, value_143, value_144, value_145)
                _stmt_stack[-1].append(value_146)
            except (_Return, _Thrown) as _stmt_error:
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
                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_147)
                return value_147
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35(state, local_t2p_l866_cb98f1d38d_0, local_t2p_l867_d5f4830ac0_1, local_t2p_l868_2819ecb2dc_2, local_t2p_l869_068c6b426f_3, local_t2p_l870_1c97df3b8c_4, local_t2p_l871_93477ab4a2_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_4e31027b0653, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e42c445a551a, unit_e68ed830658d, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35 = True
    with state._heap.frame(state, (local_t2p_l866_cb98f1d38d_0, local_t2p_l867_d5f4830ac0_1, local_t2p_l868_2819ecb2dc_2, local_t2p_l869_068c6b426f_3, local_t2p_l870_1c97df3b8c_4, local_t2p_l871_93477ab4a2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("element")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l872_b37558516d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l872_b37558516d_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("targetWindow")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l873_0f0d041dcc_13 = value_13
                _roots.scopes[-1].append(local_t2p_l873_0f0d041dcc_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("handler")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l874_6b05b47c9c_17 = value_17
                _roots.scopes[-1].append(local_t2p_l874_6b05b47c9c_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("observer")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l875_a1e9e482e6_21 = value_21
                _roots.scopes[-1].append(local_t2p_l875_a1e9e482e6_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l872_b37558516d_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l870_1c97df3b8c_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("scrollElement")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l872_b37558516d_9
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                value_36 = not (value_35)
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                if value_40:
                    try:
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_41)
                        return value_41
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
                value_42 = local_t2p_l873_0f0d041dcc_13
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l870_1c97df3b8c_4.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("targetWindow")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l873_0f0d041dcc_13
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                value_55 = not (value_54)
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                if value_59:
                    try:
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_60)
                        return value_60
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
                value_61 = local_t2p_l874_6b05b47c9c_17
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("handler")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(1.0)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("rect=>{const{width,height}=rect;cb({width:Math.round(width),height:Math.round(height)})}")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l871_93477ab4a2_5.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                def value_70(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_71 = capture0.get()
                        value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                        value_73 = _Cell(value_72)
                        return value_70(value_73)
                    return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708), (state, capture0,))
                value_74 = _roots.keep(value_70(value_69))
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_63, value_64, value_65, value_66, value_67, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l874_6b05b47c9c_17
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l866_cb98f1d38d_0.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_91 = local_t2p_l872_b37558516d_9
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = _roots.keep(_Vector([value_94], 1))
                                local_t2p_l876_47a0f54ff9_95 = _roots.bind(_Cell(value_95))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_97 = _roots.keep(local_t2p_l876_47a0f54ff9_95)
                            value_98 = value_97
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell("getRect")
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(True)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_88, value_90, value_99, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _roots.keep(_Vector([value_103], 1))
                        local_t2p_l877_419d30831f_104 = _roots.bind(_Cell(value_104))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_106 = _roots.keep(local_t2p_l877_419d30831f_104)
                    value_107 = value_106
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("handler")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(True)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_82, value_84, value_108, value_109, value_110)
                _stmt_stack[-1].append(value_111)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l873_0f0d041dcc_13
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                value_120 = not (value_119)
                value_121 = value_120
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_123)
                if value_124:
                    _stmt_stack.append([])
                    try:
                        value_125 = _Cell("")
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(0.0)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell("()=>{}")
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(False)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(True)
                        _stmt_stack[-1].append(value_129)
                        def value_130():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_130()
                            return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad), (state, ))
                        value_131 = _roots.keep(value_130())
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_125, value_126, value_127, value_128, value_129, value_132)
                        _stmt_stack[-1].append(value_133)
                        _roots.operands[0].append(value_133)
                        return value_133
                    except (_Return, _Thrown) as _stmt_error:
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
                value_134 = local_t2p_l875_a1e9e482e6_21
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l873_0f0d041dcc_13
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_140)
                value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_143 = _Cell("")
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(1.0)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell("entries=>{const run=()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))};instance.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()}")
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(False)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(True)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l866_cb98f1d38d_0.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l870_1c97df3b8c_4.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l872_b37558516d_9
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l874_6b05b47c9c_17
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        def value_156(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6, argument7):
                                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                            def clone():
                                value_157 = capture0.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture1.get()
                                value_160 = _storage._copy_e18b50ad06c684(value_159, True)
                                value_161 = _Cell(value_160)
                                value_162 = capture2.get()
                                value_163 = _Cell(value_162)
                                value_164 = capture3.get()
                                value_165 = _Cell(value_164)
                                return value_156(value_158, value_161, value_163, value_165)
                            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345), (state, capture0, capture1, capture2, capture3,))
                        value_166 = _roots.keep(value_156(value_149, value_151, value_153, value_155))
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_143, value_144, value_145, value_146, value_147, value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _roots.keep(_Vector([value_169], 1))
                        local_t2p_l878_8a378dbd45_170 = _roots.bind(_Cell(value_170))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_172 = _roots.keep(local_t2p_l878_8a378dbd45_170)
                    value_173 = value_172
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_142, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_135, value_176)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_178 = local_t2p_l875_a1e9e482e6_21
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                        _stmt_stack[-1].append(value_180)
                        local_t2p_l879_00509f165a_180 = value_180
                        _roots.scopes[-1].append(local_t2p_l879_00509f165a_180)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l879_00509f165a_180
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = "observe"
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_183, value_186)
                        _stmt_stack[-1].append(value_187)
                        local_t2p_l880_52670afae0_187 = value_187
                        _roots.scopes[-1].append(local_t2p_l880_52670afae0_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l879_00509f165a_180
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = local_t2p_l880_52670afae0_187
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_190, value_192)
                        _stmt_stack[-1].append(value_193)
                        local_t2p_l881_b4a7eb71be_193 = value_193
                        _roots.scopes[-1].append(local_t2p_l881_b4a7eb71be_193)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_195 = local_t2p_l881_b4a7eb71be_193
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = local_t2p_l879_00509f165a_180
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = local_t2p_l880_52670afae0_187
                    value_200 = _Cell(value_199)
                    _stmt_stack[-1].append(value_200)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_201 = local_t2p_l872_b37558516d_9
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_205 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_205)
                                    local_t2p_l882_9d551eadc5_205 = value_205
                                    _roots.scopes[-1].append(local_t2p_l882_9d551eadc5_205)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_207 = local_t2p_l882_9d551eadc5_205
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell("box")
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = "border-box"
                                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_208, value_209, value_212)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_214 = local_t2p_l882_9d551eadc5_205
                                value_215 = value_214
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _roots.keep(_Vector([value_204, value_216], 2))
                            local_t2p_l883_04753322ef_217 = _roots.bind(_Cell(value_217))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_219 = _roots.keep(local_t2p_l883_04753322ef_217)
                        value_220 = value_219
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_196, value_198, value_200, value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = value_222
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_224 = _Cell("")
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(0.0)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("()=>{observer.unobserve(element)}")
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(False)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(True)
                _stmt_stack[-1].append(value_228)
                value_229 = local_t2p_l872_b37558516d_9
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = local_t2p_l875_a1e9e482e6_21
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                def value_233(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_234 = capture0.get()
                        value_235 = _Cell(value_234)
                        value_236 = capture1.get()
                        value_237 = _Cell(value_236)
                        return value_233(value_235, value_237)
                    return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70), (state, capture0, capture1,))
                value_238 = _roots.keep(value_233(value_230, value_232))
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_224, value_225, value_226, value_227, value_228, value_239)
                _stmt_stack[-1].append(value_240)
                _roots.operands[0].append(value_240)
                return value_240
            except (_Return, _Thrown) as _stmt_error:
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
                value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_241)
                return value_241
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7 = False
def fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7(state, local_t2p_l1070_222e61ecf2_0, local_t2p_l1071_f0f9021633_1, local_t2p_l1072_381d99d455_2, local_t2p_l1073_d3f4cd62d8_3, local_t2p_l1074_a84142884e_4, local_t2p_l1075_ffeb29e619_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7, unit_232313f05355, unit_4d89f1d7a209, unit_8e3a9c397fa9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7 = True
    with state._heap.frame(state, (local_t2p_l1070_222e61ecf2_0, local_t2p_l1071_f0f9021633_1, local_t2p_l1072_381d99d455_2, local_t2p_l1073_d3f4cd62d8_3, local_t2p_l1074_a84142884e_4, local_t2p_l1075_ffeb29e619_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1070_222e61ecf2_0.get()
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
                        value_13 = local_t2p_l1074_a84142884e_4.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l1075_ffeb29e619_5.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("")
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(1.0)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("el=>{const{horizontal,isRtl}=instance.options;return horizontal?el.scrollLeft*(isRtl&&-1||1):el.scrollTop}")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(True)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1074_a84142884e_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        def value_24(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_25 = capture0.get()
                                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                                value_27 = _Cell(value_26)
                                return value_24(value_27)
                            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c), (state, capture0,))
                        value_28 = _roots.keep(value_24(value_23))
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_17, value_18, value_19, value_20, value_21, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_14, value_16, value_31], 3))
                        local_t2p_l1076_f52cbb6b74_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l1076_f52cbb6b74_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("observeOffset")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266 = False
def fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266(state, local_t2p_l1077_62f6da52b6_0, local_t2p_l1078_67d9741ce8_1, local_t2p_l1079_9cc8432b89_2, local_t2p_l1080_1e6d6bb388_3, local_t2p_l1081_3a73078b19_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266 = True
    with state._heap.frame(state, (local_t2p_l1077_62f6da52b6_0, local_t2p_l1078_67d9741ce8_1, local_t2p_l1079_9cc8432b89_2, local_t2p_l1080_1e6d6bb388_3, local_t2p_l1081_3a73078b19_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1077_62f6da52b6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1081_3a73078b19_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1078_67d9741ce8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1079_9cc8432b89_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1081_3a73078b19_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1081_3a73078b19_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710 = False
def fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710(state, local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, local_t2p_l1091_b2f5ec971b_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710, unit_9e9201baafa1, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710 = True
    with state._heap.frame(state, (local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, local_t2p_l1091_b2f5ec971b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1087_3316335c97_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1091_b2f5ec971b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1088_6ec90a5108_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1089_a8052eb324_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1091_b2f5ec971b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1(state, local_t2p_l1153_6cd3bb7472_0, local_t2p_l1154_e0e91b4285_1, local_t2p_l1155_4e1c5f6b6a_2, local_t2p_l1156_b2736ff5fa_3, local_t2p_l1157_6c11c070c5_4, local_t2p_l1158_8d21511e14_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1 = True
    with state._heap.frame(state, (local_t2p_l1153_6cd3bb7472_0, local_t2p_l1154_e0e91b4285_1, local_t2p_l1155_4e1c5f6b6a_2, local_t2p_l1156_b2736ff5fa_3, local_t2p_l1157_6c11c070c5_4, local_t2p_l1158_8d21511e14_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1157_6c11c070c5_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructurable_395932___4a7d06e0ff(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1159_12f04476ea_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1159_12f04476ea_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l1159_12f04476ea_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("adjustments")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1160_6c8c034605_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1160_6c8c034605_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l1160_6c8c034605_14
                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._equal_e18b50ad06c684(value_16, value_17)
                    if value_18:
                        value_20 = 0.0
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_19 = value_21
                    else:
                        value_22 = local_t2p_l1160_6c8c034605_14
                        value_19 = value_22
                    value_23 = _roots.keep(value_19)
                local_t2p_l1161_eed74e8b28_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1161_eed74e8b28_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1159_12f04476ea_9
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("behavior")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l1162_e6a8369cc0_28 = value_28
                _roots.scopes[-1].append(local_t2p_l1162_e6a8369cc0_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("_a")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l1163_0385e4fdb4_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1163_0385e4fdb4_32.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("_b")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l1164_4b9bf41520_41 = value_41
                _roots.scopes[-1].append(local_t2p_l1164_4b9bf41520_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1164_4b9bf41520_41
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_48():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l1158_8d21511e14_5.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell("scrollElement")
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    local_t2p_l1165_8bd52573a1_52 = value_52
                                                    _roots.scopes[-1].append(local_t2p_l1165_8bd52573a1_52)
                                                with _roots.heap.statement_context:
                                                    value_54 = local_t2p_l1163_0385e4fdb4_32.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = local_t2p_l1165_8bd52573a1_52
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_57)
                                                value_59 = local_t2p_l1165_8bd52573a1_52
                                                value_60 = value_59
                                            return value_60
                                        value_61 = _roots.keep(value_48())
                                        value_62 = value_61
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_63, value_65)
                                    value_67 = value_66
                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                                    if value_70:
                                        def value_72():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_73 = 0.0
                                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_73,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = value_75
                                            return value_76
                                        value_77 = _roots.keep(value_72())
                                        value_71 = value_77
                                    else:
                                        value_78 = local_t2p_l1163_0385e4fdb4_32.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell("scrollTo")
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_71 = value_83
                                    local_t2p_l1166_b1b476dc6f_83 = value_71
                                    _roots.scopes[-1].append(local_t2p_l1166_b1b476dc6f_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l1164_4b9bf41520_41
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l1166_b1b476dc6f_83
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_86, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l1166_b1b476dc6f_83
                                value_91 = value_90
                            value_92 = _roots.keep(value_91)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_93, value_95)
                        value_97 = value_96
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l1167_fd2efa5cf4_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l1167_fd2efa5cf4_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l1167_fd2efa5cf4_98
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                    if value_102:
                        value_104 = local_t2p_l1167_fd2efa5cf4_98
                        value_103 = value_104
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l1164_4b9bf41520_41
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                _stmt_stack[-1].append(value_107)
                                local_t2p_l1168_3f78e27409_107 = value_107
                                _roots.scopes[-1].append(local_t2p_l1168_3f78e27409_107)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l1168_3f78e27409_107
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = "call"
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                                _stmt_stack[-1].append(value_114)
                                local_t2p_l1169_09211bbcc4_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l1169_09211bbcc4_114)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l1168_3f78e27409_107
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l1169_09211bbcc4_114
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l1170_35fe6f9258_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l1170_35fe6f9258_120)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_122 = local_t2p_l1170_35fe6f9258_120
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l1168_3f78e27409_107
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l1169_09211bbcc4_114
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l1163_0385e4fdb4_32.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_132)
                                            local_t2p_l1171_ea6239606a_132 = value_132
                                            _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_132)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_134 = local_t2p_l1171_ea6239606a_132
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = local_t2p_l1158_8d21511e14_5.get()
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = _Cell(value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = _Cell("options")
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell("horizontal")
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_143)
                                            if value_144:
                                                value_146 = "left"
                                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                                _stmt_stack[-1].append(value_147)
                                                value_145 = value_147
                                            else:
                                                value_148 = "top"
                                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                                                _stmt_stack[-1].append(value_149)
                                                value_145 = value_149
                                            value_150 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = local_t2p_l1156_b2736ff5fa_3.get()
                                            _stmt_stack[-1].append(value_153)
                                            value_154 = _Cell(value_153)
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = local_t2p_l1161_eed74e8b28_23
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_154, value_156)
                                            _stmt_stack[-1].append(value_157)
                                            value_158 = _Cell(value_157)
                                            _stmt_stack[-1].append(value_158)
                                            value_159 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_135, value_152, value_158)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_160 = local_t2p_l1171_ea6239606a_132
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = _Cell("behavior")
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = local_t2p_l1162_e6a8369cc0_28
                                            value_164 = _Cell(value_163)
                                            _stmt_stack[-1].append(value_164)
                                            value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_161, value_162, value_164)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_166 = local_t2p_l1171_ea6239606a_132
                                        value_167 = value_166
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _roots.keep(_Vector([value_131, value_168], 2))
                                    local_t2p_l1172_1d2f792765_169 = _roots.bind(_Cell(value_169))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_171 = _roots.keep(local_t2p_l1172_1d2f792765_169)
                                value_172 = value_171
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = value_174
                        value_103 = value_175
                    value_176 = _roots.keep(value_103)
            except (_Return, _Thrown) as _stmt_error:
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
                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_177)
                return value_177
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd = False
def fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd(state, local_t2p_l1536_d8bb7059b9_0, local_t2p_l1537_806582c30e_1, local_t2p_l1538_ad9b9c5e2f_2, local_t2p_l1539_13f4ece946_3, local_t2p_l1540_6320537a83_4, local_t2p_l1541_ba1e5be0e1_5, local_t2p_l1542_f50184dca6_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd = True
    with state._heap.frame(state, (local_t2p_l1536_d8bb7059b9_0, local_t2p_l1537_806582c30e_1, local_t2p_l1538_ad9b9c5e2f_2, local_t2p_l1539_13f4ece946_3, local_t2p_l1540_6320537a83_4, local_t2p_l1541_ba1e5be0e1_5, local_t2p_l1542_f50184dca6_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1536_d8bb7059b9_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1537_806582c30e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1538_ad9b9c5e2f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1542_f50184dca6_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1539_13f4ece946_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1540_6320537a83_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7 = False
def fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7(state, local_t2p_l1932_807f741944_0, local_t2p_l1933_0e7d03d5a6_1, local_t2p_l1934_a5aa7af499_2, local_t2p_l1935_873eb7d470_3, local_t2p_l1936_768769824c_4, local_t2p_l1937_6f7a999de9_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7 = True
    with state._heap.frame(state, (local_t2p_l1932_807f741944_0, local_t2p_l1933_0e7d03d5a6_1, local_t2p_l1934_a5aa7af499_2, local_t2p_l1935_873eb7d470_3, local_t2p_l1936_768769824c_4, local_t2p_l1937_6f7a999de9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1933_0e7d03d5a6_1.get()
                        local_t2p_l1938_52ba017917_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1938_52ba017917_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "scrollRect"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        local_t2p_l1939_9246affe1b_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1939_9246affe1b_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_12 = local_t2p_l1937_6f7a999de9_5.get()
                            local_t2p_l1940_2435d75da1_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1940_2435d75da1_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1938_52ba017917_7
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1939_9246affe1b_10
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1940_2435d75da1_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l1940_2435d75da1_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_25 = local_t2p_l1933_0e7d03d5a6_1.get()
                        local_t2p_l1941_e81d1b1fb1_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1941_e81d1b1fb1_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l1941_e81d1b1fb1_25
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "maybeNotify"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l1942_30afcc0432_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l1942_30afcc0432_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1941_e81d1b1fb1_25
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l1942_30afcc0432_32
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l1943_6e28042bce_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l1943_6e28042bce_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l1943_6e28042bce_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l1941_e81d1b1fb1_25
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l1942_30afcc0432_32
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        try:
                            value_46 = _Vector([], 0)
                            local_t2p_l1944_e286f8afbd_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l1944_e286f8afbd_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d = False
def fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d(state, local_t2p_l2282_669bd9c4bd_0, local_t2p_l2283_2dbf54724d_1, local_t2p_l2284_7efd6eda57_2, local_t2p_l2285_cb2d10ff71_3, local_t2p_l2286_8007a5bccd_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d = True
    with state._heap.frame(state, (local_t2p_l2282_669bd9c4bd_0, local_t2p_l2283_2dbf54724d_1, local_t2p_l2284_7efd6eda57_2, local_t2p_l2285_cb2d10ff71_3, local_t2p_l2286_8007a5bccd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2283_2dbf54724d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("options")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("enabled")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                value_15 = not (value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_20 = local_t2p_l2283_2dbf54724d_1.get()
                                local_t2p_l2287_275f1999bb_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l2287_275f1999bb_20)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_22 = "scrollRect"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                local_t2p_l2288_a507475d5f_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l2288_a507475d5f_23)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l2289_1cf227b0d9_25 = value_25
                                    _roots.scopes[-1].append(local_t2p_l2289_1cf227b0d9_25)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l2287_275f1999bb_20
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l2288_a507475d5f_23
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l2289_1cf227b0d9_25
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(True)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_28, value_30, value_32, value_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = local_t2p_l2289_1cf227b0d9_25
                                value_36 = value_35
                            value_37 = _roots.keep(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = 0.0
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                        _roots.operands[0].append(value_39)
                        return value_39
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
                        value_40 = local_t2p_l2283_2dbf54724d_1.get()
                        local_t2p_l2290_6d1b98ad54_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l2290_6d1b98ad54_40)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_42 = "scrollRect"
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                        local_t2p_l2291_f043f8c07b_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l2291_f043f8c07b_43)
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
                                    value_45 = local_t2p_l2283_2dbf54724d_1.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("scrollRect")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l2292_b2ab7afeb7_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l2292_b2ab7afeb7_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = local_t2p_l2292_b2ab7afeb7_48
                                value_51 = value_50.tag
                                value_52 = value_51 == 0
                                value_53 = value_52
                                if not value_52:
                                    value_54 = local_t2p_l2292_b2ab7afeb7_48
                                    value_55 = value_54.tag
                                    value_56 = value_55 == 1
                                    value_53 = value_56
                                if value_53:
                                    value_58 = local_t2p_l2283_2dbf54724d_1.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("options")
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell("initialRect")
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_57 = value_64
                                else:
                                    value_65 = local_t2p_l2292_b2ab7afeb7_48
                                    value_57 = value_65
                                value_66 = _roots.keep(value_57)
                            local_t2p_l2293_7ff8aea2ec_66 = value_66
                            _roots.scopes[-1].append(local_t2p_l2293_7ff8aea2ec_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_68 = local_t2p_l2290_6d1b98ad54_40
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l2291_f043f8c07b_43
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l2293_7ff8aea2ec_66
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(True)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_69, value_71, value_73, value_74)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_76 = local_t2p_l2293_7ff8aea2ec_66
                        value_77 = value_76
                    value_78 = _roots.keep(value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l2283_2dbf54724d_1.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("scrollRect")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l2283_2dbf54724d_1.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("options")
                _stmt_stack[-1].append(value_86)
                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("horizontal")
                _stmt_stack[-1].append(value_89)
                value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                if value_92:
                    value_94 = "width"
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                    _stmt_stack[-1].append(value_95)
                    value_93 = value_95
                else:
                    value_96 = "height"
                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                    _stmt_stack[-1].append(value_97)
                    value_93 = value_97
                value_98 = _Cell(value_93)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_83, value_98)
                _stmt_stack[-1].append(value_99)
                _roots.operands[0].append(value_99)
                return value_99
            except (_Return, _Thrown) as _stmt_error:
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
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_100)
                return value_100
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef = False
def fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef(state, local_t2p_l2387_6edb331aa4_0, local_t2p_l2388_ad22449c8c_1, local_t2p_l2389_f3d10a2b0c_2, local_t2p_l2390_aae3da418d_3, local_t2p_l2391_aae9182ef0_4, local_t2p_l2392_573713d5e5_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef = True
    with state._heap.frame(state, (local_t2p_l2387_6edb331aa4_0, local_t2p_l2388_ad22449c8c_1, local_t2p_l2389_f3d10a2b0c_2, local_t2p_l2390_aae3da418d_3, local_t2p_l2391_aae9182ef0_4, local_t2p_l2392_573713d5e5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2387_6edb331aa4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2388_ad22449c8c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2392_573713d5e5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2389_f3d10a2b0c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2390_aae3da418d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43 = False
def fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43(state, local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1, local_t2p_l2395_24c24955ca_2, local_t2p_l2396_f7888f7815_3, local_t2p_l2397_41e4c50039_4, local_t2p_l2398_8fbc045fe4_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43 = True
    with state._heap.frame(state, (local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1, local_t2p_l2395_24c24955ca_2, local_t2p_l2396_f7888f7815_3, local_t2p_l2397_41e4c50039_4, local_t2p_l2398_8fbc045fe4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2394_09b31e8bbe_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("itemSizeCache")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2399_59d403042f_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2399_59d403042f_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2399_59d403042f_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "set"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2400_f66aabf3ee_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2400_f66aabf3ee_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2399_59d403042f_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2400_f66aabf3ee_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2401_867febf691_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2401_867febf691_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2401_867febf691_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2399_59d403042f_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2400_f66aabf3ee_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l2398_8fbc045fe4_5.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("key")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l2398_8fbc045fe4_5.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("size")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_35, value_40], 2))
                            local_t2p_l2402_533fd0da7e_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l2402_533fd0da7e_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_45)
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
            try:
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a = False
def fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a(state, local_t2p_l2860_cccc1bde53_0, local_t2p_l2861_b70f6fbd49_1, local_t2p_l2862_12b3516db0_2, local_t2p_l2863_f6417a77c1_3, local_t2p_l2864_eb82e885b4_4, local_t2p_l2865_2f44a2d4a9_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a, unit_232313f05355, unit_4d89f1d7a209, unit_4e31027b0653, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a = True
    with state._heap.frame(state, (local_t2p_l2860_cccc1bde53_0, local_t2p_l2861_b70f6fbd49_1, local_t2p_l2862_12b3516db0_2, local_t2p_l2863_f6417a77c1_3, local_t2p_l2864_eb82e885b4_4, local_t2p_l2865_2f44a2d4a9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("index")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2866_fc3f3a72d8_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2866_fc3f3a72d8_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("key")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2867_8f9bdcf0d5_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2867_8f9bdcf0d5_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("prevNode")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l2868_b317765c19_17 = value_17
                _roots.scopes[-1].append(local_t2p_l2868_b317765c19_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2865_2f44a2d4a9_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                value_22 = not (value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                if value_26:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2861_b70f6fbd49_1.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("elementsCache")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l2869_ddd0305f97_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l2869_ddd0305f97_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l2869_ddd0305f97_30
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = "forEach"
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l2870_2aee5315ee_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l2870_2aee5315ee_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l2869_ddd0305f97_30
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l2870_2aee5315ee_37
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l2871_691a6d4acb_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l2871_691a6d4acb_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = local_t2p_l2871_691a6d4acb_43
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l2869_ddd0305f97_30
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l2870_2aee5315ee_37
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_51 = _Cell("")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("(cached,key2)=>{if(!cached.isConnected){this.observer.unobserve(cached);this.elementsCache.delete(key2)}}")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(False)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(True)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l2860_cccc1bde53_0.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l2861_b70f6fbd49_1.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    def value_60(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_61 = capture0.get()
                                            value_62 = _Cell(value_61)
                                            value_63 = capture1.get()
                                            value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                                            value_65 = _Cell(value_64)
                                            return value_60(value_62, value_65)
                                        return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078), (state, capture0, capture1,))
                                    value_66 = _roots.keep(value_60(value_57, value_59))
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_51, value_52, value_53, value_54, value_55, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _roots.keep(_Vector([value_69], 1))
                                    local_t2p_l2872_70ca752c9f_70 = _roots.bind(_Cell(value_70))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_72 = _roots.keep(local_t2p_l2872_70ca752c9f_70)
                                value_73 = value_72
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = value_75
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_77)
                        return value_77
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
                value_78 = local_t2p_l2866_fc3f3a72d8_9
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                with _roots.heap.scope_context:
                    try:
                        value_80 = local_t2p_l2861_b70f6fbd49_1.get()
                        local_t2p_l2873_c16f6eaadb_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l2873_c16f6eaadb_80)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l2873_c16f6eaadb_80
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = "indexFromElement"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_83, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l2874_8fdb0a19c9_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l2874_8fdb0a19c9_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l2873_c16f6eaadb_80
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l2874_8fdb0a19c9_87
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_90, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l2875_fa6bfcd261_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l2875_fa6bfcd261_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_95 = local_t2p_l2875_fa6bfcd261_93
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l2873_c16f6eaadb_80
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l2874_8fdb0a19c9_87
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    with _roots.heap.scope_context:
                        try:
                            value_101 = local_t2p_l2865_2f44a2d4a9_5.get()
                            value_102 = _Cell(value_101)
                            value_103 = _Vector([value_102], 1)
                            local_t2p_l2876_52add3e195_103 = _roots.bind(_Cell(value_103))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_105 = _roots.keep(local_t2p_l2876_52add3e195_103)
                        value_106 = value_105
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_96, value_98, value_100, value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = value_108
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_112 = local_t2p_l2861_b70f6fbd49_1.get()
                        local_t2p_l2877_b1b7ff14a7_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l2877_b1b7ff14a7_112)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l2877_b1b7ff14a7_112
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = "isIndexInRange"
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_115, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l2878_02cfe5e390_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l2878_02cfe5e390_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l2877_b1b7ff14a7_112
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l2878_02cfe5e390_119
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_122, value_124)
                        _stmt_stack[-1].append(value_125)
                        local_t2p_l2879_a3a324f11c_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l2879_a3a324f11c_125)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = local_t2p_l2879_a3a324f11c_125
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = local_t2p_l2877_b1b7ff14a7_112
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = local_t2p_l2878_02cfe5e390_119
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_133 = local_t2p_l2866_fc3f3a72d8_9
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _roots.keep(_Vector([value_136], 1))
                            local_t2p_l2880_e3fd7a56c0_137 = _roots.bind(_Cell(value_137))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = _roots.keep(local_t2p_l2880_e3fd7a56c0_137)
                        value_140 = value_139
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_128, value_130, value_132, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_144)
                value_146 = not (value_145)
                value_147 = value_146
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_149)
                if value_150:
                    try:
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_151)
                        return value_151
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
                value_152 = local_t2p_l2867_8f9bdcf0d5_13
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l2861_b70f6fbd49_1.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell("options")
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l2881_34a726802b_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l2881_34a726802b_157)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_159 = local_t2p_l2881_34a726802b_157
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = "getItemKey"
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_160, value_163)
                        _stmt_stack[-1].append(value_164)
                        local_t2p_l2882_d7691964a6_164 = value_164
                        _roots.scopes[-1].append(local_t2p_l2882_d7691964a6_164)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_166 = local_t2p_l2881_34a726802b_157
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = local_t2p_l2882_d7691964a6_164
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_167, value_169)
                        _stmt_stack[-1].append(value_170)
                        local_t2p_l2883_26a18b66a6_170 = value_170
                        _roots.scopes[-1].append(local_t2p_l2883_26a18b66a6_170)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_172 = local_t2p_l2883_26a18b66a6_170
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = local_t2p_l2881_34a726802b_157
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = local_t2p_l2882_d7691964a6_164
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_178 = local_t2p_l2866_fc3f3a72d8_9
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _roots.keep(_Vector([value_181], 1))
                            local_t2p_l2884_5eae0c7da6_182 = _roots.bind(_Cell(value_182))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_184 = _roots.keep(local_t2p_l2884_5eae0c7da6_182)
                        value_185 = value_184
                    value_186 = _Cell(value_185)
                    _stmt_stack[-1].append(value_186)
                    value_187 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_173, value_175, value_177, value_186)
                    _stmt_stack[-1].append(value_187)
                    value_188 = value_187
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_189)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_191 = local_t2p_l2868_b317765c19_17
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_193 = local_t2p_l2861_b70f6fbd49_1.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell("elementsCache")
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                        _stmt_stack[-1].append(value_196)
                        local_t2p_l2885_8148a133b5_196 = value_196
                        _roots.scopes[-1].append(local_t2p_l2885_8148a133b5_196)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_198 = local_t2p_l2885_8148a133b5_196
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = "get"
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_199, value_202)
                        _stmt_stack[-1].append(value_203)
                        local_t2p_l2886_4d7394d300_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l2886_4d7394d300_203)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l2885_8148a133b5_196
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l2886_4d7394d300_203
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_206, value_208)
                        _stmt_stack[-1].append(value_209)
                        local_t2p_l2887_2942209dab_209 = value_209
                        _roots.scopes[-1].append(local_t2p_l2887_2942209dab_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_211 = local_t2p_l2887_2942209dab_209
                    value_212 = _Cell(value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = local_t2p_l2885_8148a133b5_196
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = local_t2p_l2886_4d7394d300_203
                    value_216 = _Cell(value_215)
                    _stmt_stack[-1].append(value_216)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_217 = local_t2p_l2867_8f9bdcf0d5_13
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _roots.keep(_Vector([value_220], 1))
                            local_t2p_l2888_dbea72fed7_221 = _roots.bind(_Cell(value_221))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_223 = _roots.keep(local_t2p_l2888_dbea72fed7_221)
                        value_224 = value_223
                    value_225 = _Cell(value_224)
                    _stmt_stack[-1].append(value_225)
                    value_226 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_212, value_214, value_216, value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = value_226
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_192, value_228)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_230 = local_t2p_l2868_b317765c19_17
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = local_t2p_l2865_2f44a2d4a9_5.get()
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_233, value_235)
                value_237 = not (value_236)
                value_238 = value_237
                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_238,))
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_240)
                if value_241:
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l2868_b317765c19_17
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_245)
                        if value_246:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_247 = local_t2p_l2861_b70f6fbd49_1.get()
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = _Cell("observer")
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_248, value_249)
                                        _stmt_stack[-1].append(value_250)
                                        local_t2p_l2889_9fbe72d862_250 = value_250
                                        _roots.scopes[-1].append(local_t2p_l2889_9fbe72d862_250)
                                    with _roots.heap.statement_context:
                                        value_252 = local_t2p_l2889_9fbe72d862_250
                                        value_253 = _Cell(value_252)
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = "unobserve"
                                        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = _Cell(value_255)
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_253, value_256)
                                        _stmt_stack[-1].append(value_257)
                                        local_t2p_l2890_a92042bd63_257 = value_257
                                        _roots.scopes[-1].append(local_t2p_l2890_a92042bd63_257)
                                    with _roots.heap.statement_context:
                                        value_259 = local_t2p_l2889_9fbe72d862_250
                                        value_260 = _Cell(value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = local_t2p_l2890_a92042bd63_257
                                        value_262 = _Cell(value_261)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_260, value_262)
                                        _stmt_stack[-1].append(value_263)
                                        local_t2p_l2891_dcab88f2e5_263 = value_263
                                        _roots.scopes[-1].append(local_t2p_l2891_dcab88f2e5_263)
                                    value_265 = local_t2p_l2891_dcab88f2e5_263
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = local_t2p_l2889_9fbe72d862_250
                                    value_268 = _Cell(value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = local_t2p_l2890_a92042bd63_257
                                    value_270 = _Cell(value_269)
                                    _stmt_stack[-1].append(value_270)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_271 = local_t2p_l2868_b317765c19_17
                                            value_272 = _Cell(value_271)
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                            _stmt_stack[-1].append(value_273)
                                            value_274 = _Cell(value_273)
                                            _stmt_stack[-1].append(value_274)
                                            value_275 = _roots.keep(_Vector([value_274], 1))
                                            local_t2p_l2892_29ce2b5977_275 = _roots.bind(_Cell(value_275))
                                        value_277 = _roots.keep(local_t2p_l2892_29ce2b5977_275)
                                        value_278 = value_277
                                    value_279 = _Cell(value_278)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_266, value_268, value_270, value_279)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = value_280
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_282 = local_t2p_l2861_b70f6fbd49_1.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = _Cell("observer")
                                _stmt_stack[-1].append(value_284)
                                value_285 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_283, value_284)
                                _stmt_stack[-1].append(value_285)
                                local_t2p_l2893_68e7608564_285 = value_285
                                _roots.scopes[-1].append(local_t2p_l2893_68e7608564_285)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_287 = local_t2p_l2893_68e7608564_285
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = "observe"
                                value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                                _stmt_stack[-1].append(value_290)
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_288, value_291)
                                _stmt_stack[-1].append(value_292)
                                local_t2p_l2894_69d91519a4_292 = value_292
                                _roots.scopes[-1].append(local_t2p_l2894_69d91519a4_292)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_294 = local_t2p_l2893_68e7608564_285
                                value_295 = _Cell(value_294)
                                _stmt_stack[-1].append(value_295)
                                value_296 = local_t2p_l2894_69d91519a4_292
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_295, value_297)
                                _stmt_stack[-1].append(value_298)
                                local_t2p_l2895_343d458a8a_298 = value_298
                                _roots.scopes[-1].append(local_t2p_l2895_343d458a8a_298)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_300 = local_t2p_l2895_343d458a8a_298
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = local_t2p_l2893_68e7608564_285
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = local_t2p_l2894_69d91519a4_292
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            with _roots.heap.scope_context:
                                try:
                                    value_306 = local_t2p_l2865_2f44a2d4a9_5.get()
                                    value_307 = _Cell(value_306)
                                    value_308 = _Vector([value_307], 1)
                                    local_t2p_l2896_f91db88369_308 = _roots.bind(_Cell(value_308))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_310 = _roots.keep(local_t2p_l2896_f91db88369_308)
                                value_311 = value_310
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_301, value_303, value_305, value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = value_313
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_315 = local_t2p_l2861_b70f6fbd49_1.get()
                                _stmt_stack[-1].append(value_315)
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                value_317 = _Cell("elementsCache")
                                _stmt_stack[-1].append(value_317)
                                value_318 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_316, value_317)
                                _stmt_stack[-1].append(value_318)
                                local_t2p_l2897_7dd120dcba_318 = value_318
                                _roots.scopes[-1].append(local_t2p_l2897_7dd120dcba_318)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_320 = local_t2p_l2897_7dd120dcba_318
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = "set"
                                value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                                _stmt_stack[-1].append(value_323)
                                value_324 = _Cell(value_323)
                                _stmt_stack[-1].append(value_324)
                                value_325 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_321, value_324)
                                _stmt_stack[-1].append(value_325)
                                local_t2p_l2898_8ce9f2b924_325 = value_325
                                _roots.scopes[-1].append(local_t2p_l2898_8ce9f2b924_325)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_327 = local_t2p_l2897_7dd120dcba_318
                                value_328 = _Cell(value_327)
                                _stmt_stack[-1].append(value_328)
                                value_329 = local_t2p_l2898_8ce9f2b924_325
                                value_330 = _Cell(value_329)
                                _stmt_stack[-1].append(value_330)
                                value_331 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_328, value_330)
                                _stmt_stack[-1].append(value_331)
                                local_t2p_l2899_da4f491e27_331 = value_331
                                _roots.scopes[-1].append(local_t2p_l2899_da4f491e27_331)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_333 = local_t2p_l2899_da4f491e27_331
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = local_t2p_l2897_7dd120dcba_318
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = local_t2p_l2898_8ce9f2b924_325
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_339 = local_t2p_l2867_8f9bdcf0d5_13
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = local_t2p_l2865_2f44a2d4a9_5.get()
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _roots.keep(_Vector([value_342, value_344], 2))
                                    local_t2p_l2900_6ede755032_345 = _roots.bind(_Cell(value_345))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_347 = _roots.keep(local_t2p_l2900_6ede755032_345)
                                value_348 = value_347
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_334, value_336, value_338, value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = value_350
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_352 = local_t2p_l2861_b70f6fbd49_1.get()
                                _stmt_stack[-1].append(value_352)
                                value_353 = _Cell(value_352)
                                _stmt_stack[-1].append(value_353)
                                value_354 = _Cell("isScrolling")
                                _stmt_stack[-1].append(value_354)
                                value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_353, value_354)
                                _stmt_stack[-1].append(value_355)
                                value_356 = _Cell(value_355)
                                _stmt_stack[-1].append(value_356)
                                value_357 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_356)
                                value_358 = not (value_357)
                                value_359 = value_358
                                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_359,))
                                _stmt_stack[-1].append(value_360)
                                local_t2p_l2901_d47f5c823d_360 = value_360
                                _roots.scopes[-1].append(local_t2p_l2901_d47f5c823d_360)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_362 = local_t2p_l2901_d47f5c823d_360
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_363)
                            if value_364:
                                value_366 = local_t2p_l2901_d47f5c823d_360
                                value_365 = value_366
                            else:
                                value_367 = local_t2p_l2861_b70f6fbd49_1.get()
                                _stmt_stack[-1].append(value_367)
                                value_368 = _Cell(value_367)
                                _stmt_stack[-1].append(value_368)
                                value_369 = _Cell("scrollState")
                                _stmt_stack[-1].append(value_369)
                                value_370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_368, value_369)
                                _stmt_stack[-1].append(value_370)
                                value_365 = value_370
                            value_371 = _roots.keep(value_365)
                        local_t2p_l2902_bd0ea40e7b_371 = value_371
                        _roots.scopes[-1].append(local_t2p_l2902_bd0ea40e7b_371)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_373 = local_t2p_l2902_bd0ea40e7b_371
                    value_374 = _Cell(value_373)
                    _stmt_stack[-1].append(value_374)
                    value_375 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_374)
                    if value_375:
                        with _roots.heap.scope_context:
                            try:
                                value_377 = local_t2p_l2861_b70f6fbd49_1.get()
                                local_t2p_l2903_7675bd90fe_377 = value_377
                                _roots.scopes[-1].append(local_t2p_l2903_7675bd90fe_377)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_379 = local_t2p_l2903_7675bd90fe_377
                                value_380 = _Cell(value_379)
                                _stmt_stack[-1].append(value_380)
                                value_381 = "shouldMeasureDuringScroll"
                                value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                _stmt_stack[-1].append(value_382)
                                value_383 = _Cell(value_382)
                                _stmt_stack[-1].append(value_383)
                                value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_380, value_383)
                                _stmt_stack[-1].append(value_384)
                                local_t2p_l2904_3277d39b56_384 = value_384
                                _roots.scopes[-1].append(local_t2p_l2904_3277d39b56_384)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_386 = local_t2p_l2903_7675bd90fe_377
                                value_387 = _Cell(value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = local_t2p_l2904_3277d39b56_384
                                value_389 = _Cell(value_388)
                                _stmt_stack[-1].append(value_389)
                                value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_387, value_389)
                                _stmt_stack[-1].append(value_390)
                                local_t2p_l2905_f27de97a05_390 = value_390
                                _roots.scopes[-1].append(local_t2p_l2905_f27de97a05_390)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_392 = local_t2p_l2905_f27de97a05_390
                            value_393 = _Cell(value_392)
                            _stmt_stack[-1].append(value_393)
                            value_394 = local_t2p_l2903_7675bd90fe_377
                            value_395 = _Cell(value_394)
                            _stmt_stack[-1].append(value_395)
                            value_396 = local_t2p_l2904_3277d39b56_384
                            value_397 = _Cell(value_396)
                            _stmt_stack[-1].append(value_397)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_398 = local_t2p_l2866_fc3f3a72d8_9
                                    value_399 = _Cell(value_398)
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399)
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = _Cell(value_400)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = _roots.keep(_Vector([value_401], 1))
                                    local_t2p_l2906_b77548101b_402 = _roots.bind(_Cell(value_402))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_404 = _roots.keep(local_t2p_l2906_b77548101b_402)
                                value_405 = value_404
                            value_406 = _Cell(value_405)
                            _stmt_stack[-1].append(value_406)
                            value_407 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_393, value_395, value_397, value_406)
                            _stmt_stack[-1].append(value_407)
                            value_408 = value_407
                        value_376 = value_408
                    else:
                        value_409 = local_t2p_l2902_bd0ea40e7b_371
                        value_376 = value_409
                    value_410 = _roots.keep(value_376)
                value_411 = _Cell(value_410)
                _stmt_stack[-1].append(value_411)
                value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_411)
                if value_412:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_413 = local_t2p_l2861_b70f6fbd49_1.get()
                                local_t2p_l2907_8fb35d0450_413 = value_413
                                _roots.scopes[-1].append(local_t2p_l2907_8fb35d0450_413)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_415 = local_t2p_l2907_8fb35d0450_413
                                value_416 = _Cell(value_415)
                                _stmt_stack[-1].append(value_416)
                                value_417 = "resizeItem"
                                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                _stmt_stack[-1].append(value_418)
                                value_419 = _Cell(value_418)
                                _stmt_stack[-1].append(value_419)
                                value_420 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_416, value_419)
                                _stmt_stack[-1].append(value_420)
                                local_t2p_l2908_4886336e0d_420 = value_420
                                _roots.scopes[-1].append(local_t2p_l2908_4886336e0d_420)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_422 = local_t2p_l2907_8fb35d0450_413
                                value_423 = _Cell(value_422)
                                _stmt_stack[-1].append(value_423)
                                value_424 = local_t2p_l2908_4886336e0d_420
                                value_425 = _Cell(value_424)
                                _stmt_stack[-1].append(value_425)
                                value_426 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_423, value_425)
                                _stmt_stack[-1].append(value_426)
                                local_t2p_l2909_b7755bb608_426 = value_426
                                _roots.scopes[-1].append(local_t2p_l2909_b7755bb608_426)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_428 = local_t2p_l2909_b7755bb608_426
                            value_429 = _Cell(value_428)
                            _stmt_stack[-1].append(value_429)
                            value_430 = local_t2p_l2907_8fb35d0450_413
                            value_431 = _Cell(value_430)
                            _stmt_stack[-1].append(value_431)
                            value_432 = local_t2p_l2908_4886336e0d_420
                            value_433 = _Cell(value_432)
                            _stmt_stack[-1].append(value_433)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_434 = local_t2p_l2866_fc3f3a72d8_9
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_435)
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = _Cell(value_436)
                                    _stmt_stack[-1].append(value_437)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_438 = local_t2p_l2861_b70f6fbd49_1.get()
                                            _stmt_stack[-1].append(value_438)
                                            value_439 = _Cell(value_438)
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell("options")
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_439, value_440)
                                            _stmt_stack[-1].append(value_441)
                                            local_t2p_l2910_a4bd44e68c_441 = value_441
                                            _roots.scopes[-1].append(local_t2p_l2910_a4bd44e68c_441)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_443 = local_t2p_l2910_a4bd44e68c_441
                                            value_444 = _Cell(value_443)
                                            _stmt_stack[-1].append(value_444)
                                            value_445 = "measureElement"
                                            value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                                            _stmt_stack[-1].append(value_446)
                                            value_447 = _Cell(value_446)
                                            _stmt_stack[-1].append(value_447)
                                            value_448 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_444, value_447)
                                            _stmt_stack[-1].append(value_448)
                                            local_t2p_l2911_f55669b6bb_448 = value_448
                                            _roots.scopes[-1].append(local_t2p_l2911_f55669b6bb_448)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_450 = local_t2p_l2910_a4bd44e68c_441
                                            value_451 = _Cell(value_450)
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = local_t2p_l2911_f55669b6bb_448
                                            value_453 = _Cell(value_452)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_451, value_453)
                                            _stmt_stack[-1].append(value_454)
                                            local_t2p_l2912_b36d9dfdb2_454 = value_454
                                            _roots.scopes[-1].append(local_t2p_l2912_b36d9dfdb2_454)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_456 = local_t2p_l2912_b36d9dfdb2_454
                                        value_457 = _Cell(value_456)
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = local_t2p_l2910_a4bd44e68c_441
                                        value_459 = _Cell(value_458)
                                        _stmt_stack[-1].append(value_459)
                                        value_460 = local_t2p_l2911_f55669b6bb_448
                                        value_461 = _Cell(value_460)
                                        _stmt_stack[-1].append(value_461)
                                        def value_462():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_463 = local_t2p_l2865_2f44a2d4a9_5.get()
                                                    _stmt_stack[-1].append(value_463)
                                                    value_464 = _Cell(value_463)
                                                    _stmt_stack[-1].append(value_464)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_465 = 0.0
                                                            value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_465,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = value_467
                                                    value_469 = _Cell(value_468)
                                                    _stmt_stack[-1].append(value_469)
                                                    value_470 = local_t2p_l2861_b70f6fbd49_1.get()
                                                    _stmt_stack[-1].append(value_470)
                                                    value_471 = _Cell(value_470)
                                                    _stmt_stack[-1].append(value_471)
                                                    value_472 = _roots.keep(_Vector([value_464, value_469, value_471], 3))
                                                    local_t2p_l2913_c9cf728e16_472 = _roots.bind(_Cell(value_472))
                                                value_474 = _roots.keep(local_t2p_l2913_c9cf728e16_472)
                                                value_475 = value_474
                                            return value_475
                                        value_476 = _roots.keep(value_462())
                                        value_477 = _Cell(value_476)
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_457, value_459, value_461, value_477)
                                        _stmt_stack[-1].append(value_478)
                                        value_479 = value_478
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = _roots.keep(_Vector([value_437, value_480], 2))
                                    local_t2p_l2914_77a2e458a7_481 = _roots.bind(_Cell(value_481))
                                value_483 = _roots.keep(local_t2p_l2914_77a2e458a7_481)
                                value_484 = value_483
                            value_485 = _Cell(value_484)
                            _stmt_stack[-1].append(value_485)
                            value_486 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_429, value_431, value_433, value_485)
                            _stmt_stack[-1].append(value_486)
                            value_487 = value_486
                else:
                    pass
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f = False
def fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f(state, local_t2p_l3346_feac028b09_0, local_t2p_l3347_982862c29c_1, local_t2p_l3348_9c6f42f660_2, local_t2p_l3349_21a39c7a33_3, local_t2p_l3350_cb4a3d49c2_4, local_t2p_l3351_37a63b0dd7_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f, unit_8ce6fe68a7a5, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f = True
    with state._heap.frame(state, (local_t2p_l3346_feac028b09_0, local_t2p_l3347_982862c29c_1, local_t2p_l3348_9c6f42f660_2, local_t2p_l3349_21a39c7a33_3, local_t2p_l3350_cb4a3d49c2_4, local_t2p_l3351_37a63b0dd7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3346_feac028b09_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3347_982862c29c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3351_37a63b0dd7_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3348_9c6f42f660_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3349_21a39c7a33_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3351_37a63b0dd7_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3351_37a63b0dd7_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94 = False
def fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94(state, local_t2p_l3453_36e3b45c01_0, local_t2p_l3454_e1ee2b0f22_1, local_t2p_l3455_4a2a5aa69a_2, local_t2p_l3456_e2f22c3609_3, local_t2p_l3457_b763ec8194_4, local_t2p_l3458_696b705923_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94, unit_9e9201baafa1, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94 = True
    with state._heap.frame(state, (local_t2p_l3453_36e3b45c01_0, local_t2p_l3454_e1ee2b0f22_1, local_t2p_l3455_4a2a5aa69a_2, local_t2p_l3456_e2f22c3609_3, local_t2p_l3457_b763ec8194_4, local_t2p_l3458_696b705923_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3453_36e3b45c01_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3454_e1ee2b0f22_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3458_696b705923_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3455_4a2a5aa69a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3456_e2f22c3609_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3458_696b705923_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3458_696b705923_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77 = False
def fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77(state, local_t2p_l3492_880fc14f88_0, local_t2p_l3493_074340d6d2_1, local_t2p_l3494_afe5863b8a_2, local_t2p_l3495_dbe1d9045a_3, local_t2p_l3496_5edcf3939f_4, local_t2p_l3497_dbeb274dfe_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77, unit_c5fed1039dd5, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77 = True
    with state._heap.frame(state, (local_t2p_l3492_880fc14f88_0, local_t2p_l3493_074340d6d2_1, local_t2p_l3494_afe5863b8a_2, local_t2p_l3495_dbe1d9045a_3, local_t2p_l3496_5edcf3939f_4, local_t2p_l3497_dbeb274dfe_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3492_880fc14f88_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3493_074340d6d2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3497_dbeb274dfe_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3494_afe5863b8a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3495_dbe1d9045a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3497_dbeb274dfe_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5 = False
def fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5(state, local_t2p_l3931_2e3a9d03d5_0, local_t2p_l3932_31638d19f0_1, local_t2p_l3933_d7cd87e460_2, local_t2p_l3934_bd57e07bac_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5, unit_4e31027b0653, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5 = True
    with state._heap.frame(state, (local_t2p_l3931_2e3a9d03d5_0, local_t2p_l3932_31638d19f0_1, local_t2p_l3933_d7cd87e460_2, local_t2p_l3934_bd57e07bac_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3934_bd57e07bac_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3931_2e3a9d03d5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3932_31638d19f0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3934_bd57e07bac_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3934_bd57e07bac_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3934_bd57e07bac_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3934_bd57e07bac_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f = False
def fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f(state, local_t2p_l4052_00f392922b_0, local_t2p_l4053_615b41ef54_1, local_t2p_l4054_4b1d3f9e9f_2, local_t2p_l4055_c0e4825ffe_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f = True
    with state._heap.frame(state, (local_t2p_l4052_00f392922b_0, local_t2p_l4053_615b41ef54_1, local_t2p_l4054_4b1d3f9e9f_2, local_t2p_l4055_c0e4825ffe_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4052_00f392922b_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea = False
def fn_chunk_react_virtual_mjs__initialization__4bee67c0ea(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs__initialization__4bee67c0ea"
    global _linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea, unit_4029e073410b, unit_5f1acd6a945c, unit_9e9201baafa1, unit_e68ed830658d, unit_fa6768f26563, unit_ff6c52e2c129
    if not _linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap import chunk_react_virtual_5c519111aa as unit_ff6c52e2c129
        _linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac(state)
                    def clone():
                        return value_3()
                    return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3(state)
                    def clone():
                        return value_6()
                    return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3), (state, ))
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
                value_10 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170(state)
                    def clone():
                        return value_12()
                    return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210(state)
                    def clone():
                        return value_15()
                    return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210), (state, ))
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

_linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11 = False
def fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11(state):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11"
    global _linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11 = True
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
