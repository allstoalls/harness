# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_1_script_src_mjs_t2p_module_body____e5eb01d711 = False
def fn_boot_1_script_src_mjs_t2p_module_body____e5eb01d711(state) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_module_body____e5eb01d711"
    global _linked_fn_boot_1_script_src_mjs_t2p_module_body____e5eb01d711, unit_72981a21d3ff, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_module_body____e5eb01d711:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_module_body____e5eb01d711 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_top_1____81b3883720(state)
                local_t2p_l6_67104717c4_1 = value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_top_40779____7b1c08eeb0(state)
                local_t2p_l7_cf2c831fd4_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_1948____cd65ed3552 = False
def fn_boot_1_script_src_mjs_t2p_call_1948____cd65ed3552(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2, local_t2p_l140_e536a2cffc_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_1948____cd65ed3552"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_1948____cd65ed3552, unit_4d89f1d7a209, unit_72981a21d3ff
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_1948____cd65ed3552:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        _linked_fn_boot_1_script_src_mjs_t2p_call_1948____cd65ed3552 = True
    with state._heap.frame(state, (local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2, local_t2p_l140_e536a2cffc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l140_e536a2cffc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l137_81d478ef98_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l138_ca7e7b6362_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l139_5521bc3a57_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l140_e536a2cffc_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_fn_1948____08dfd84743(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_9201____a33d45c38f = False
def fn_boot_1_script_src_mjs_t2p_call_9201____a33d45c38f(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_9201____a33d45c38f"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_9201____a33d45c38f, unit_4d89f1d7a209, unit_72981a21d3ff
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_9201____a33d45c38f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        _linked_fn_boot_1_script_src_mjs_t2p_call_9201____a33d45c38f = True
    with state._heap.frame(state, (local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l437_889804e607_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l434_82ee72bd7a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l435_db9aa165d2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l436_f9299e6a57_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l437_889804e607_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l437_889804e607_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_fn_9201____08ab66c999(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_21618____26aed1d7bc = False
def fn_boot_1_script_src_mjs_t2p_fn_21618____26aed1d7bc(state, local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1, local_t2p_l699_7be156771c_2, local_t2p_l700_7aaa304b72_3, local_t2p_l701_5f794eb7c4_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_21618____26aed1d7bc"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_21618____26aed1d7bc, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eded15fa1b8d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_21618____26aed1d7bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_21618____26aed1d7bc = True
    with state._heap.frame(state, (local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1, local_t2p_l699_7be156771c_2, local_t2p_l700_7aaa304b72_3, local_t2p_l701_5f794eb7c4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("counts")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l702_aeca9e656a_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l702_aeca9e656a_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Map")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l703_80f3c30de0_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l703_80f3c30de0_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_22)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l701_5f794eb7c4_4.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsForOfStart_281304____ff684afb2c(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l704_98633b8250_26 = _roots.bind(_Cell(value_26))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l704_98633b8250_26.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(0.0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_29, value_30)
                        local_t2p_l705_e7f5534963_31 = value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_35 = local_t2p_l705_e7f5534963_31
                                            value_36 = value_35 >= 0.0
                                            value_37 = value_36
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_37:
                                            break
                                        try:
                                            def value_38():
                                                nonlocal local_t2p_l705_e7f5534963_31
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l704_98633b8250_26.get()
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = _Cell(value_39)
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = local_t2p_l705_e7f5534963_31
                                                        value_42 = _Cell(value_41)
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsForOfAt_286145____ed41813dc3(state, value_40, value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        local_t2p_l706_09657225a7_43 = value_43
                                                        _roots.scopes[-1].append(local_t2p_l706_09657225a7_43)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_45 = local_t2p_l702_aeca9e656a_8.get()
                                                                _stmt_stack[-1].append(value_45)
                                                                value_46 = _Cell(value_45)
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                                                                _stmt_stack[-1].append(value_47)
                                                                local_t2p_l707_808941561b_47 = value_47
                                                                _roots.scopes[-1].append(local_t2p_l707_808941561b_47)
                                                            with _roots.heap.statement_context:
                                                                value_49 = local_t2p_l707_808941561b_47
                                                                value_50 = _Cell(value_49)
                                                                _stmt_stack[-1].append(value_50)
                                                                value_51 = "set"
                                                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                                                _stmt_stack[-1].append(value_52)
                                                                value_53 = _Cell(value_52)
                                                                _stmt_stack[-1].append(value_53)
                                                                value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_50, value_53)
                                                                _stmt_stack[-1].append(value_54)
                                                                local_t2p_l708_5e30f2c0b4_54 = value_54
                                                                _roots.scopes[-1].append(local_t2p_l708_5e30f2c0b4_54)
                                                            with _roots.heap.statement_context:
                                                                value_56 = local_t2p_l707_808941561b_47
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = local_t2p_l708_5e30f2c0b4_54
                                                                value_59 = _Cell(value_58)
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_57, value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                local_t2p_l709_b1faa52625_60 = value_60
                                                                _roots.scopes[-1].append(local_t2p_l709_b1faa52625_60)
                                                            value_62 = local_t2p_l709_b1faa52625_60
                                                            value_63 = _Cell(value_62)
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = local_t2p_l707_808941561b_47
                                                            value_65 = _Cell(value_64)
                                                            _stmt_stack[-1].append(value_65)
                                                            value_66 = local_t2p_l708_5e30f2c0b4_54
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_68 = local_t2p_l706_09657225a7_43
                                                                    value_69 = _Cell(value_68)
                                                                    _stmt_stack[-1].append(value_69)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_70 = local_t2p_l702_aeca9e656a_8.get()
                                                                                    _stmt_stack[-1].append(value_70)
                                                                                    value_71 = _Cell(value_70)
                                                                                    _stmt_stack[-1].append(value_71)
                                                                                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                                                                                    _stmt_stack[-1].append(value_72)
                                                                                    local_t2p_l710_4392852b6a_72 = value_72
                                                                                    _roots.scopes[-1].append(local_t2p_l710_4392852b6a_72)
                                                                                with _roots.heap.statement_context:
                                                                                    value_74 = local_t2p_l710_4392852b6a_72
                                                                                    value_75 = _Cell(value_74)
                                                                                    _stmt_stack[-1].append(value_75)
                                                                                    value_76 = "get"
                                                                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                                                                    _stmt_stack[-1].append(value_77)
                                                                                    value_78 = _Cell(value_77)
                                                                                    _stmt_stack[-1].append(value_78)
                                                                                    value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_75, value_78)
                                                                                    _stmt_stack[-1].append(value_79)
                                                                                    local_t2p_l711_e6ca9a797e_79 = value_79
                                                                                    _roots.scopes[-1].append(local_t2p_l711_e6ca9a797e_79)
                                                                                with _roots.heap.statement_context:
                                                                                    value_81 = local_t2p_l710_4392852b6a_72
                                                                                    value_82 = _Cell(value_81)
                                                                                    _stmt_stack[-1].append(value_82)
                                                                                    value_83 = local_t2p_l711_e6ca9a797e_79
                                                                                    value_84 = _Cell(value_83)
                                                                                    _stmt_stack[-1].append(value_84)
                                                                                    value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_82, value_84)
                                                                                    _stmt_stack[-1].append(value_85)
                                                                                    local_t2p_l712_bf83713cf2_85 = value_85
                                                                                    _roots.scopes[-1].append(local_t2p_l712_bf83713cf2_85)
                                                                                value_87 = local_t2p_l712_bf83713cf2_85
                                                                                value_88 = _Cell(value_87)
                                                                                _stmt_stack[-1].append(value_88)
                                                                                value_89 = local_t2p_l710_4392852b6a_72
                                                                                value_90 = _Cell(value_89)
                                                                                _stmt_stack[-1].append(value_90)
                                                                                value_91 = local_t2p_l711_e6ca9a797e_79
                                                                                value_92 = _Cell(value_91)
                                                                                _stmt_stack[-1].append(value_92)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_93 = local_t2p_l706_09657225a7_43
                                                                                        value_94 = _Cell(value_93)
                                                                                        value_95 = _Vector([value_94], 1)
                                                                                        local_t2p_l713_5ca124dbfe_95 = _roots.bind(_Cell(value_95))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_97 = _roots.keep(local_t2p_l713_5ca124dbfe_95)
                                                                                    value_98 = value_97
                                                                                value_99 = _Cell(value_98)
                                                                                _stmt_stack[-1].append(value_99)
                                                                                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_88, value_90, value_92, value_99)
                                                                                _stmt_stack[-1].append(value_100)
                                                                                value_101 = value_100
                                                                            local_t2p_l714_8cfc59fefb_101 = value_101
                                                                            _roots.scopes[-1].append(local_t2p_l714_8cfc59fefb_101)
                                                                        value_103 = local_t2p_l714_8cfc59fefb_101
                                                                        value_104 = value_103.tag
                                                                        value_105 = value_104 == 0
                                                                        value_106 = value_105
                                                                        if not value_105:
                                                                            value_107 = local_t2p_l714_8cfc59fefb_101
                                                                            value_108 = value_107.tag
                                                                            value_109 = value_108 == 1
                                                                            value_106 = value_109
                                                                        if value_106:
                                                                            value_111 = 0.0
                                                                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_111,))
                                                                            _stmt_stack[-1].append(value_112)
                                                                            value_110 = value_112
                                                                        else:
                                                                            value_113 = local_t2p_l714_8cfc59fefb_101
                                                                            value_110 = value_113
                                                                        value_114 = _roots.keep(value_110)
                                                                    value_115 = _Cell(value_114)
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = 1.0
                                                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_116,))
                                                                    _stmt_stack[-1].append(value_117)
                                                                    value_118 = _Cell(value_117)
                                                                    _stmt_stack[-1].append(value_118)
                                                                    value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_115, value_118)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = _Cell(value_119)
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = _roots.keep(_Vector([value_69, value_120], 2))
                                                                    local_t2p_l715_cfe8407563_121 = _roots.bind(_Cell(value_121))
                                                                value_123 = _roots.keep(local_t2p_l715_cfe8407563_121)
                                                                value_124 = value_123
                                                            value_125 = _Cell(value_124)
                                                            _stmt_stack[-1].append(value_125)
                                                            value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_63, value_65, value_67, value_125)
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = value_126
                                            value_38()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_128():
                                                nonlocal local_t2p_l705_e7f5534963_31
                                                _stmt_stack.append([])
                                                try:
                                                    value_129 = local_t2p_l704_98633b8250_26.get()
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = _Cell(value_129)
                                                    _stmt_stack[-1].append(value_130)
                                                    value_131 = local_t2p_l705_e7f5534963_31
                                                    value_132 = value_131 + 1.0
                                                    value_133 = _Cell(value_132)
                                                    _stmt_stack[-1].append(value_133)
                                                    value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_130, value_133)
                                                    local_t2p_l705_e7f5534963_31 = value_134
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_128()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l716_627dc18c6e_134 = _roots.bind(_Cell(value_34.value))
                                        with _roots.heap.statement_context:
                                            value_136 = None
                                            try:
                                                try:
                                                    def value_138():
                                                        nonlocal local_t2p_l705_e7f5534963_31
                                                        with _roots.heap.statement_context:
                                                            value_139 = local_t2p_l704_98633b8250_26.get()
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = _Cell(value_139)
                                                            _stmt_stack[-1].append(value_140)
                                                            value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_140)
                                                    value_138()
                                                except _Thrown as value_137:
                                                    if value_137.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l717_52e2ccf3b4_141 = _roots.bind(_Cell(value_137.value))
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
                                            value_143 = local_t2p_l716_627dc18c6e_134.get()
                                            _stmt_stack[-1].append(value_143)
                                            raise _Thrown("_exception_e18b50ad06c684", value_143, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_34:
                            value_33 = value_34
                        if not isinstance(value_33, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_33):
                                    _stmt_stack.append([])
                                    try:
                                        value_144 = local_t2p_l704_98633b8250_26.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_145)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_34:
                                value_33 = value_34
                        if value_33 is not None:
                            raise value_33
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_147 = _Vector([], 0)
                                        local_t2p_l718_7619bdef54_147 = _roots.bind(_Cell(value_147))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_149 = _roots.keep(local_t2p_l718_7619bdef54_147)
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = local_t2p_l702_aeca9e656a_8.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = _Cell(value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _Cell(value_153)
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsSpreadInto_287229____f4274b8655(state, value_150, value_154)
                                    value_156 = _roots.keep(local_t2p_l718_7619bdef54_147)
                                    value_157 = value_156
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_158)
                                _stmt_stack[-1].append(value_159)
                                local_t2p_l719_923b901014_159 = value_159
                                _roots.scopes[-1].append(local_t2p_l719_923b901014_159)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_161 = local_t2p_l719_923b901014_159
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = "map"
                                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_162, value_165)
                                _stmt_stack[-1].append(value_166)
                                local_t2p_l720_5eb1284116_166 = value_166
                                _roots.scopes[-1].append(local_t2p_l720_5eb1284116_166)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_168 = local_t2p_l719_923b901014_159
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = local_t2p_l720_5eb1284116_166
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_169, value_171)
                                _stmt_stack[-1].append(value_172)
                                local_t2p_l721_7cc20d5e03_172 = value_172
                                _roots.scopes[-1].append(local_t2p_l721_7cc20d5e03_172)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_174 = local_t2p_l721_7cc20d5e03_172
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = local_t2p_l719_923b901014_159
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l720_5eb1284116_166
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_180 = _Cell("")
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell("([failure,count])=>count===1?failure:`${failure} (${count} attempts)`")
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(False)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(True)
                                    _stmt_stack[-1].append(value_184)
                                    def value_185():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_21774____181d746b67(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_185()
                                        return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_21774____181d746b67, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_21774____181d746b67), (state, ))
                                    value_186 = _roots.keep(value_185())
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_180, value_181, value_182, value_183, value_184, value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _roots.keep(_Vector([value_189], 1))
                                    local_t2p_l722_eadf510c11_190 = _roots.bind(_Cell(value_190))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_192 = _roots.keep(local_t2p_l722_eadf510c11_190)
                                value_193 = value_192
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_175, value_177, value_179, value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = value_195
                        local_t2p_l723_b1605f31d7_196 = value_196
                        _roots.scopes[-1].append(local_t2p_l723_b1605f31d7_196)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_198 = local_t2p_l723_b1605f31d7_196
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = "join"
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_199, value_202)
                        _stmt_stack[-1].append(value_203)
                        local_t2p_l724_f6c3da6884_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l724_f6c3da6884_203)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l723_b1605f31d7_196
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l724_f6c3da6884_203
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_206, value_208)
                        _stmt_stack[-1].append(value_209)
                        local_t2p_l725_4c74794d5e_209 = value_209
                        _roots.scopes[-1].append(local_t2p_l725_4c74794d5e_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_211 = local_t2p_l725_4c74794d5e_209
                    value_212 = _Cell(value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = local_t2p_l723_b1605f31d7_196
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = local_t2p_l724_f6c3da6884_203
                    value_216 = _Cell(value_215)
                    _stmt_stack[-1].append(value_216)
                    with _roots.heap.scope_context:
                        try:
                            value_217 = "; "
                            value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                            value_219 = _Cell(value_218)
                            value_220 = _Vector([value_219], 1)
                            local_t2p_l726_e7c44aaf9c_220 = _roots.bind(_Cell(value_220))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_222 = _roots.keep(local_t2p_l726_e7c44aaf9c_220)
                        value_223 = value_222
                    value_224 = _Cell(value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_212, value_214, value_216, value_224)
                    _stmt_stack[-1].append(value_225)
                    value_226 = value_225
                raise _Return(value_226)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_227)
                raise _Return(value_227)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb = False
def fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb(state, local_t2p_l791_77a3dcc44d_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb = True
    with state._heap.frame(state, (local_t2p_l791_77a3dcc44d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l791_77a3dcc44d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_b12bfbd560 = False
def fn_boot_1_script_src_mjs_t2p_async_22277_22_b12bfbd560(state, local_t2p_l794_27b0d47a26_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22277_22_b12bfbd560"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_b12bfbd560, unit_72981a21d3ff, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_b12bfbd560:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_b12bfbd560 = True
    with state._heap.frame(state, (local_t2p_l794_27b0d47a26_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l794_27b0d47a26_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l794_27b0d47a26_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_22277_22_aa630a0188(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_22277_22_aa630a0188, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_22277_22_aa630a0188), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l794_27b0d47a26_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_764_846b0cf054 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_764_846b0cf054(state, local_t2p_l1027_13f322c0dc_0, local_t2p_l1028_479a90378c_1, local_t2p_l1029_2426763fb3_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_764_846b0cf054"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_764_846b0cf054, unit_2a1fc5025fbf, unit_51fda80c043a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_764_846b0cf054:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_764_846b0cf054 = True
    with state._heap.frame(state, (local_t2p_l1027_13f322c0dc_0, local_t2p_l1028_479a90378c_1, local_t2p_l1029_2426763fb3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1029_2426763fb3_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1029_2426763fb3_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("place_7523")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "main"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1029_2426763fb3_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1027_13f322c0dc_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1028_479a90378c_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1):
                    def invoke(argument2):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_7410_763_ab5b3d901e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        return value_25(value_27, value_29)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_7410_763_ab5b3d901e, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_7410_763_ab5b3d901e), (state, capture0, capture1,))
                value_30 = _roots.keep(value_25(value_22, value_24))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_31)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c = False
def fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c(state, local_t2p_l1053_2918442e62_0, local_t2p_l1054_6d22659b4b_1, local_t2p_l1055_c754651b30_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c = True
    with state._heap.frame(state, (local_t2p_l1053_2918442e62_0, local_t2p_l1054_6d22659b4b_1, local_t2p_l1055_c754651b30_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1055_c754651b30_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1055_c754651b30_2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("places")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1056_07a6cac437_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1056_07a6cac437_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1056_07a6cac437_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "get"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1057_38a370793d_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1057_38a370793d_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1056_07a6cac437_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1057_38a370793d_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1058_45c2ad1b1e_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1058_45c2ad1b1e_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1058_45c2ad1b1e_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1056_07a6cac437_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1057_38a370793d_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1055_c754651b30_2.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("id_7511")
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l1059_28710943fe_37 = _roots.bind(_Cell(value_37))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l1059_28710943fe_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_27, value_29, value_31, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l1055_c754651b30_2.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l1053_2918442e62_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l1054_6d22659b4b_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1):
                    def invoke(argument2):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7410_752_7146c6c649(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture1.get()
                        value_56 = _Cell(value_55)
                        return value_52(value_54, value_56)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7410_752_7146c6c649, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7410_752_7146c6c649), (state, capture0, capture1,))
                value_57 = _roots.keep(value_52(value_49, value_51))
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_58)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7896_790_dc9a214bf6 = False
def fn_boot_1_script_src_mjs_t2p_async_7896_790_dc9a214bf6(state, local_t2p_l1150_5c304d2740_0, local_t2p_l1151_df4acaaa09_1, local_t2p_l1152_98e9b8f484_2, local_t2p_l1153_6cd3bb7472_3) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7896_790_dc9a214bf6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7896_790_dc9a214bf6, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7896_790_dc9a214bf6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7896_790_dc9a214bf6 = True
    with state._heap.frame(state, (local_t2p_l1150_5c304d2740_0, local_t2p_l1151_df4acaaa09_1, local_t2p_l1152_98e9b8f484_2, local_t2p_l1153_6cd3bb7472_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1153_6cd3bb7472_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1150_5c304d2740_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1151_df4acaaa09_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1152_98e9b8f484_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7896_791_e52ddf9d0f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7896_791_e52ddf9d0f, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_7896_791_e52ddf9d0f), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229 = False
def fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229(state, local_t2p_l1362_19ec6714a5_0, local_t2p_l1363_a1cdd80621_1, local_t2p_l1364_02d590daf2_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229 = True
    with state._heap.frame(state, (local_t2p_l1362_19ec6714a5_0, local_t2p_l1363_a1cdd80621_1, local_t2p_l1364_02d590daf2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1364_02d590daf2_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("options_8495")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1364_02d590daf2_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1364_02d590daf2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1362_19ec6714a5_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1363_a1cdd80621_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_8488_850_384984dd40(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_8488_850_384984dd40, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_8488_850_384984dd40), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30 = False
def fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30(state, local_t2p_l1500_256fbf4309_0, local_t2p_l1501_29f929da22_1, local_t2p_l1502_4282b984c5_2, local_t2p_l1503_c15165fe78_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30 = True
    with state._heap.frame(state, (local_t2p_l1500_256fbf4309_0, local_t2p_l1501_29f929da22_1, local_t2p_l1502_4282b984c5_2, local_t2p_l1503_c15165fe78_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1502_4282b984c5_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1503_c15165fe78_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1504_5bcf5dec1c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1504_5bcf5dec1c_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1504_5bcf5dec1c_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l1500_256fbf4309_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1501_29f929da22_1.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            def value_19(capture0, capture1):
                                def invoke(argument2):
                                    return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_8859_886_74d85a5917(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_20 = capture0.get()
                                    value_21 = _Cell(value_20)
                                    value_22 = capture1.get()
                                    value_23 = _Cell(value_22)
                                    return value_19(value_21, value_23)
                                return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_8859_886_74d85a5917, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_8859_886_74d85a5917), (state, capture0, capture1,))
                            value_24 = _roots.keep(value_19(value_16, value_18))
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_14, value_25)
                            _stmt_stack[-1].append(value_26)
                            raise _Return(value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1505_d5ef840ef8_26 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l1504_5bcf5dec1c_9
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l1505_d5ef840ef8_26.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_29, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l1504_5bcf5dec1c_9
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    raise _Return(value_35)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_9877____5af34c4ecf = False
def fn_boot_1_script_src_mjs_t2p_call_9877____5af34c4ecf(state, local_t2p_l1616_53e1bde191_0, local_t2p_l1617_f1611a09e7_1, local_t2p_l1618_0b7ee226e5_2, local_t2p_l1619_815cffc3c1_3, local_t2p_l1620_77574b5ffb_4, local_t2p_l1621_5eca5aa561_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_9877____5af34c4ecf"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_9877____5af34c4ecf, unit_4d89f1d7a209, unit_8312887ac02f
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_9877____5af34c4ecf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        _linked_fn_boot_1_script_src_mjs_t2p_call_9877____5af34c4ecf = True
    with state._heap.frame(state, (local_t2p_l1616_53e1bde191_0, local_t2p_l1617_f1611a09e7_1, local_t2p_l1618_0b7ee226e5_2, local_t2p_l1619_815cffc3c1_3, local_t2p_l1620_77574b5ffb_4, local_t2p_l1621_5eca5aa561_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1616_53e1bde191_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1617_f1611a09e7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1618_0b7ee226e5_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1619_815cffc3c1_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1620_77574b5ffb_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1621_5eca5aa561_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_method_9877____10d509498d(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_boot_1_script_src_mjs_t2p_method_14164___bdf0246111 = False
def fn_boot_1_script_src_mjs_t2p_method_14164___bdf0246111(state, local_t2p_l2191_fdd3f9dae6_0, local_t2p_l2192_5d1ef80db9_1, local_t2p_l2193_ac1846a32d_2, local_t2p_l2194_af407fae4f_3, local_t2p_l2195_c3c4fc91dd_4, local_t2p_l2196_3c6419624f_5, local_t2p_l2197_874d0bf6f4_6, local_t2p_l2198_0cc618c779_7, local_t2p_l2199_cf8cf7ed6a_8, local_t2p_l2200_6ccf5f0f22_9, local_t2p_l2201_f1a41e2beb_10, local_t2p_l2202_b1dbdc3107_11, local_t2p_l2203_03124d8564_12):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_14164___bdf0246111"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_14164___bdf0246111, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_14164___bdf0246111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_method_14164___bdf0246111 = True
    with state._heap.frame(state, (local_t2p_l2191_fdd3f9dae6_0, local_t2p_l2192_5d1ef80db9_1, local_t2p_l2193_ac1846a32d_2, local_t2p_l2194_af407fae4f_3, local_t2p_l2195_c3c4fc91dd_4, local_t2p_l2196_3c6419624f_5, local_t2p_l2197_874d0bf6f4_6, local_t2p_l2198_0cc618c779_7, local_t2p_l2199_cf8cf7ed6a_8, local_t2p_l2200_6ccf5f0f22_9, local_t2p_l2201_f1a41e2beb_10, local_t2p_l2202_b1dbdc3107_11, local_t2p_l2203_03124d8564_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2203_03124d8564_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("release")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("change")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_18, value_19)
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
            try:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_14843____e8fcb1765b = False
def fn_boot_1_script_src_mjs_t2p_fn_14843____e8fcb1765b(state, local_t2p_l2266_ea174b0837_0, local_t2p_l2267_4ea27f0f15_1, local_t2p_l2268_b089d2ef09_2, local_t2p_l2269_a01c996eda_3, local_t2p_l2270_5d98dda04f_4, local_t2p_l2271_6e7c434a92_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_14843____e8fcb1765b"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_14843____e8fcb1765b, unit_2f7e39581062, unit_978244ecfe9e
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_14843____e8fcb1765b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_boot_1_script_src_mjs_t2p_fn_14843____e8fcb1765b = True
    with state._heap.frame(state, (local_t2p_l2266_ea174b0837_0, local_t2p_l2267_4ea27f0f15_1, local_t2p_l2268_b089d2ef09_2, local_t2p_l2269_a01c996eda_3, local_t2p_l2270_5d98dda04f_4, local_t2p_l2271_6e7c434a92_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("()=>{synced.release(activation)}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2266_ea174b0837_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2267_4ea27f0f15_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2268_b089d2ef09_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_14847____2a2a624372(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        return value_18(value_20, value_22, value_24)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_14847____2a2a624372, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_14847____2a2a624372), (state, capture0, capture1, capture2,))
                value_25 = _roots.keep(value_18(value_13, value_15, value_17))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_7, value_8, value_9, value_10, value_11, value_26)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_15151____c0987a4e4d = False
def fn_boot_1_script_src_mjs_t2p_fn_15151____c0987a4e4d(state, local_t2p_l2331_76127f7e43_0, local_t2p_l2332_e339670bfa_1, local_t2p_l2333_92c1e304d8_2, local_t2p_l2334_7c5c646add_3, local_t2p_l2335_208d976d6f_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_15151____c0987a4e4d"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_15151____c0987a4e4d, unit_72981a21d3ff, unit_978244ecfe9e
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_15151____c0987a4e4d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_boot_1_script_src_mjs_t2p_fn_15151____c0987a4e4d = True
    with state._heap.frame(state, (local_t2p_l2331_76127f7e43_0, local_t2p_l2332_e339670bfa_1, local_t2p_l2333_92c1e304d8_2, local_t2p_l2334_7c5c646add_3, local_t2p_l2335_208d976d6f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("()=>{this.stopped=true;this.generation++;return this.queue}")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2331_76127f7e43_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2332_e339670bfa_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                        value_20 = _Cell(value_19)
                        return value_15(value_17, value_20)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6), (state, capture0, capture1,))
                value_21 = _roots.keep(value_15(value_12, value_14))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_6, value_7, value_8, value_9, value_10, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990 = False
def fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990(state, local_t2p_l2450_94a4688321_0, local_t2p_l2451_e67bed8ef2_1, local_t2p_l2452_101c308f0b_2, local_t2p_l2453_b3eef3dbe4_3, local_t2p_l2454_9eb3b13c12_4, local_t2p_l2455_fb9c441385_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990, unit_06e791b0c2d8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990 = True
    with state._heap.frame(state, (local_t2p_l2450_94a4688321_0, local_t2p_l2451_e67bed8ef2_1, local_t2p_l2452_101c308f0b_2, local_t2p_l2453_b3eef3dbe4_3, local_t2p_l2454_9eb3b13c12_4, local_t2p_l2455_fb9c441385_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2455_fb9c441385_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2455_fb9c441385_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2450_94a4688321_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2451_e67bed8ef2_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2452_101c308f0b_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2453_b3eef3dbe4_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2454_9eb3b13c12_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_15275_15_ae7e46d58e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture3.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture4.get()
                        value_36 = _Cell(value_35)
                        return value_23(value_26, value_28, value_31, value_34, value_36)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_15275_15_ae7e46d58e, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_15275_15_ae7e46d58e), (state, capture0, capture1, capture2, capture3, capture4,))
                value_37 = _roots.keep(value_23(value_14, value_16, value_18, value_20, value_22))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_8, value_12, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_a59c356b00 = False
def fn_boot_1_script_src_mjs_t2p_async_15275_15_a59c356b00(state, local_t2p_l2456_4cc45a7726_0, local_t2p_l2457_9f6f6f6ea3_1, local_t2p_l2458_3038aeeae7_2, local_t2p_l2459_fbdadc2596_3, local_t2p_l2460_906edaa89e_4, local_t2p_l2461_abb745b547_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15275_15_a59c356b00"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_a59c356b00, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_a59c356b00:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_a59c356b00 = True
    with state._heap.frame(state, (local_t2p_l2456_4cc45a7726_0, local_t2p_l2457_9f6f6f6ea3_1, local_t2p_l2458_3038aeeae7_2, local_t2p_l2459_fbdadc2596_3, local_t2p_l2460_906edaa89e_4, local_t2p_l2461_abb745b547_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2461_abb745b547_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l2458_3038aeeae7_2.get()
                        local_t2p_l2462_b2c53a0912_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2462_b2c53a0912_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2462_b2c53a0912_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "await"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2463_2848b3f9ca_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2463_2848b3f9ca_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2462_b2c53a0912_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2463_2848b3f9ca_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2464_84c289acfe_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2464_84c289acfe_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2464_84c289acfe_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2462_b2c53a0912_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2463_2848b3f9ca_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = _Vector([], 0)
                            local_t2p_l2465_780bb27ad6_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l2465_780bb27ad6_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_25, value_27, value_29, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l2461_abb745b547_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l2456_4cc45a7726_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l2457_9f6f6f6ea3_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l2458_3038aeeae7_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l2459_fbdadc2596_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2460_906edaa89e_4.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture1.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture2.get()
                        value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                        value_59 = _Cell(value_58)
                        value_60 = capture3.get()
                        value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                        value_62 = _Cell(value_61)
                        value_63 = capture4.get()
                        value_64 = _Cell(value_63)
                        return value_51(value_54, value_56, value_59, value_62, value_64)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_15275_15_7054c4a990), (state, capture0, capture1, capture2, capture3, capture4,))
                value_65 = _roots.keep(value_51(value_42, value_44, value_46, value_48, value_50))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_66)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7 = False
def fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7(state, local_t2p_l2512_7a89aa214d_0, local_t2p_l2513_fb6ed2aafc_1, local_t2p_l2514_d404c8bb22_2, local_t2p_l2515_c880718888_3, local_t2p_l2516_1a41a36510_4, local_t2p_l2517_e2a291c2ea_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7, unit_06e791b0c2d8, unit_a28d0c353178, unit_a3f5c78ce292, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7 = True
    with state._heap.frame(state, (local_t2p_l2512_7a89aa214d_0, local_t2p_l2513_fb6ed2aafc_1, local_t2p_l2514_d404c8bb22_2, local_t2p_l2515_c880718888_3, local_t2p_l2516_1a41a36510_4, local_t2p_l2517_e2a291c2ea_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2517_e2a291c2ea_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2517_e2a291c2ea_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2512_7a89aa214d_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2513_fb6ed2aafc_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l2514_d404c8bb22_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2515_c880718888_3.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2516_1a41a36510_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        def value_24(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_15275_15_e5dbb4321a(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_25 = capture0.get()
                                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                                value_27 = _Cell(value_26)
                                value_28 = capture1.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture2.get()
                                value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                                value_32 = _Cell(value_31)
                                value_33 = capture3.get()
                                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                                value_35 = _Cell(value_34)
                                value_36 = capture4.get()
                                value_37 = _Cell(value_36)
                                return value_24(value_27, value_29, value_32, value_35, value_37)
                            return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_15275_15_e5dbb4321a, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_15275_15_e5dbb4321a), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_38 = _roots.keep(value_24(value_15, value_17, value_19, value_21, value_23))
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l2517_e2a291c2ea_5.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l2512_7a89aa214d_0.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l2513_fb6ed2aafc_1.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l2514_d404c8bb22_2.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l2515_c880718888_3.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l2516_1a41a36510_4.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_15275_15_ae7e46d58e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                                value_56 = _Cell(value_55)
                                value_57 = capture1.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture2.get()
                                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                value_61 = _Cell(value_60)
                                value_62 = capture3.get()
                                value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                                value_64 = _Cell(value_63)
                                value_65 = capture4.get()
                                value_66 = _Cell(value_65)
                                return value_53(value_56, value_58, value_61, value_64, value_66)
                            return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_15275_15_ae7e46d58e, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_15275_15_ae7e46d58e), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_67 = _roots.keep(value_53(value_44, value_46, value_48, value_50, value_52))
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_68)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_b0de26fb5d = False
def fn_boot_1_script_src_mjs_t2p_async_15298_15_b0de26fb5d(state, local_t2p_l2548_f7114f6555_0, local_t2p_l2549_8e839331d5_1, local_t2p_l2550_631005aba6_2, local_t2p_l2551_8c75d7a2aa_3) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15298_15_b0de26fb5d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_b0de26fb5d, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_b0de26fb5d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_b0de26fb5d = True
    with state._heap.frame(state, (local_t2p_l2548_f7114f6555_0, local_t2p_l2549_8e839331d5_1, local_t2p_l2550_631005aba6_2, local_t2p_l2551_8c75d7a2aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2551_8c75d7a2aa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2551_8c75d7a2aa_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2548_f7114f6555_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2549_8e839331d5_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2550_631005aba6_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_15298_15_2c48bca616(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_17(value_20, value_23, value_25)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_15298_15_2c48bca616, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_15298_15_2c48bca616), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_17(value_12, value_14, value_16))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_10, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_16083____a4b9612c56 = False
def fn_boot_1_script_src_mjs_t2p_fn_16083____a4b9612c56(state, local_t2p_l2686_8b4b91ee4f_0, local_t2p_l2687_833913b5b0_1, local_t2p_l2688_9dd6769180_2, local_t2p_l2689_4888c41ba6_3, local_t2p_l2690_7126d51fa9_4, local_t2p_l2691_ee8c6adba1_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_16083____a4b9612c56"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_16083____a4b9612c56, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_16083____a4b9612c56:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_fn_16083____a4b9612c56 = True
    with state._heap.frame(state, (local_t2p_l2686_8b4b91ee4f_0, local_t2p_l2687_833913b5b0_1, local_t2p_l2688_9dd6769180_2, local_t2p_l2689_4888c41ba6_3, local_t2p_l2690_7126d51fa9_4, local_t2p_l2691_ee8c6adba1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l2687_833913b5b0_1.get()
                        local_t2p_l2692_e1e290e3f5_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2692_e1e290e3f5_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l2692_e1e290e3f5_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "reconcile"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l2693_d067ca8720_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l2693_d067ca8720_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l2692_e1e290e3f5_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l2693_d067ca8720_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l2694_94d6806fe5_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l2694_94d6806fe5_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l2694_94d6806fe5_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l2692_e1e290e3f5_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2693_d067ca8720_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l2688_9dd6769180_2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_31], 1))
                            local_t2p_l2695_12184df097_32 = _roots.bind(_Cell(value_32))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l2695_12184df097_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_23, value_25, value_27, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b = False
def fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b(state, local_t2p_l2888_dbea72fed7_0, local_t2p_l2889_9fbe72d862_1, local_t2p_l2890_a92042bd63_2, local_t2p_l2891_dcab88f2e5_3, local_t2p_l2892_29ce2b5977_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b, unit_4546ae49b926, unit_8312887ac02f, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b = True
    with state._heap.frame(state, (local_t2p_l2888_dbea72fed7_0, local_t2p_l2889_9fbe72d862_1, local_t2p_l2890_a92042bd63_2, local_t2p_l2891_dcab88f2e5_3, local_t2p_l2892_29ce2b5977_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2892_29ce2b5977_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2892_29ce2b5977_4.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2890_a92042bd63_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2891_dcab88f2e5_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_16394_16_9f69a1743e(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture1.get()
                                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                                value_27 = _Cell(value_26)
                                value_28 = capture2.get()
                                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                                value_30 = _Cell(value_29)
                                value_31 = capture3.get()
                                value_32 = _Cell(value_31)
                                return value_21(value_24, value_27, value_30, value_32)
                            return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_16394_16_9f69a1743e, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_16394_16_9f69a1743e), (state, capture0, capture1, capture2, capture3,))
                        value_33 = _roots.keep(value_21(value_14, value_16, value_18, value_20))
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l2892_29ce2b5977_4.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l2890_a92042bd63_2.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l2891_dcab88f2e5_3.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        def value_46(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_47 = capture0.get()
                                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                                value_49 = _Cell(value_48)
                                value_50 = capture1.get()
                                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                                value_52 = _Cell(value_51)
                                value_53 = capture2.get()
                                value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                                value_55 = _Cell(value_54)
                                value_56 = capture3.get()
                                value_57 = _Cell(value_56)
                                return value_46(value_49, value_52, value_55, value_57)
                            return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b), (state, capture0, capture1, capture2, capture3,))
                        value_58 = _roots.keep(value_46(value_39, value_41, value_43, value_45))
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_59)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_16444____69c759b108 = False
def fn_boot_1_script_src_mjs_t2p_fn_16444____69c759b108(state, local_t2p_l2980_0caf4e797e_0, local_t2p_l2981_b24843ea65_1, local_t2p_l2982_bd5ce9c8b0_2, local_t2p_l2983_3faeab1e86_3, local_t2p_l2984_cbe4bb373e_4, local_t2p_l2985_684f23c99a_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_16444____69c759b108"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_16444____69c759b108, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_16444____69c759b108:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_fn_16444____69c759b108 = True
    with state._heap.frame(state, (local_t2p_l2980_0caf4e797e_0, local_t2p_l2981_b24843ea65_1, local_t2p_l2982_bd5ce9c8b0_2, local_t2p_l2983_3faeab1e86_3, local_t2p_l2984_cbe4bb373e_4, local_t2p_l2985_684f23c99a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2985_684f23c99a_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("id")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2981_b24843ea65_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_11, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_boot_1_script_src_mjs_t2p_method_17241___87f8c211a1 = False
def fn_boot_1_script_src_mjs_t2p_method_17241___87f8c211a1(state, local_t2p_l3179_b8e978b532_0, local_t2p_l3180_387094f3e4_1, local_t2p_l3181_7b1289f2a0_2, local_t2p_l3182_aa5aa39658_3, local_t2p_l3183_acf21de5dd_4, local_t2p_l3184_c8889b45c8_5, local_t2p_l3185_a63379f993_6, local_t2p_l3186_8ceb180a2d_7, local_t2p_l3187_dca8c4f939_8, local_t2p_l3188_4fe2df96cb_9, local_t2p_l3189_a2b5e28346_10, local_t2p_l3190_f6a9bad66b_11, local_t2p_l3191_8c5e46d609_12, local_t2p_l3192_06a636a8fc_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_17241___87f8c211a1"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_17241___87f8c211a1, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_17241___87f8c211a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_method_17241___87f8c211a1 = True
    with state._heap.frame(state, (local_t2p_l3179_b8e978b532_0, local_t2p_l3180_387094f3e4_1, local_t2p_l3181_7b1289f2a0_2, local_t2p_l3182_aa5aa39658_3, local_t2p_l3183_acf21de5dd_4, local_t2p_l3184_c8889b45c8_5, local_t2p_l3185_a63379f993_6, local_t2p_l3186_8ceb180a2d_7, local_t2p_l3187_dca8c4f939_8, local_t2p_l3188_4fe2df96cb_9, local_t2p_l3189_a2b5e28346_10, local_t2p_l3190_f6a9bad66b_11, local_t2p_l3191_8c5e46d609_12, local_t2p_l3192_06a636a8fc_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_15 = local_t2p_l3191_8c5e46d609_12.get()
                        local_t2p_l3193_041b641ba6_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l3193_041b641ba6_15)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_17 = "snapshot"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        local_t2p_l3194_6a413ece88_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3194_6a413ece88_18)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_20 = local_t2p_l3192_06a636a8fc_13.get()
                            local_t2p_l3195_833c4616c9_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l3195_833c4616c9_20)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l3193_041b641ba6_15
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l3194_6a413ece88_18
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l3195_833c4616c9_20
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_23, value_25, value_27, value_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = local_t2p_l3195_833c4616c9_20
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
                value_33 = local_t2p_l3183_acf21de5dd_4.get()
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
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l3191_8c5e46d609_12.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("listeners")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = "synchronization"
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _roots.keep(_Vector([value_43, value_46], 2))
                        local_t2p_l3196_207b7dbd25_47 = _roots.bind(_Cell(value_47))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l3196_207b7dbd25_47)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("notifySubscribers")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_36, value_38, value_51, value_52, value_53)
                _stmt_stack[-1].append(value_54)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_55)
                return value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_17506____99818107fe = False
def fn_boot_1_script_src_mjs_t2p_call_17506____99818107fe(state, local_t2p_l3226_5037ae6c20_0, local_t2p_l3227_038c017f9f_1, local_t2p_l3228_178f1589fd_2, local_t2p_l3229_37f4c55120_3, local_t2p_l3230_face99d4a9_4, local_t2p_l3231_c7aa039632_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_17506____99818107fe"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_17506____99818107fe, unit_4d89f1d7a209, unit_72981a21d3ff
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_17506____99818107fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        _linked_fn_boot_1_script_src_mjs_t2p_call_17506____99818107fe = True
    with state._heap.frame(state, (local_t2p_l3226_5037ae6c20_0, local_t2p_l3227_038c017f9f_1, local_t2p_l3228_178f1589fd_2, local_t2p_l3229_37f4c55120_3, local_t2p_l3230_face99d4a9_4, local_t2p_l3231_c7aa039632_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3226_5037ae6c20_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3227_038c017f9f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3231_c7aa039632_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3228_178f1589fd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3229_37f4c55120_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3231_c7aa039632_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_fn_17506____8f7c8b78ad(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_2170fe8ff5 = False
def fn_boot_1_script_src_mjs_t2p_async_17843_18_2170fe8ff5(state, local_t2p_l3726_9d3c5b6680_0, local_t2p_l3727_18fc6cadb8_1, local_t2p_l3728_b228c706fa_2, local_t2p_l3729_b204ce5382_3, local_t2p_l3730_b871854fc9_4, local_t2p_l3731_011b67aad9_5, local_t2p_l3732_29d3ada82f_6, local_t2p_l3733_df4760552a_7, local_t2p_l3734_8602a8aa4c_8, local_t2p_l3735_bda9da213f_9, local_t2p_l3736_a08342eca0_10, local_t2p_l3737_8aea0ca378_11, local_t2p_l3738_09766c7fee_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_18_2170fe8ff5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_2170fe8ff5, unit_757fa30fdc3a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_2170fe8ff5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_2170fe8ff5 = True
    with state._heap.frame(state, (local_t2p_l3726_9d3c5b6680_0, local_t2p_l3727_18fc6cadb8_1, local_t2p_l3728_b228c706fa_2, local_t2p_l3729_b204ce5382_3, local_t2p_l3730_b871854fc9_4, local_t2p_l3731_011b67aad9_5, local_t2p_l3732_29d3ada82f_6, local_t2p_l3733_df4760552a_7, local_t2p_l3734_8602a8aa4c_8, local_t2p_l3735_bda9da213f_9, local_t2p_l3736_a08342eca0_10, local_t2p_l3737_8aea0ca378_11, local_t2p_l3738_09766c7fee_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3738_09766c7fee_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3738_09766c7fee_12.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("entry_17851")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l3739_5e1d4d5410_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3739_5e1d4d5410_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3739_5e1d4d5410_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "refresh"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l3740_b6cded8b66_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l3740_b6cded8b66_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l3739_5e1d4d5410_19
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l3740_b6cded8b66_26
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l3741_df67fc8892_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l3741_df67fc8892_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l3741_df67fc8892_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l3739_5e1d4d5410_19
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l3740_b6cded8b66_26
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        try:
                            value_40 = _Vector([], 0)
                            local_t2p_l3742_3b1f60c196_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l3742_3b1f60c196_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_35, value_37, value_39, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l3738_09766c7fee_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l3726_9d3c5b6680_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l3727_18fc6cadb8_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l3728_b228c706fa_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l3729_b204ce5382_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l3730_b871854fc9_4.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l3731_011b67aad9_5.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l3732_29d3ada82f_6.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l3733_df4760552a_7.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l3734_8602a8aa4c_8.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3735_bda9da213f_9.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3736_a08342eca0_10.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l3737_8aea0ca378_11.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17843_18_50915d8c2c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture1.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture2.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture3.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture4.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture5.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture6.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture7.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture8.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture9.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture10.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture11.get()
                        value_99 = _Cell(value_98)
                        return value_75(value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17843_18_50915d8c2c, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17843_18_50915d8c2c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_100 = _roots.keep(value_75(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_101)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6 = False
def fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6(state, local_t2p_l3769_6b22329368_0, local_t2p_l3770_548f13b218_1, local_t2p_l3771_11c297e8ba_2, local_t2p_l3772_b90f084d91_3, local_t2p_l3773_fc636313f6_4, local_t2p_l3774_ac82cef098_5, local_t2p_l3775_909d47695d_6, local_t2p_l3776_49ac1997a0_7, local_t2p_l3777_250be2a6d6_8, local_t2p_l3778_e8c49bfea9_9, local_t2p_l3779_0a050c21c5_10, local_t2p_l3780_3fe2713f17_11, local_t2p_l3781_56a85caff1_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6, unit_58ae29564c0d, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6 = True
    with state._heap.frame(state, (local_t2p_l3769_6b22329368_0, local_t2p_l3770_548f13b218_1, local_t2p_l3771_11c297e8ba_2, local_t2p_l3772_b90f084d91_3, local_t2p_l3773_fc636313f6_4, local_t2p_l3774_ac82cef098_5, local_t2p_l3775_909d47695d_6, local_t2p_l3776_49ac1997a0_7, local_t2p_l3777_250be2a6d6_8, local_t2p_l3778_e8c49bfea9_9, local_t2p_l3779_0a050c21c5_10, local_t2p_l3780_3fe2713f17_11, local_t2p_l3781_56a85caff1_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3781_56a85caff1_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3781_56a85caff1_12.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3782_bfb2a0bdec_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3782_bfb2a0bdec_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l3782_bfb2a0bdec_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "current"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l3783_426498d3d6_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l3783_426498d3d6_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3782_bfb2a0bdec_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3783_426498d3d6_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l3784_56de542c2e_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l3784_56de542c2e_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l3784_56de542c2e_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l3782_bfb2a0bdec_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l3783_426498d3d6_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l3781_56a85caff1_12.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("generation_17864")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l3785_abce7e9b55_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l3785_abce7e9b55_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_34, value_36, value_38, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_51)
                value_53 = not (value_52)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l3781_56a85caff1_12.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l3769_6b22329368_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l3770_548f13b218_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l3771_11c297e8ba_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l3772_b90f084d91_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l3773_fc636313f6_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l3774_ac82cef098_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l3775_909d47695d_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l3776_49ac1997a0_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l3777_250be2a6d6_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l3778_e8c49bfea9_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l3779_0a050c21c5_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l3780_3fe2713f17_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_17843_18_2bdb84d666(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture1.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture2.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture3.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture4.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture5.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture6.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture7.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture8.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture9.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture10.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture11.get()
                        value_108 = _Cell(value_107)
                        return value_84(value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_17843_18_2bdb84d666, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_17843_18_2bdb84d666), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_109 = _roots.keep(value_84(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83))
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_110)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe(state, local_t2p_l4241_2567d66000_0, local_t2p_l4242_5408507277_1, local_t2p_l4243_216da8f98f_2, local_t2p_l4244_6b8076311e_3, local_t2p_l4245_34010e6767_4, local_t2p_l4246_c3654b9083_5, local_t2p_l4247_bf538428bc_6, local_t2p_l4248_fcc08e2e7b_7, local_t2p_l4249_aa9f1090b6_8, local_t2p_l4250_44b32217f4_9, local_t2p_l4251_6a86f525d6_10, local_t2p_l4252_fea0afc20e_11, local_t2p_l4253_b76cbf9ac1_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe = True
    with state._heap.frame(state, (local_t2p_l4241_2567d66000_0, local_t2p_l4242_5408507277_1, local_t2p_l4243_216da8f98f_2, local_t2p_l4244_6b8076311e_3, local_t2p_l4245_34010e6767_4, local_t2p_l4246_c3654b9083_5, local_t2p_l4247_bf538428bc_6, local_t2p_l4248_fcc08e2e7b_7, local_t2p_l4249_aa9f1090b6_8, local_t2p_l4250_44b32217f4_9, local_t2p_l4251_6a86f525d6_10, local_t2p_l4252_fea0afc20e_11, local_t2p_l4253_b76cbf9ac1_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4253_b76cbf9ac1_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4241_2567d66000_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4242_5408507277_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4243_216da8f98f_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4244_6b8076311e_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4245_34010e6767_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4246_c3654b9083_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4247_bf538428bc_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4248_fcc08e2e7b_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4249_aa9f1090b6_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4250_44b32217f4_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4251_6a86f525d6_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4252_fea0afc20e_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_19_183e2f8fe5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture3.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture4.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture5.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture6.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture7.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture8.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture9.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture10.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture11.get()
                        value_64 = _Cell(value_63)
                        return value_40(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_19_183e2f8fe5, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_19_183e2f8fe5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_65 = _roots.keep(value_40(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(1.0)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_15, value_66, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03(state, local_t2p_l4312_a46070ef31_0, local_t2p_l4313_6f09dfef19_1, local_t2p_l4314_d9cd71c613_2, local_t2p_l4315_95ac4f011e_3, local_t2p_l4316_7ef57c711d_4, local_t2p_l4317_66468745b5_5, local_t2p_l4318_9d92ce6339_6, local_t2p_l4319_cc14708586_7, local_t2p_l4320_69d8ca7aeb_8, local_t2p_l4321_d87744cfc1_9, local_t2p_l4322_3f0f56b7c1_10, local_t2p_l4323_656f5dfdcb_11, local_t2p_l4324_a48a89fd0f_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03 = True
    with state._heap.frame(state, (local_t2p_l4312_a46070ef31_0, local_t2p_l4313_6f09dfef19_1, local_t2p_l4314_d9cd71c613_2, local_t2p_l4315_95ac4f011e_3, local_t2p_l4316_7ef57c711d_4, local_t2p_l4317_66468745b5_5, local_t2p_l4318_9d92ce6339_6, local_t2p_l4319_cc14708586_7, local_t2p_l4320_69d8ca7aeb_8, local_t2p_l4321_d87744cfc1_9, local_t2p_l4322_3f0f56b7c1_10, local_t2p_l4323_656f5dfdcb_11, local_t2p_l4324_a48a89fd0f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l4324_a48a89fd0f_12.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("failures_18594")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l4325_b5aa6e0875_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4325_b5aa6e0875_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l4325_b5aa6e0875_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "push"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4326_532073a9bf_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4326_532073a9bf_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l4325_b5aa6e0875_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l4326_532073a9bf_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l4327_60778b0a06_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l4327_60778b0a06_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l4327_60778b0a06_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l4325_b5aa6e0875_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l4326_532073a9bf_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l4328_fa8c40996a_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l4328_fa8c40996a_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l4328_fa8c40996a_38
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("id")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l4324_a48a89fd0f_12.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("id_19652")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_41, value_42, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l4328_fa8c40996a_38
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("message")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = "client-modules: "
                                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l4324_a48a89fd0f_12.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("id_19652")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_56, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTemplateText_159528____569feba556(state, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = " is waiting for activation"
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_61, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_54, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_50, value_51, value_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_70 = local_t2p_l4328_fa8c40996a_38
                                value_71 = value_70
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_72], 1))
                            local_t2p_l4329_4d69d6f241_73 = _roots.bind(_Cell(value_73))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l4329_4d69d6f241_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_33, value_35, value_37, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l4324_a48a89fd0f_12.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l4312_a46070ef31_0.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l4313_6f09dfef19_1.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l4314_d9cd71c613_2.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l4315_95ac4f011e_3.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l4316_7ef57c711d_4.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l4317_66468745b5_5.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l4318_9d92ce6339_6.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l4319_cc14708586_7.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l4320_69d8ca7aeb_8.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l4321_d87744cfc1_9.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l4322_3f0f56b7c1_10.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l4323_656f5dfdcb_11.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                def value_106(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_107 = capture0.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture1.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture2.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture3.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture4.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture5.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture6.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture7.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture8.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture9.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture10.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture11.get()
                        value_130 = _Cell(value_129)
                        return value_106(value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_18357_19_111ab1b5fe), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_131 = _roots.keep(value_106(value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105))
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_81, value_132)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_50347622a7 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_50347622a7(state, local_t2p_l4664_c8d5facbe6_0, local_t2p_l4665_317fbb2f6e_1, local_t2p_l4666_6836ffe01e_2, local_t2p_l4667_5998f2e3bb_3, local_t2p_l4668_5202ee960e_4, local_t2p_l4669_b64005cd76_5, local_t2p_l4670_2cc61d2c6c_6, local_t2p_l4671_263e64a001_7, local_t2p_l4672_9ac4ba9167_8, local_t2p_l4673_a9ada30453_9, local_t2p_l4674_9ad80b9af6_10, local_t2p_l4675_ee4fcb6022_11, local_t2p_l4676_4ee38c36f6_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_50347622a7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_50347622a7, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_50347622a7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_50347622a7 = True
    with state._heap.frame(state, (local_t2p_l4664_c8d5facbe6_0, local_t2p_l4665_317fbb2f6e_1, local_t2p_l4666_6836ffe01e_2, local_t2p_l4667_5998f2e3bb_3, local_t2p_l4668_5202ee960e_4, local_t2p_l4669_b64005cd76_5, local_t2p_l4670_2cc61d2c6c_6, local_t2p_l4671_263e64a001_7, local_t2p_l4672_9ac4ba9167_8, local_t2p_l4673_a9ada30453_9, local_t2p_l4674_9ad80b9af6_10, local_t2p_l4675_ee4fcb6022_11, local_t2p_l4676_4ee38c36f6_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4676_4ee38c36f6_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4676_4ee38c36f6_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_15, value_19, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l4676_4ee38c36f6_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4664_c8d5facbe6_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4665_317fbb2f6e_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4666_6836ffe01e_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4667_5998f2e3bb_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4668_5202ee960e_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4669_b64005cd76_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4670_2cc61d2c6c_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4671_263e64a001_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4672_9ac4ba9167_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4673_a9ada30453_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4674_9ad80b9af6_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4675_ee4fcb6022_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_19_183e2f8fe5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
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
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_19_183e2f8fe5, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_19_183e2f8fe5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_f3e2d195c7 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_f3e2d195c7(state, local_t2p_l4765_50a1fab8c4_0, local_t2p_l4766_0d75e8f860_1, local_t2p_l4767_488ff1d5f4_2, local_t2p_l4768_8517143f58_3, local_t2p_l4769_48bb153985_4, local_t2p_l4770_d7f557a777_5, local_t2p_l4771_8eb2e40015_6, local_t2p_l4772_755024543f_7, local_t2p_l4773_75386a0f89_8, local_t2p_l4774_e33487242c_9, local_t2p_l4775_798cbfe53d_10, local_t2p_l4776_d396f3a4cb_11, local_t2p_l4777_503ae664d0_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_f3e2d195c7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_f3e2d195c7, unit_8312887ac02f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_f3e2d195c7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_f3e2d195c7 = True
    with state._heap.frame(state, (local_t2p_l4765_50a1fab8c4_0, local_t2p_l4766_0d75e8f860_1, local_t2p_l4767_488ff1d5f4_2, local_t2p_l4768_8517143f58_3, local_t2p_l4769_48bb153985_4, local_t2p_l4770_d7f557a777_5, local_t2p_l4771_8eb2e40015_6, local_t2p_l4772_755024543f_7, local_t2p_l4773_75386a0f89_8, local_t2p_l4774_e33487242c_9, local_t2p_l4775_798cbfe53d_10, local_t2p_l4776_d396f3a4cb_11, local_t2p_l4777_503ae664d0_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4777_503ae664d0_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4765_50a1fab8c4_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4766_0d75e8f860_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4767_488ff1d5f4_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4768_8517143f58_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4769_48bb153985_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4770_d7f557a777_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4771_8eb2e40015_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4772_755024543f_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4773_75386a0f89_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4774_e33487242c_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4775_798cbfe53d_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4776_d396f3a4cb_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_d5b93fc03b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture3.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture4.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture5.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture6.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture7.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture8.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture9.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture10.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture11.get()
                        value_64 = _Cell(value_63)
                        return value_40(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_d5b93fc03b, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_d5b93fc03b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_65 = _roots.keep(value_40(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_66)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde(state, local_t2p_l4804_ad0b912b7e_0, local_t2p_l4805_dccc0e8080_1, local_t2p_l4806_2bee23091e_2, local_t2p_l4807_1e3c2d6e07_3, local_t2p_l4808_4d03ff5f86_4, local_t2p_l4809_ce2337ba59_5, local_t2p_l4810_888f0ee412_6, local_t2p_l4811_684bcc2aea_7, local_t2p_l4812_2db8a31342_8, local_t2p_l4813_582b9bc6e8_9, local_t2p_l4814_bb22a7db52_10, local_t2p_l4815_d4a7b79381_11, local_t2p_l4816_ed7eff1347_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde, unit_75a536f41d06, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde = True
    with state._heap.frame(state, (local_t2p_l4804_ad0b912b7e_0, local_t2p_l4805_dccc0e8080_1, local_t2p_l4806_2bee23091e_2, local_t2p_l4807_1e3c2d6e07_3, local_t2p_l4808_4d03ff5f86_4, local_t2p_l4809_ce2337ba59_5, local_t2p_l4810_888f0ee412_6, local_t2p_l4811_684bcc2aea_7, local_t2p_l4812_2db8a31342_8, local_t2p_l4813_582b9bc6e8_9, local_t2p_l4814_bb22a7db52_10, local_t2p_l4815_d4a7b79381_11, local_t2p_l4816_ed7eff1347_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l4816_ed7eff1347_12.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("revisions")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l4817_3ae7236c15_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l4817_3ae7236c15_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l4817_3ae7236c15_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "set"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l4818_d0089798cf_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l4818_d0089798cf_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l4817_3ae7236c15_19
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l4818_d0089798cf_26
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l4819_0d18f24284_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l4819_0d18f24284_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l4819_0d18f24284_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l4817_3ae7236c15_19
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l4818_d0089798cf_26
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l4816_ed7eff1347_12.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("row_18954")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell("id")
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_44, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l4816_ed7eff1347_12.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("row_18954")
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_49, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("rev")
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_47, value_55], 2))
                            local_t2p_l4820_a1b6893c76_56 = _roots.bind(_Cell(value_56))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l4820_a1b6893c76_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_35, value_37, value_39, value_60)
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
                value_63 = local_t2p_l4816_ed7eff1347_12.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l4804_ad0b912b7e_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l4805_dccc0e8080_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l4806_2bee23091e_2.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l4807_1e3c2d6e07_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l4808_4d03ff5f86_4.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l4809_ce2337ba59_5.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l4810_888f0ee412_6.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l4811_684bcc2aea_7.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l4812_2db8a31342_8.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l4813_582b9bc6e8_9.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l4814_bb22a7db52_10.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l4815_d4a7b79381_11.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                def value_89(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture1.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture2.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture3.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture4.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture5.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture6.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture7.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture8.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture9.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture10.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture11.get()
                        value_113 = _Cell(value_112)
                        return value_89(value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_114 = _roots.keep(value_89(value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88))
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_64, value_115)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d6ed03a81d = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_d6ed03a81d(state, local_t2p_l4834_ff776032d6_0, local_t2p_l4835_afd83efffb_1, local_t2p_l4836_c15660cf55_2, local_t2p_l4837_bec3546bd0_3, local_t2p_l4838_90d2ce529d_4, local_t2p_l4839_e5e5aeb636_5, local_t2p_l4840_6ca013649a_6, local_t2p_l4841_f243451070_7, local_t2p_l4842_5606ffa0d0_8, local_t2p_l4843_7c847da269_9, local_t2p_l4844_81ac21db89_10, local_t2p_l4845_2f76b3e0b9_11, local_t2p_l4846_2eb75fbac4_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_d6ed03a81d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d6ed03a81d, unit_72981a21d3ff, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d6ed03a81d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d6ed03a81d = True
    with state._heap.frame(state, (local_t2p_l4834_ff776032d6_0, local_t2p_l4835_afd83efffb_1, local_t2p_l4836_c15660cf55_2, local_t2p_l4837_bec3546bd0_3, local_t2p_l4838_90d2ce529d_4, local_t2p_l4839_e5e5aeb636_5, local_t2p_l4840_6ca013649a_6, local_t2p_l4841_f243451070_7, local_t2p_l4842_5606ffa0d0_8, local_t2p_l4843_7c847da269_9, local_t2p_l4844_81ac21db89_10, local_t2p_l4845_2f76b3e0b9_11, local_t2p_l4846_2eb75fbac4_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4846_2eb75fbac4_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l4846_2eb75fbac4_12.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4847_cc2a9b0733_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4847_cc2a9b0733_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l4847_cc2a9b0733_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "create"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l4848_7e4efc549c_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l4848_7e4efc549c_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l4847_cc2a9b0733_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l4848_7e4efc549c_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l4849_a78f045438_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l4849_a78f045438_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l4849_a78f045438_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l4847_cc2a9b0733_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l4848_7e4efc549c_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l4846_2eb75fbac4_12.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("loader_18421")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l4846_2eb75fbac4_12.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("row_18954")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_43, value_51], 2))
                            local_t2p_l4850_0f001422af_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l4850_0f001422af_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_34, value_36, value_38, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l4846_2eb75fbac4_12.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l4834_ff776032d6_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l4835_afd83efffb_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l4836_c15660cf55_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l4837_bec3546bd0_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l4838_90d2ce529d_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l4839_e5e5aeb636_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l4840_6ca013649a_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l4841_f243451070_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l4842_5606ffa0d0_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l4843_7c847da269_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l4844_81ac21db89_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l4845_2f76b3e0b9_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_88 = capture0.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture1.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture2.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture3.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture4.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture5.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture6.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture7.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture8.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture9.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture10.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture11.get()
                        value_111 = _Cell(value_110)
                        return value_87(value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_112 = _roots.keep(value_87(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86))
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_113)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d4f4c35f14 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_d4f4c35f14(state, local_t2p_l4925_7363992440_0, local_t2p_l4926_5fafe6abbf_1, local_t2p_l4927_f8a32331a2_2, local_t2p_l4928_c37911db75_3, local_t2p_l4929_646c74d494_4, local_t2p_l4930_2d3e7b4f5b_5, local_t2p_l4931_9f3a8d1eba_6, local_t2p_l4932_c7795d406e_7, local_t2p_l4933_c0887b1807_8, local_t2p_l4934_b0ef8b0e14_9, local_t2p_l4935_12912bcad8_10, local_t2p_l4936_958a568ca7_11, local_t2p_l4937_4acfc0083f_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_d4f4c35f14"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d4f4c35f14, unit_06e791b0c2d8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d4f4c35f14:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d4f4c35f14 = True
    with state._heap.frame(state, (local_t2p_l4925_7363992440_0, local_t2p_l4926_5fafe6abbf_1, local_t2p_l4927_f8a32331a2_2, local_t2p_l4928_c37911db75_3, local_t2p_l4929_646c74d494_4, local_t2p_l4930_2d3e7b4f5b_5, local_t2p_l4931_9f3a8d1eba_6, local_t2p_l4932_c7795d406e_7, local_t2p_l4933_c0887b1807_8, local_t2p_l4934_b0ef8b0e14_9, local_t2p_l4935_12912bcad8_10, local_t2p_l4936_958a568ca7_11, local_t2p_l4937_4acfc0083f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4937_4acfc0083f_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4925_7363992440_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4926_5fafe6abbf_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4927_f8a32331a2_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4928_c37911db75_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4929_646c74d494_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4930_2d3e7b4f5b_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4931_9f3a8d1eba_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4932_c7795d406e_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4933_c0887b1807_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4934_b0ef8b0e14_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4935_12912bcad8_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4936_958a568ca7_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_770b9f02fb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture3.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture4.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture5.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture6.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture7.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture8.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture9.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture10.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture11.get()
                        value_64 = _Cell(value_63)
                        return value_40(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_770b9f02fb, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_770b9f02fb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_65 = _roots.keep(value_40(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(0.0)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_15, value_66, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_526889e879 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_526889e879(state, local_t2p_l5572_7d2dcecd6c_0, local_t2p_l5573_9d048a32de_1, local_t2p_l5574_c45311055c_2, local_t2p_l5575_1173bd7444_3, local_t2p_l5576_be54368921_4, local_t2p_l5577_22c85c4af5_5, local_t2p_l5578_1de0706337_6, local_t2p_l5579_6d9e4dad30_7, local_t2p_l5580_8a3aef8676_8, local_t2p_l5581_08868f9420_9, local_t2p_l5582_5433091449_10, local_t2p_l5583_e07251b5fb_11, local_t2p_l5584_590e4df55c_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_526889e879"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_526889e879, unit_969820d42421, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_526889e879:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_526889e879 = True
    with state._heap.frame(state, (local_t2p_l5572_7d2dcecd6c_0, local_t2p_l5573_9d048a32de_1, local_t2p_l5574_c45311055c_2, local_t2p_l5575_1173bd7444_3, local_t2p_l5576_be54368921_4, local_t2p_l5577_22c85c4af5_5, local_t2p_l5578_1de0706337_6, local_t2p_l5579_6d9e4dad30_7, local_t2p_l5580_8a3aef8676_8, local_t2p_l5581_08868f9420_9, local_t2p_l5582_5433091449_10, local_t2p_l5583_e07251b5fb_11, local_t2p_l5584_590e4df55c_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5584_590e4df55c_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l5584_590e4df55c_12.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("wanted_18660")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l5585_86bbef0c02_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l5585_86bbef0c02_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l5585_86bbef0c02_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "has"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l5586_5a28d64c24_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l5586_5a28d64c24_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l5585_86bbef0c02_19
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l5586_5a28d64c24_26
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l5587_726735d84a_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l5587_726735d84a_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l5587_726735d84a_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l5585_86bbef0c02_19
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l5586_5a28d64c24_26
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l5584_590e4df55c_12.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("id_18720")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l5588_d83a9f563a_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l5588_d83a9f563a_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_35, value_37, value_39, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l5584_590e4df55c_12.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l5572_7d2dcecd6c_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l5573_9d048a32de_1.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5574_c45311055c_2.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l5575_1173bd7444_3.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l5576_be54368921_4.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l5577_22c85c4af5_5.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l5578_1de0706337_6.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l5579_6d9e4dad30_7.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l5580_8a3aef8676_8.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l5581_08868f9420_9.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l5582_5433091449_10.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l5583_e07251b5fb_11.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                def value_80(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_81 = capture0.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture1.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture2.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture3.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture4.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture5.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture6.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture7.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture8.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture9.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture10.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture11.get()
                        value_104 = _Cell(value_103)
                        return value_80(value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_105 = _roots.keep(value_80(value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79))
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_55, value_106)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d2a76985a8 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_d2a76985a8(state, local_t2p_l5667_5c5c2fcba4_0, local_t2p_l5668_c8d1cd721c_1, local_t2p_l5669_c002e1d1ce_2, local_t2p_l5670_8e867cb618_3, local_t2p_l5671_22bb44e575_4, local_t2p_l5672_1b00356c6d_5, local_t2p_l5673_46023f9209_6, local_t2p_l5674_8bd82050ca_7, local_t2p_l5675_d6d5b89c35_8, local_t2p_l5676_66f1e48e78_9, local_t2p_l5677_08ccc5c121_10, local_t2p_l5678_b7938bd5f6_11, local_t2p_l5679_d7e1479040_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_d2a76985a8"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d2a76985a8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d2a76985a8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d2a76985a8 = True
    with state._heap.frame(state, (local_t2p_l5667_5c5c2fcba4_0, local_t2p_l5668_c8d1cd721c_1, local_t2p_l5669_c002e1d1ce_2, local_t2p_l5670_8e867cb618_3, local_t2p_l5671_22bb44e575_4, local_t2p_l5672_1b00356c6d_5, local_t2p_l5673_46023f9209_6, local_t2p_l5674_8bd82050ca_7, local_t2p_l5675_d6d5b89c35_8, local_t2p_l5676_66f1e48e78_9, local_t2p_l5677_08ccc5c121_10, local_t2p_l5678_b7938bd5f6_11, local_t2p_l5679_d7e1479040_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5679_d7e1479040_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5679_d7e1479040_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("@t2:async:18719:18729:arrayPattern")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_15, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l5679_d7e1479040_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_23)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1(state, local_t2p_l6998_1208015ff1_0, local_t2p_l6999_b5b27e38ec_1, local_t2p_l7000_15d8fffae1_2, local_t2p_l7001_984a72f9a4_3, local_t2p_l7002_6da9b845d9_4, local_t2p_l7003_dacd394b32_5, local_t2p_l7004_3db24874a7_6, local_t2p_l7005_e747a543f4_7, local_t2p_l7006_9767f9c87b_8, local_t2p_l7007_37ec985d66_9, local_t2p_l7008_3bd97c5991_10, local_t2p_l7009_78c9aeb9cc_11, local_t2p_l7010_0be1c7b1fe_12, local_t2p_l7011_d14cc40046_13, local_t2p_l7012_c2e11f42b1_14, local_t2p_l7013_42177df12b_15, local_t2p_l7014_0ddd8e5a9e_16, local_t2p_l7015_fb205841fa_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1, unit_58ae29564c0d, unit_757fa30fdc3a, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1 = True
    with state._heap.frame(state, (local_t2p_l6998_1208015ff1_0, local_t2p_l6999_b5b27e38ec_1, local_t2p_l7000_15d8fffae1_2, local_t2p_l7001_984a72f9a4_3, local_t2p_l7002_6da9b845d9_4, local_t2p_l7003_dacd394b32_5, local_t2p_l7004_3db24874a7_6, local_t2p_l7005_e747a543f4_7, local_t2p_l7006_9767f9c87b_8, local_t2p_l7007_37ec985d66_9, local_t2p_l7008_3bd97c5991_10, local_t2p_l7009_78c9aeb9cc_11, local_t2p_l7010_0be1c7b1fe_12, local_t2p_l7011_d14cc40046_13, local_t2p_l7012_c2e11f42b1_14, local_t2p_l7013_42177df12b_15, local_t2p_l7014_0ddd8e5a9e_16, local_t2p_l7015_fb205841fa_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7015_fb205841fa_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("@t2:async:25262:25277:arrayPattern")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7015_fb205841fa_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayOf_394928____2bf9fb748e(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_20, value_21, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l7015_fb205841fa_17.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6998_1208015ff1_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6999_b5b27e38ec_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7000_15d8fffae1_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7001_984a72f9a4_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7002_6da9b845d9_4.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7003_dacd394b32_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7004_3db24874a7_6.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7005_e747a543f4_7.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7006_9767f9c87b_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7007_37ec985d66_9.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7008_3bd97c5991_10.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7009_78c9aeb9cc_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7010_0be1c7b1fe_12.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7011_d14cc40046_13.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7012_c2e11f42b1_14.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7013_42177df12b_15.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l7014_0ddd8e5a9e_16.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_25247_25_fb49caad4e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture1.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture2.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture3.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture4.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture5.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture6.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture7.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture8.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture9.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture10.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture11.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture12.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture13.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture14.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture15.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture16.get()
                        value_99 = _Cell(value_98)
                        return value_65(value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_25247_25_fb49caad4e, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_25247_25_fb49caad4e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_100 = _roots.keep(value_65(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_30, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l7015_fb205841fa_17.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l6998_1208015ff1_0.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l6999_b5b27e38ec_1.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l7000_15d8fffae1_2.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l7001_984a72f9a4_3.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l7002_6da9b845d9_4.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l7003_dacd394b32_5.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l7004_3db24874a7_6.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l7005_e747a543f4_7.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l7006_9767f9c87b_8.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l7007_37ec985d66_9.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l7008_3bd97c5991_10.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l7009_78c9aeb9cc_11.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l7010_0be1c7b1fe_12.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l7011_d14cc40046_13.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l7012_c2e11f42b1_14.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l7013_42177df12b_15.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l7014_0ddd8e5a9e_16.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                def value_139(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_25247_25_7c649a17fe(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_140 = capture0.get()
                        value_141 = _Cell(value_140)
                        value_142 = capture1.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture2.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture3.get()
                        value_147 = _Cell(value_146)
                        value_148 = capture4.get()
                        value_149 = _Cell(value_148)
                        value_150 = capture5.get()
                        value_151 = _Cell(value_150)
                        value_152 = capture6.get()
                        value_153 = _Cell(value_152)
                        value_154 = capture7.get()
                        value_155 = _Cell(value_154)
                        value_156 = capture8.get()
                        value_157 = _Cell(value_156)
                        value_158 = capture9.get()
                        value_159 = _Cell(value_158)
                        value_160 = capture10.get()
                        value_161 = _Cell(value_160)
                        value_162 = capture11.get()
                        value_163 = _Cell(value_162)
                        value_164 = capture12.get()
                        value_165 = _Cell(value_164)
                        value_166 = capture13.get()
                        value_167 = _Cell(value_166)
                        value_168 = capture14.get()
                        value_169 = _Cell(value_168)
                        value_170 = capture15.get()
                        value_171 = _Cell(value_170)
                        value_172 = capture16.get()
                        value_173 = _Cell(value_172)
                        return value_139(value_141, value_143, value_145, value_147, value_149, value_151, value_153, value_155, value_157, value_159, value_161, value_163, value_165, value_167, value_169, value_171, value_173)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_25247_25_7c649a17fe, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_25247_25_7c649a17fe), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_174 = _roots.keep(value_139(value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130, value_132, value_134, value_136, value_138))
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_104, value_175)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2(state, local_t2p_l7034_4f7d2418db_0, local_t2p_l7035_783021d3e4_1, local_t2p_l7036_f7d5d4f63b_2, local_t2p_l7037_2aaee52e1c_3, local_t2p_l7038_8faf7e179e_4, local_t2p_l7039_1e2598332d_5, local_t2p_l7040_2a06050d6a_6, local_t2p_l7041_5392dbb209_7, local_t2p_l7042_2ea273042c_8, local_t2p_l7043_cacfdb2bf4_9, local_t2p_l7044_e791bc36b0_10, local_t2p_l7045_a9f98369d0_11, local_t2p_l7046_4b139a2684_12, local_t2p_l7047_8ba71cdec0_13, local_t2p_l7048_9bab9c9c06_14, local_t2p_l7049_bff6c5006b_15, local_t2p_l7050_79eac2393e_16, local_t2p_l7051_ac913e4996_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2, unit_72981a21d3ff, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2 = True
    with state._heap.frame(state, (local_t2p_l7034_4f7d2418db_0, local_t2p_l7035_783021d3e4_1, local_t2p_l7036_f7d5d4f63b_2, local_t2p_l7037_2aaee52e1c_3, local_t2p_l7038_8faf7e179e_4, local_t2p_l7039_1e2598332d_5, local_t2p_l7040_2a06050d6a_6, local_t2p_l7041_5392dbb209_7, local_t2p_l7042_2ea273042c_8, local_t2p_l7043_cacfdb2bf4_9, local_t2p_l7044_e791bc36b0_10, local_t2p_l7045_a9f98369d0_11, local_t2p_l7046_4b139a2684_12, local_t2p_l7047_8ba71cdec0_13, local_t2p_l7048_9bab9c9c06_14, local_t2p_l7049_bff6c5006b_15, local_t2p_l7050_79eac2393e_16, local_t2p_l7051_ac913e4996_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7051_ac913e4996_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Promise")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l7052_1e66c7969d_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l7052_1e66c7969d_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l7052_1e66c7969d_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "allSettled"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l7053_a817eb1f71_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l7053_a817eb1f71_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l7052_1e66c7969d_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l7053_a817eb1f71_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l7054_3cbc23e2ff_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l7054_3cbc23e2ff_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l7054_3cbc23e2ff_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l7052_1e66c7969d_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l7053_a817eb1f71_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = _Vector([], 0)
                                    local_t2p_l7055_ce7645f2fb_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l7055_ce7645f2fb_44.get()
                                    _stmt_stack[-1].append(value_46)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_47 = local_t2p_l7051_ac913e4996_17.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell("mainRealm")
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_50, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            local_t2p_l7056_378321b0b5_52 = value_52
                                            _roots.scopes[-1].append(local_t2p_l7056_378321b0b5_52)
                                        with _roots.heap.statement_context:
                                            value_54 = local_t2p_l7056_378321b0b5_52
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = "dispose"
                                            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_55, value_58)
                                            _stmt_stack[-1].append(value_59)
                                            local_t2p_l7057_52460ac236_59 = value_59
                                            _roots.scopes[-1].append(local_t2p_l7057_52460ac236_59)
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l7056_378321b0b5_52
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = local_t2p_l7057_52460ac236_59
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_62, value_64)
                                            _stmt_stack[-1].append(value_65)
                                            local_t2p_l7058_084a31372a_65 = value_65
                                            _roots.scopes[-1].append(local_t2p_l7058_084a31372a_65)
                                        value_67 = local_t2p_l7058_084a31372a_65
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l7056_378321b0b5_52
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l7057_52460ac236_59
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        def value_73():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_74 = _Vector([], 0)
                                                    local_t2p_l7059_9bfca27e89_74 = _roots.bind(_Cell(value_74))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_76 = _roots.keep(local_t2p_l7059_9bfca27e89_74)
                                                value_77 = value_76
                                            return value_77
                                        value_78 = _roots.keep(value_73())
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_68, value_70, value_72, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = value_80
                                    value_82 = value_46.capacity
                                    try:
                                        value_46.cells.append(_Cell(value_81))
                                        value_83 = len(value_46.cells)
                                        value_46.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                                        if value_46.capacity != value_82:
                                            value_46.owner = object()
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
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l7055_ce7645f2fb_44.get()
                                    _stmt_stack[-1].append(value_84)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_85 = local_t2p_l7051_ac913e4996_17.get()
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell("packageRealms")
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_88, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            local_t2p_l7060_058051c4f6_90 = value_90
                                            _roots.scopes[-1].append(local_t2p_l7060_058051c4f6_90)
                                        with _roots.heap.statement_context:
                                            value_92 = local_t2p_l7060_058051c4f6_90
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = "dispose"
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_93, value_96)
                                            _stmt_stack[-1].append(value_97)
                                            local_t2p_l7061_f5adcade20_97 = value_97
                                            _roots.scopes[-1].append(local_t2p_l7061_f5adcade20_97)
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l7060_058051c4f6_90
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = local_t2p_l7061_f5adcade20_97
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_100, value_102)
                                            _stmt_stack[-1].append(value_103)
                                            local_t2p_l7062_ccc372905c_103 = value_103
                                            _roots.scopes[-1].append(local_t2p_l7062_ccc372905c_103)
                                        value_105 = local_t2p_l7062_ccc372905c_103
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l7060_058051c4f6_90
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l7061_f5adcade20_97
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        def value_111():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_112 = _Vector([], 0)
                                                    local_t2p_l7063_dae55d0cef_112 = _roots.bind(_Cell(value_112))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_114 = _roots.keep(local_t2p_l7063_dae55d0cef_112)
                                                value_115 = value_114
                                            return value_115
                                        value_116 = _roots.keep(value_111())
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_106, value_108, value_110, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = value_118
                                    value_120 = value_84.capacity
                                    try:
                                        value_84.cells.append(_Cell(value_119))
                                        value_121 = len(value_84.cells)
                                        value_84.capacity = value_120 if value_121 <= value_120 else max(value_121, max(1, value_120 * 2))
                                        if value_84.capacity != value_120:
                                            value_84.owner = object()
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
                                _stmt_stack.append([])
                                try:
                                    value_122 = _roots.keep(local_t2p_l7055_ce7645f2fb_44)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_124 = local_t2p_l7051_ac913e4996_17.get()
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell(value_124)
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = _Cell("pendingArrival")
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_127, value_128)
                                            _stmt_stack[-1].append(value_129)
                                            local_t2p_l7064_1687488e83_129 = value_129
                                            _roots.scopes[-1].append(local_t2p_l7064_1687488e83_129)
                                        with _roots.heap.statement_context:
                                            value_131 = local_t2p_l7064_1687488e83_129
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = "values"
                                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_132, value_135)
                                            _stmt_stack[-1].append(value_136)
                                            local_t2p_l7065_a61fa5cebc_136 = value_136
                                            _roots.scopes[-1].append(local_t2p_l7065_a61fa5cebc_136)
                                        with _roots.heap.statement_context:
                                            value_138 = local_t2p_l7064_1687488e83_129
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = local_t2p_l7065_a61fa5cebc_136
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_139, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            local_t2p_l7066_746385d15e_142 = value_142
                                            _roots.scopes[-1].append(local_t2p_l7066_746385d15e_142)
                                        value_144 = local_t2p_l7066_746385d15e_142
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = local_t2p_l7064_1687488e83_129
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l7065_a61fa5cebc_136
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        def value_150():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_151 = _Vector([], 0)
                                                    local_t2p_l7067_0048d86a68_151 = _roots.bind(_Cell(value_151))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_153 = _roots.keep(local_t2p_l7067_0048d86a68_151)
                                                value_154 = value_153
                                            return value_154
                                        value_155 = _roots.keep(value_150())
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_145, value_147, value_149, value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = value_157
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsSpreadInto_287229____f4274b8655(state, value_123, value_159)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_161 = _roots.keep(local_t2p_l7055_ce7645f2fb_44)
                                value_162 = value_161
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _roots.keep(_Vector([value_165], 1))
                            local_t2p_l7068_7e829b7964_166 = _roots.bind(_Cell(value_166))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_168 = _roots.keep(local_t2p_l7068_7e829b7964_166)
                        value_169 = value_168
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_39, value_41, value_43, value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = value_171
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_175 = local_t2p_l7051_ac913e4996_17.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l7034_4f7d2418db_0.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l7035_783021d3e4_1.get()
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l7036_f7d5d4f63b_2.get()
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l7037_2aaee52e1c_3.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l7038_8faf7e179e_4.get()
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = local_t2p_l7039_1e2598332d_5.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l7040_2a06050d6a_6.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = local_t2p_l7041_5392dbb209_7.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = local_t2p_l7042_2ea273042c_8.get()
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = local_t2p_l7043_cacfdb2bf4_9.get()
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = local_t2p_l7044_e791bc36b0_10.get()
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = local_t2p_l7045_a9f98369d0_11.get()
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = local_t2p_l7046_4b139a2684_12.get()
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = local_t2p_l7047_8ba71cdec0_13.get()
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = local_t2p_l7048_9bab9c9c06_14.get()
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = local_t2p_l7049_bff6c5006b_15.get()
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l7050_79eac2393e_16.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                def value_211(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_212 = capture0.get()
                        value_213 = _Cell(value_212)
                        value_214 = capture1.get()
                        value_215 = _Cell(value_214)
                        value_216 = capture2.get()
                        value_217 = _Cell(value_216)
                        value_218 = capture3.get()
                        value_219 = _Cell(value_218)
                        value_220 = capture4.get()
                        value_221 = _Cell(value_220)
                        value_222 = capture5.get()
                        value_223 = _Cell(value_222)
                        value_224 = capture6.get()
                        value_225 = _Cell(value_224)
                        value_226 = capture7.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture8.get()
                        value_229 = _Cell(value_228)
                        value_230 = capture9.get()
                        value_231 = _Cell(value_230)
                        value_232 = capture10.get()
                        value_233 = _Cell(value_232)
                        value_234 = capture11.get()
                        value_235 = _Cell(value_234)
                        value_236 = capture12.get()
                        value_237 = _Cell(value_236)
                        value_238 = capture13.get()
                        value_239 = _Cell(value_238)
                        value_240 = capture14.get()
                        value_241 = _Cell(value_240)
                        value_242 = capture15.get()
                        value_243 = _Cell(value_242)
                        value_244 = capture16.get()
                        value_245 = _Cell(value_244)
                        return value_211(value_213, value_215, value_217, value_219, value_221, value_223, value_225, value_227, value_229, value_231, value_233, value_235, value_237, value_239, value_241, value_243, value_245)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_246 = _roots.keep(value_211(value_178, value_180, value_182, value_184, value_186, value_188, value_190, value_192, value_194, value_196, value_198, value_200, value_202, value_204, value_206, value_208, value_210))
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_176, value_247)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_25477____4af90a32c3 = False
def fn_boot_1_script_src_mjs_t2p_call_25477____4af90a32c3(state, local_t2p_l7150_1b3cd048f8_0, local_t2p_l7151_150b11d732_1, local_t2p_l7152_3445aa0bfa_2, local_t2p_l7153_74c4e8ba4f_3, local_t2p_l7154_1ded42d1b1_4, local_t2p_l7155_01e396395e_5, local_t2p_l7156_8dd8acf1ec_6, local_t2p_l7157_6ce1a2790f_7, local_t2p_l7158_71e094e511_8, local_t2p_l7159_843748307f_9, local_t2p_l7160_4254081a2a_10, local_t2p_l7161_a0344ed164_11, local_t2p_l7162_bf23abc8d6_12, local_t2p_l7163_fd5d5562c4_13, local_t2p_l7164_4eaa8ab548_14, local_t2p_l7165_4e7933e32b_15, local_t2p_l7166_5aa28a762c_16, local_t2p_l7167_923515021c_17, local_t2p_l7168_647df12488_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_25477____4af90a32c3"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_25477____4af90a32c3, unit_4d89f1d7a209, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_25477____4af90a32c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_call_25477____4af90a32c3 = True
    with state._heap.frame(state, (local_t2p_l7150_1b3cd048f8_0, local_t2p_l7151_150b11d732_1, local_t2p_l7152_3445aa0bfa_2, local_t2p_l7153_74c4e8ba4f_3, local_t2p_l7154_1ded42d1b1_4, local_t2p_l7155_01e396395e_5, local_t2p_l7156_8dd8acf1ec_6, local_t2p_l7157_6ce1a2790f_7, local_t2p_l7158_71e094e511_8, local_t2p_l7159_843748307f_9, local_t2p_l7160_4254081a2a_10, local_t2p_l7161_a0344ed164_11, local_t2p_l7162_bf23abc8d6_12, local_t2p_l7163_fd5d5562c4_13, local_t2p_l7164_4eaa8ab548_14, local_t2p_l7165_4e7933e32b_15, local_t2p_l7166_5aa28a762c_16, local_t2p_l7167_923515021c_17, local_t2p_l7168_647df12488_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7150_1b3cd048f8_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7151_150b11d732_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l7152_3445aa0bfa_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7153_74c4e8ba4f_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7154_1ded42d1b1_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l7155_01e396395e_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l7156_8dd8acf1ec_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l7157_6ce1a2790f_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l7158_71e094e511_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l7159_843748307f_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l7160_4254081a2a_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l7161_a0344ed164_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l7162_bf23abc8d6_12.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l7163_fd5d5562c4_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l7164_4eaa8ab548_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7165_4e7933e32b_15.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l7166_5aa28a762c_16.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7167_923515021c_17.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l7168_647df12488_18.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(0.0)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_method_25477___31c281f74b(state, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_60)
                _stmt_stack[-1].append(value_61)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_28244____7979f17bef = False
def fn_boot_1_script_src_mjs_t2p_fn_28244____7979f17bef(state, local_t2p_l7415_630ac058fd_0, local_t2p_l7416_bf08c81af1_1, local_t2p_l7417_8692db9f5a_2, local_t2p_l7418_76129464d7_3, local_t2p_l7419_6b7430a388_4, local_t2p_l7420_ace4a7eed5_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_28244____7979f17bef"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_28244____7979f17bef, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_28244____7979f17bef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_fn_28244____7979f17bef = True
    with state._heap.frame(state, (local_t2p_l7415_630ac058fd_0, local_t2p_l7416_bf08c81af1_1, local_t2p_l7417_8692db9f5a_2, local_t2p_l7418_76129464d7_3, local_t2p_l7419_6b7430a388_4, local_t2p_l7420_ace4a7eed5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l7416_bf08c81af1_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("pendingArrival")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l7421_fdc8d6c993_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l7421_fdc8d6c993_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l7421_fdc8d6c993_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l7422_dcc7cfabf7_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l7422_dcc7cfabf7_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l7421_fdc8d6c993_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l7422_dcc7cfabf7_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l7423_c61bc54d61_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l7423_c61bc54d61_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l7423_c61bc54d61_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l7421_fdc8d6c993_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l7422_dcc7cfabf7_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l7417_8692db9f5a_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l7424_d7ee11a0b2_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l7424_d7ee11a0b2_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_26, value_28, value_30, value_37)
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
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56 = False
def fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56(state, local_t2p_l7893_e0b9b6113a_0, local_t2p_l7894_f3b6bc4f1a_1, local_t2p_l7895_6e2b04ea0f_2, local_t2p_l7896_7babcdbc96_3, local_t2p_l7897_fbfd529249_4, local_t2p_l7898_d71f8a9997_5, local_t2p_l7899_217670f3ae_6, local_t2p_l7900_e65dae2fbb_7, local_t2p_l7901_d7417eb20c_8, local_t2p_l7902_1536b363cc_9, local_t2p_l7903_42d17b8e73_10, local_t2p_l7904_fd7ddf5c31_11, local_t2p_l7905_9136c67718_12, local_t2p_l7906_1f178b5a00_13, local_t2p_l7907_1ab6e3e26b_14, local_t2p_l7908_0821b12feb_15, local_t2p_l7909_602c2548d6_16, local_t2p_l7910_bb93d91b78_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56 = True
    with state._heap.frame(state, (local_t2p_l7893_e0b9b6113a_0, local_t2p_l7894_f3b6bc4f1a_1, local_t2p_l7895_6e2b04ea0f_2, local_t2p_l7896_7babcdbc96_3, local_t2p_l7897_fbfd529249_4, local_t2p_l7898_d71f8a9997_5, local_t2p_l7899_217670f3ae_6, local_t2p_l7900_e65dae2fbb_7, local_t2p_l7901_d7417eb20c_8, local_t2p_l7902_1536b363cc_9, local_t2p_l7903_42d17b8e73_10, local_t2p_l7904_fd7ddf5c31_11, local_t2p_l7905_9136c67718_12, local_t2p_l7906_1f178b5a00_13, local_t2p_l7907_1ab6e3e26b_14, local_t2p_l7908_0821b12feb_15, local_t2p_l7909_602c2548d6_16, local_t2p_l7910_bb93d91b78_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7910_bb93d91b78_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7910_bb93d91b78_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:28511:28514:parameterInput")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l7910_bb93d91b78_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7893_e0b9b6113a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7894_f3b6bc4f1a_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7895_6e2b04ea0f_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7896_7babcdbc96_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7897_fbfd529249_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7898_d71f8a9997_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7899_217670f3ae_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7900_e65dae2fbb_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7901_d7417eb20c_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7902_1536b363cc_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7903_42d17b8e73_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7904_fd7ddf5c31_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7905_9136c67718_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7906_1f178b5a00_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7907_1ab6e3e26b_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7908_0821b12feb_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7909_602c2548d6_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28504_28_64eeff10c0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28504_28_64eeff10c0, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28504_28_64eeff10c0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888(state, local_t2p_l8180_88f9e7d240_0, local_t2p_l8181_ca775cce7e_1, local_t2p_l8182_7b0bbe03b3_2, local_t2p_l8183_fe8afed57b_3, local_t2p_l8184_485f602eec_4, local_t2p_l8185_e5585c0f4e_5, local_t2p_l8186_70109fc231_6, local_t2p_l8187_625b06f8d2_7, local_t2p_l8188_d12727f7cc_8, local_t2p_l8189_ab41a7b3b7_9, local_t2p_l8190_8298c5001a_10, local_t2p_l8191_97dc9190e5_11, local_t2p_l8192_77a9ed2941_12, local_t2p_l8193_53396318bb_13, local_t2p_l8194_60c22d6665_14, local_t2p_l8195_3ff67a1477_15, local_t2p_l8196_99195b8373_16, local_t2p_l8197_8a9e2738e9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888 = True
    with state._heap.frame(state, (local_t2p_l8180_88f9e7d240_0, local_t2p_l8181_ca775cce7e_1, local_t2p_l8182_7b0bbe03b3_2, local_t2p_l8183_fe8afed57b_3, local_t2p_l8184_485f602eec_4, local_t2p_l8185_e5585c0f4e_5, local_t2p_l8186_70109fc231_6, local_t2p_l8187_625b06f8d2_7, local_t2p_l8188_d12727f7cc_8, local_t2p_l8189_ab41a7b3b7_9, local_t2p_l8190_8298c5001a_10, local_t2p_l8191_97dc9190e5_11, local_t2p_l8192_77a9ed2941_12, local_t2p_l8193_53396318bb_13, local_t2p_l8194_60c22d6665_14, local_t2p_l8195_3ff67a1477_15, local_t2p_l8196_99195b8373_16, local_t2p_l8197_8a9e2738e9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l8197_8a9e2738e9_17.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("failures_29242")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l8198_4b6dc1237f_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l8198_4b6dc1237f_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8198_4b6dc1237f_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "push"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l8199_84ddb3aeb2_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l8199_84ddb3aeb2_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l8198_4b6dc1237f_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l8199_84ddb3aeb2_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l8200_044d4b77bf_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l8200_044d4b77bf_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l8200_044d4b77bf_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l8198_4b6dc1237f_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l8199_84ddb3aeb2_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_43 = ""
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l8197_8a9e2738e9_17.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("preferred_29131")
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTemplateText_159528____569feba556(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = ": skipped after an earlier failure of this bundle"
                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_52, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_45, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l8201_9496e6aad4_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l8201_9496e6aad4_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_38, value_40, value_42, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l8197_8a9e2738e9_17.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l8180_88f9e7d240_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l8181_ca775cce7e_1.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l8182_7b0bbe03b3_2.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l8183_fe8afed57b_3.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l8184_485f602eec_4.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l8185_e5585c0f4e_5.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l8186_70109fc231_6.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l8187_625b06f8d2_7.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l8188_d12727f7cc_8.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l8189_ab41a7b3b7_9.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l8190_8298c5001a_10.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l8191_97dc9190e5_11.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l8192_77a9ed2941_12.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l8193_53396318bb_13.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l8194_60c22d6665_14.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l8195_3ff67a1477_15.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l8196_99195b8373_16.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                def value_103(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_104 = capture0.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture1.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture2.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture3.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture4.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture5.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture6.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture7.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture8.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture9.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture10.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture11.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture12.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture13.get()
                        value_131 = _Cell(value_130)
                        value_132 = capture14.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture15.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture16.get()
                        value_137 = _Cell(value_136)
                        return value_103(value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_138 = _roots.keep(value_103(value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102))
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_68, value_139)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ff204316e6 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_ff204316e6(state, local_t2p_l8265_ff5c2f438c_0, local_t2p_l8266_5d4c442cca_1, local_t2p_l8267_d9af2c76d2_2, local_t2p_l8268_0d1281f83c_3, local_t2p_l8269_acc55aca3c_4, local_t2p_l8270_93f8590b5b_5, local_t2p_l8271_90ac9e1c71_6, local_t2p_l8272_26abd4095d_7, local_t2p_l8273_575fe03841_8, local_t2p_l8274_6089229ccd_9, local_t2p_l8275_32cb1273a0_10, local_t2p_l8276_d536732219_11, local_t2p_l8277_89e88540da_12, local_t2p_l8278_9b2d7b0963_13, local_t2p_l8279_53b707878f_14, local_t2p_l8280_f1f7e67034_15, local_t2p_l8281_5eeef29081_16, local_t2p_l8282_89c7d79e81_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_ff204316e6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ff204316e6, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ff204316e6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ff204316e6 = True
    with state._heap.frame(state, (local_t2p_l8265_ff5c2f438c_0, local_t2p_l8266_5d4c442cca_1, local_t2p_l8267_d9af2c76d2_2, local_t2p_l8268_0d1281f83c_3, local_t2p_l8269_acc55aca3c_4, local_t2p_l8270_93f8590b5b_5, local_t2p_l8271_90ac9e1c71_6, local_t2p_l8272_26abd4095d_7, local_t2p_l8273_575fe03841_8, local_t2p_l8274_6089229ccd_9, local_t2p_l8275_32cb1273a0_10, local_t2p_l8276_d536732219_11, local_t2p_l8277_89e88540da_12, local_t2p_l8278_9b2d7b0963_13, local_t2p_l8279_53b707878f_14, local_t2p_l8280_f1f7e67034_15, local_t2p_l8281_5eeef29081_16, local_t2p_l8282_89c7d79e81_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8282_89c7d79e81_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8265_ff5c2f438c_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l8266_5d4c442cca_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l8267_d9af2c76d2_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l8268_0d1281f83c_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l8269_acc55aca3c_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8270_93f8590b5b_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l8271_90ac9e1c71_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8272_26abd4095d_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8273_575fe03841_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8274_6089229ccd_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8275_32cb1273a0_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8276_d536732219_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8277_89e88540da_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8278_9b2d7b0963_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8279_53b707878f_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8280_f1f7e67034_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8281_5eeef29081_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_6979ec8136(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_56 = capture0.get()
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
                        value_70 = capture7.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture8.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture9.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture10.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture11.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture12.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture13.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture14.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture15.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture16.get()
                        value_89 = _Cell(value_88)
                        return value_55(value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_6979ec8136, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_6979ec8136), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_90 = _roots.keep(value_55(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_91)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_f1188c5504 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_30_f1188c5504(state, local_t2p_l8323_c2eaa1a26d_0, local_t2p_l8324_b434c91e5a_1, local_t2p_l8325_4ac856f758_2, local_t2p_l8326_1529c95046_3, local_t2p_l8327_84fa82a2d8_4, local_t2p_l8328_0b72a07637_5, local_t2p_l8329_6a42d18859_6, local_t2p_l8330_5ce7d66966_7, local_t2p_l8331_145f498106_8, local_t2p_l8332_f69c03bba3_9, local_t2p_l8333_cab675d962_10, local_t2p_l8334_f317212472_11, local_t2p_l8335_1966417e4e_12, local_t2p_l8336_59c0c9c4c9_13, local_t2p_l8337_23e0a4a90e_14, local_t2p_l8338_c47464cb9a_15, local_t2p_l8339_21f571f301_16, local_t2p_l8340_bbf218c1f8_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_30_f1188c5504"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_f1188c5504, unit_51fda80c043a, unit_75a536f41d06, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_f1188c5504:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_f1188c5504 = True
    with state._heap.frame(state, (local_t2p_l8323_c2eaa1a26d_0, local_t2p_l8324_b434c91e5a_1, local_t2p_l8325_4ac856f758_2, local_t2p_l8326_1529c95046_3, local_t2p_l8327_84fa82a2d8_4, local_t2p_l8328_0b72a07637_5, local_t2p_l8329_6a42d18859_6, local_t2p_l8330_5ce7d66966_7, local_t2p_l8331_145f498106_8, local_t2p_l8332_f69c03bba3_9, local_t2p_l8333_cab675d962_10, local_t2p_l8334_f317212472_11, local_t2p_l8335_1966417e4e_12, local_t2p_l8336_59c0c9c4c9_13, local_t2p_l8337_23e0a4a90e_14, local_t2p_l8338_c47464cb9a_15, local_t2p_l8339_21f571f301_16, local_t2p_l8340_bbf218c1f8_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8340_bbf218c1f8_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8340_bbf218c1f8_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("outcome_29574")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "registered"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_25, value_28)
                        value_30 = not (value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l8341_766dbf9c23_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l8341_766dbf9c23_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l8341_766dbf9c23_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_35)
                    if value_36:
                        value_38 = local_t2p_l8340_bbf218c1f8_17.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("fallback_29175")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        with _roots.heap.scope_context:
                            try:
                                value_43 = 0.0
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_45)
                            value_46 = value_45
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_42, value_47)
                        value_49 = not (value_48)
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_37 = value_51
                    else:
                        value_52 = local_t2p_l8341_766dbf9c23_32
                        value_37 = value_52
                    value_53 = _roots.keep(value_37)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l8340_bbf218c1f8_17.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l8323_c2eaa1a26d_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l8324_b434c91e5a_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l8325_4ac856f758_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l8326_1529c95046_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l8327_84fa82a2d8_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l8328_0b72a07637_5.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l8329_6a42d18859_6.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l8330_5ce7d66966_7.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l8331_145f498106_8.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l8332_f69c03bba3_9.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l8333_cab675d962_10.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l8334_f317212472_11.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l8335_1966417e4e_12.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l8336_59c0c9c4c9_13.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l8337_23e0a4a90e_14.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l8338_c47464cb9a_15.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l8339_21f571f301_16.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28846_30_e28d1e6314(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture1.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture2.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture3.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture4.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture5.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture6.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture7.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture8.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture9.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture10.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture11.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture12.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture13.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture14.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture15.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture16.get()
                        value_126 = _Cell(value_125)
                        return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28846_30_e28d1e6314, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28846_30_e28d1e6314), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_127 = _roots.keep(value_92(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_128)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f(state, local_t2p_l8793_13330f59bd_0, local_t2p_l8794_106ddfb033_1, local_t2p_l8795_39e161c750_2, local_t2p_l8796_8f6fa4dd23_3, local_t2p_l8797_5fec94af68_4, local_t2p_l8798_9186709a1b_5, local_t2p_l8799_bcd6668580_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f, unit_8312887ac02f, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f = True
    with state._heap.frame(state, (local_t2p_l8793_13330f59bd_0, local_t2p_l8794_106ddfb033_1, local_t2p_l8795_39e161c750_2, local_t2p_l8796_8f6fa4dd23_3, local_t2p_l8797_5fec94af68_4, local_t2p_l8798_9186709a1b_5, local_t2p_l8799_bcd6668580_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l8799_bcd6668580_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l8800_7d9328ca8a_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l8800_7d9328ca8a_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l8800_7d9328ca8a_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "arrivalRow"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l8801_229c13ec08_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l8801_229c13ec08_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l8800_7d9328ca8a_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8801_229c13ec08_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l8802_e8e7fe7646_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l8802_e8e7fe7646_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l8802_e8e7fe7646_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l8800_7d9328ca8a_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l8801_229c13ec08_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l8796_8f6fa4dd23_3.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l8803_67797f4d96_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l8803_67797f4d96_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_26, value_28, value_30, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l8799_bcd6668580_6.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l8793_13330f59bd_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l8794_106ddfb033_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l8795_39e161c750_2.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l8796_8f6fa4dd23_3.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l8797_5fec94af68_4.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l8798_9186709a1b_5.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_29268_29_a04f1434de(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                        value_59 = _Cell(value_58)
                        value_60 = capture1.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture2.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture3.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture4.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture5.get()
                        value_69 = _Cell(value_68)
                        return value_56(value_59, value_61, value_63, value_65, value_67, value_69)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_29268_29_a04f1434de, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_29268_29_a04f1434de), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_70 = _roots.keep(value_56(value_45, value_47, value_49, value_51, value_53, value_55))
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_fc0f2e68ab = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_fc0f2e68ab(state, local_t2p_l8811_d32ccb03a7_0, local_t2p_l8812_a373608bb4_1, local_t2p_l8813_f7f146b334_2, local_t2p_l8814_53fe1313c1_3, local_t2p_l8815_ebfdd867ef_4, local_t2p_l8816_195b384d57_5, local_t2p_l8817_883b093bbc_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_fc0f2e68ab"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_fc0f2e68ab, unit_969820d42421, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_fc0f2e68ab:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_fc0f2e68ab = True
    with state._heap.frame(state, (local_t2p_l8811_d32ccb03a7_0, local_t2p_l8812_a373608bb4_1, local_t2p_l8813_f7f146b334_2, local_t2p_l8814_53fe1313c1_3, local_t2p_l8815_ebfdd867ef_4, local_t2p_l8816_195b384d57_5, local_t2p_l8817_883b093bbc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8817_883b093bbc_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("url_29274")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8817_883b093bbc_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_9, value_10, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l8817_883b093bbc_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8811_d32ccb03a7_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8812_a373608bb4_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8813_f7f146b334_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8814_53fe1313c1_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8815_ebfdd867ef_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l8816_195b384d57_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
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
                        return value_30(value_33, value_35, value_37, value_39, value_41, value_43)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_44 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_f37d8c344a = False
def fn_boot_1_script_src_mjs_t2p_async_30394_31_f37d8c344a(state, local_t2p_l9581_f7d5cd2fa1_0, local_t2p_l9582_7696693ea0_1, local_t2p_l9583_e363a48c77_2, local_t2p_l9584_22b1f10055_3, local_t2p_l9585_0deba4ae0f_4, local_t2p_l9586_abce169b59_5, local_t2p_l9587_690827d62d_6, local_t2p_l9588_5c32bda406_7, local_t2p_l9589_05cfda48af_8, local_t2p_l9590_845990521c_9, local_t2p_l9591_9fe2e3b17e_10, local_t2p_l9592_dcf6f2a538_11, local_t2p_l9593_9122a2ac70_12, local_t2p_l9594_3e23b157ef_13, local_t2p_l9595_3148ec6ae1_14, local_t2p_l9596_7d4a3d94f6_15, local_t2p_l9597_8381708be0_16, local_t2p_l9598_5a532278e5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_31_f37d8c344a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_f37d8c344a, unit_72981a21d3ff, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_f37d8c344a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_f37d8c344a = True
    with state._heap.frame(state, (local_t2p_l9581_f7d5cd2fa1_0, local_t2p_l9582_7696693ea0_1, local_t2p_l9583_e363a48c77_2, local_t2p_l9584_22b1f10055_3, local_t2p_l9585_0deba4ae0f_4, local_t2p_l9586_abce169b59_5, local_t2p_l9587_690827d62d_6, local_t2p_l9588_5c32bda406_7, local_t2p_l9589_05cfda48af_8, local_t2p_l9590_845990521c_9, local_t2p_l9591_9fe2e3b17e_10, local_t2p_l9592_dcf6f2a538_11, local_t2p_l9593_9122a2ac70_12, local_t2p_l9594_3e23b157ef_13, local_t2p_l9595_3148ec6ae1_14, local_t2p_l9596_7d4a3d94f6_15, local_t2p_l9597_8381708be0_16, local_t2p_l9598_5a532278e5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9598_5a532278e5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9598_5a532278e5_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("row_30409")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("inject")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l9598_5a532278e5_17.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9581_f7d5cd2fa1_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l9582_7696693ea0_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l9583_e363a48c77_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l9584_22b1f10055_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l9585_0deba4ae0f_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l9586_abce169b59_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l9587_690827d62d_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l9588_5c32bda406_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l9589_05cfda48af_8.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l9590_845990521c_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l9591_9fe2e3b17e_10.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l9592_dcf6f2a538_11.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l9593_9122a2ac70_12.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l9594_3e23b157ef_13.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l9595_3148ec6ae1_14.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l9596_7d4a3d94f6_15.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l9597_8381708be0_16.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_67 = capture0.get()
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
                        value_81 = capture7.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture8.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture9.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture10.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture11.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture12.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture13.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture14.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture15.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture16.get()
                        value_100 = _Cell(value_99)
                        return value_66(value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_101 = _roots.keep(value_66(value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65))
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_102)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e(state, local_t2p_l9895_29db758cd6_0, local_t2p_l9896_894c07cb65_1, local_t2p_l9897_2068831906_2, local_t2p_l9898_1ca9f220d4_3, local_t2p_l9899_cd8cc8eedc_4, local_t2p_l9900_a1e010fe3c_5, local_t2p_l9901_5bb2eccec0_6, local_t2p_l9902_8e0839862f_7, local_t2p_l9903_f9cfb48df1_8, local_t2p_l9904_642c0901ae_9, local_t2p_l9905_7e848ad7c0_10, local_t2p_l9906_608a1bc6d1_11, local_t2p_l9907_0621fc5b5b_12, local_t2p_l9908_68d08041c0_13, local_t2p_l9909_14dd5f7282_14, local_t2p_l9910_46b482dd84_15, local_t2p_l9911_b9c49d7434_16, local_t2p_l9912_e447c61a3a_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e, unit_35b2ee1751ba, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e = True
    with state._heap.frame(state, (local_t2p_l9895_29db758cd6_0, local_t2p_l9896_894c07cb65_1, local_t2p_l9897_2068831906_2, local_t2p_l9898_1ca9f220d4_3, local_t2p_l9899_cd8cc8eedc_4, local_t2p_l9900_a1e010fe3c_5, local_t2p_l9901_5bb2eccec0_6, local_t2p_l9902_8e0839862f_7, local_t2p_l9903_f9cfb48df1_8, local_t2p_l9904_642c0901ae_9, local_t2p_l9905_7e848ad7c0_10, local_t2p_l9906_608a1bc6d1_11, local_t2p_l9907_0621fc5b5b_12, local_t2p_l9908_68d08041c0_13, local_t2p_l9909_14dd5f7282_14, local_t2p_l9910_46b482dd84_15, local_t2p_l9911_b9c49d7434_16, local_t2p_l9912_e447c61a3a_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9912_e447c61a3a_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l9912_e447c61a3a_17.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l9895_29db758cd6_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l9896_894c07cb65_1.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l9897_2068831906_2.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l9898_1ca9f220d4_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l9899_cd8cc8eedc_4.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l9900_a1e010fe3c_5.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l9901_5bb2eccec0_6.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l9902_8e0839862f_7.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l9903_f9cfb48df1_8.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l9904_642c0901ae_9.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l9905_7e848ad7c0_10.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l9906_608a1bc6d1_11.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l9907_0621fc5b5b_12.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l9908_68d08041c0_13.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l9909_14dd5f7282_14.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l9910_46b482dd84_15.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l9911_b9c49d7434_16.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        def value_58(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30394_30_c536e7c694(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_59 = capture0.get()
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
                                value_77 = capture9.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture10.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture11.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture12.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture13.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture14.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture15.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture16.get()
                                value_92 = _Cell(value_91)
                                return value_58(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30394_30_c536e7c694, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30394_30_c536e7c694), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_93 = _roots.keep(value_58(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57))
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_94)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_96 = local_t2p_l9912_e447c61a3a_17.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l9895_29db758cd6_0.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l9896_894c07cb65_1.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l9897_2068831906_2.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l9898_1ca9f220d4_3.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l9899_cd8cc8eedc_4.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l9900_a1e010fe3c_5.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l9901_5bb2eccec0_6.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l9902_8e0839862f_7.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l9903_f9cfb48df1_8.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l9904_642c0901ae_9.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l9905_7e848ad7c0_10.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l9906_608a1bc6d1_11.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l9907_0621fc5b5b_12.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l9908_68d08041c0_13.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l9909_14dd5f7282_14.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l9910_46b482dd84_15.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l9911_b9c49d7434_16.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        def value_132(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_30394_31_61e0a5a0b6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_133 = capture0.get()
                                value_134 = _Cell(value_133)
                                value_135 = capture1.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture2.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture3.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture4.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture5.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture6.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture7.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture8.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture9.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture10.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture11.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture12.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture13.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture14.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture15.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture16.get()
                                value_166 = _Cell(value_165)
                                return value_132(value_134, value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166)
                            return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_30394_31_61e0a5a0b6, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_30394_31_61e0a5a0b6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_167 = _roots.keep(value_132(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131))
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_97, value_168)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_0e2c259507 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_0e2c259507(state, local_t2p_l10062_3c04703eb3_0, local_t2p_l10063_5c98e95302_1, local_t2p_l10064_f41b9db3ff_2, local_t2p_l10065_944baa7417_3, local_t2p_l10066_ad4058643a_4, local_t2p_l10067_4f7b039c8d_5, local_t2p_l10068_016ffa6c72_6, local_t2p_l10069_817c40d437_7, local_t2p_l10070_3c484b19eb_8, local_t2p_l10071_0051f30581_9, local_t2p_l10072_8aec521917_10, local_t2p_l10073_0b5b437c85_11, local_t2p_l10074_ea416cd5a5_12, local_t2p_l10075_100d18ddc8_13, local_t2p_l10076_d6d5ec7f0b_14, local_t2p_l10077_4f675884cd_15, local_t2p_l10078_2dfb27ed8f_16, local_t2p_l10079_98cf69adfd_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_0e2c259507"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_0e2c259507, unit_4546ae49b926, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_0e2c259507:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_0e2c259507 = True
    with state._heap.frame(state, (local_t2p_l10062_3c04703eb3_0, local_t2p_l10063_5c98e95302_1, local_t2p_l10064_f41b9db3ff_2, local_t2p_l10065_944baa7417_3, local_t2p_l10066_ad4058643a_4, local_t2p_l10067_4f7b039c8d_5, local_t2p_l10068_016ffa6c72_6, local_t2p_l10069_817c40d437_7, local_t2p_l10070_3c484b19eb_8, local_t2p_l10071_0051f30581_9, local_t2p_l10072_8aec521917_10, local_t2p_l10073_0b5b437c85_11, local_t2p_l10074_ea416cd5a5_12, local_t2p_l10075_100d18ddc8_13, local_t2p_l10076_d6d5ec7f0b_14, local_t2p_l10077_4f675884cd_15, local_t2p_l10078_2dfb27ed8f_16, local_t2p_l10079_98cf69adfd_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10079_98cf69adfd_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l10079_98cf69adfd_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("visited_30421")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l10080_b5911d4d76_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l10080_b5911d4d76_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l10080_b5911d4d76_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "has"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l10081_82ea94d80c_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l10081_82ea94d80c_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l10080_b5911d4d76_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l10081_82ea94d80c_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l10082_6d71e667fb_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l10082_6d71e667fb_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l10082_6d71e667fb_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l10080_b5911d4d76_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l10081_82ea94d80c_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l10079_98cf69adfd_17.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("row_30409")
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("id")
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_49, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _roots.keep(_Vector([value_52], 1))
                            local_t2p_l10083_3312007f5f_53 = _roots.bind(_Cell(value_53))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l10083_3312007f5f_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_40, value_42, value_44, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l10079_98cf69adfd_17.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l10062_3c04703eb3_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l10063_5c98e95302_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l10064_f41b9db3ff_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l10065_944baa7417_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l10066_ad4058643a_4.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l10067_4f7b039c8d_5.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l10068_016ffa6c72_6.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l10069_817c40d437_7.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l10070_3c484b19eb_8.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l10071_0051f30581_9.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l10072_8aec521917_10.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l10073_0b5b437c85_11.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l10074_ea416cd5a5_12.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l10075_100d18ddc8_13.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l10076_d6d5ec7f0b_14.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l10077_4f675884cd_15.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l10078_2dfb27ed8f_16.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                def value_98(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_99 = capture0.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture1.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture2.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture3.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture4.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture5.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture6.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture7.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture8.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture9.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture10.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture11.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture12.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture13.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture14.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture15.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture16.get()
                        value_132 = _Cell(value_131)
                        return value_98(value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130, value_132)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_133 = _roots.keep(value_98(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97))
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_63, value_134)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_402bdc7c62 = False
def fn_boot_1_script_src_mjs_t2p_async_31229_31_402bdc7c62(state, local_t2p_l10758_a00cc79720_0, local_t2p_l10759_aa668dc8b8_1, local_t2p_l10760_81f518b55a_2, local_t2p_l10761_f606c87af8_3, local_t2p_l10762_fef73e512c_4, local_t2p_l10763_74d2ef7dad_5, local_t2p_l10764_9578d75ab8_6, local_t2p_l10765_ad07df4782_7, local_t2p_l10766_df372de366_8, local_t2p_l10767_ff701160bf_9, local_t2p_l10768_c433d0fe7d_10, local_t2p_l10769_7a9f0e8f3e_11, local_t2p_l10770_6f019e1595_12, local_t2p_l10771_4016515032_13, local_t2p_l10772_45b1b63d31_14, local_t2p_l10773_01a4b27905_15, local_t2p_l10774_40d9553c2e_16, local_t2p_l10775_dd5f1204df_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31229_31_402bdc7c62"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_402bdc7c62, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_402bdc7c62:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_402bdc7c62 = True
    with state._heap.frame(state, (local_t2p_l10758_a00cc79720_0, local_t2p_l10759_aa668dc8b8_1, local_t2p_l10760_81f518b55a_2, local_t2p_l10761_f606c87af8_3, local_t2p_l10762_fef73e512c_4, local_t2p_l10763_74d2ef7dad_5, local_t2p_l10764_9578d75ab8_6, local_t2p_l10765_ad07df4782_7, local_t2p_l10766_df372de366_8, local_t2p_l10767_ff701160bf_9, local_t2p_l10768_c433d0fe7d_10, local_t2p_l10769_7a9f0e8f3e_11, local_t2p_l10770_6f019e1595_12, local_t2p_l10771_4016515032_13, local_t2p_l10772_45b1b63d31_14, local_t2p_l10773_01a4b27905_15, local_t2p_l10774_40d9553c2e_16, local_t2p_l10775_dd5f1204df_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10775_dd5f1204df_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("consumerId_31246")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10775_dd5f1204df_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10775_dd5f1204df_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10758_a00cc79720_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10759_aa668dc8b8_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10760_81f518b55a_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10761_f606c87af8_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10762_fef73e512c_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10763_74d2ef7dad_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10764_9578d75ab8_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10765_ad07df4782_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10766_df372de366_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10767_ff701160bf_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10768_c433d0fe7d_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10769_7a9f0e8f3e_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10770_6f019e1595_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10771_4016515032_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10772_45b1b63d31_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10773_01a4b27905_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10774_40d9553c2e_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_31229_31_0835274560(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_31229_31_0835274560, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_31229_31_0835274560), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074 = False
def fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074(state, local_t2p_l11065_89f26c18f4_0, local_t2p_l11066_ff1f4a8558_1, local_t2p_l11067_ba6f5f5833_2, local_t2p_l11068_371db033a8_3, local_t2p_l11069_fc30b7dafd_4, local_t2p_l11070_e4c55c4495_5, local_t2p_l11071_beaf8e31ed_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074 = True
    with state._heap.frame(state, (local_t2p_l11065_89f26c18f4_0, local_t2p_l11066_ff1f4a8558_1, local_t2p_l11067_ba6f5f5833_2, local_t2p_l11068_371db033a8_3, local_t2p_l11069_fc30b7dafd_4, local_t2p_l11070_e4c55c4495_5, local_t2p_l11071_beaf8e31ed_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11071_beaf8e31ed_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("exports_33525")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11071_beaf8e31ed_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_9, value_10, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l11071_beaf8e31ed_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11065_89f26c18f4_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11066_ff1f4a8558_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11067_ba6f5f5833_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11068_371db033a8_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l11069_fc30b7dafd_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l11070_e4c55c4495_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33169_33_d2edb0c2b4(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture5.get()
                        value_44 = _Cell(value_43)
                        return value_30(value_33, value_35, value_37, value_40, value_42, value_44)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33169_33_d2edb0c2b4, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33169_33_d2edb0c2b4), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_45 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c(state, local_t2p_l11649_cf51a7bf44_0, local_t2p_l11650_65086253f8_1, local_t2p_l11651_96affc3718_2, local_t2p_l11652_e4abfa2dcc_3, local_t2p_l11653_77046b753d_4, local_t2p_l11654_28d05c33f6_5, local_t2p_l11655_40bc67873e_6, local_t2p_l11656_f762a27577_7, local_t2p_l11657_0894eaa519_8, local_t2p_l11658_d8d03b72e2_9, local_t2p_l11659_dd1bead2de_10, local_t2p_l11660_62cba2c2f9_11, local_t2p_l11661_6268d295bd_12, local_t2p_l11662_cd76885d86_13, local_t2p_l11663_2bbb5c4e9a_14, local_t2p_l11664_648783ac06_15, local_t2p_l11665_e1ab64f747_16, local_t2p_l11666_c145cac4b9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c = True
    with state._heap.frame(state, (local_t2p_l11649_cf51a7bf44_0, local_t2p_l11650_65086253f8_1, local_t2p_l11651_96affc3718_2, local_t2p_l11652_e4abfa2dcc_3, local_t2p_l11653_77046b753d_4, local_t2p_l11654_28d05c33f6_5, local_t2p_l11655_40bc67873e_6, local_t2p_l11656_f762a27577_7, local_t2p_l11657_0894eaa519_8, local_t2p_l11658_d8d03b72e2_9, local_t2p_l11659_dd1bead2de_10, local_t2p_l11660_62cba2c2f9_11, local_t2p_l11661_6268d295bd_12, local_t2p_l11662_cd76885d86_13, local_t2p_l11663_2bbb5c4e9a_14, local_t2p_l11664_648783ac06_15, local_t2p_l11665_e1ab64f747_16, local_t2p_l11666_c145cac4b9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11666_c145cac4b9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("hints_33916")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11666_c145cac4b9_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l11666_c145cac4b9_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11649_cf51a7bf44_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11650_65086253f8_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11651_96affc3718_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11652_e4abfa2dcc_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11653_77046b753d_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11654_28d05c33f6_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11655_40bc67873e_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11656_f762a27577_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11657_0894eaa519_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11658_d8d03b72e2_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11659_dd1bead2de_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11660_62cba2c2f9_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11661_6268d295bd_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11662_cd76885d86_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11663_2bbb5c4e9a_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l11664_648783ac06_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l11665_e1ab64f747_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33636_34_d3143c8cca(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33636_34_d3143c8cca, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33636_34_d3143c8cca), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_33934____21981fd85c = False
def fn_boot_1_script_src_mjs_t2p_fn_33934____21981fd85c(state, local_t2p_l11676_0c4a4bf05f_0, local_t2p_l11677_67f6f98a4f_1, local_t2p_l11678_064fc88d21_2, local_t2p_l11679_ef59a3ad49_3, local_t2p_l11680_3c167adaac_4, local_t2p_l11681_e239aaa589_5, local_t2p_l11682_36e6c58a0a_6, local_t2p_l11683_6000346399_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_33934____21981fd85c"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_33934____21981fd85c, unit_2a1fc5025fbf, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_33934____21981fd85c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_fn_33934____21981fd85c = True
    with state._heap.frame(state, (local_t2p_l11676_0c4a4bf05f_0, local_t2p_l11677_67f6f98a4f_1, local_t2p_l11678_064fc88d21_2, local_t2p_l11679_ef59a3ad49_3, local_t2p_l11680_3c167adaac_4, local_t2p_l11681_e239aaa589_5, local_t2p_l11682_36e6c58a0a_6, local_t2p_l11683_6000346399_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_9 = local_t2p_l11677_67f6f98a4f_1.get()
                                local_t2p_l11684_e4161c2b5e_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l11684_e4161c2b5e_9)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l11684_e4161c2b5e_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "arriveChunk"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l11685_a4a226eb9c_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l11685_a4a226eb9c_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l11684_e4161c2b5e_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l11685_a4a226eb9c_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l11686_f77d597f57_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l11686_f77d597f57_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l11686_f77d597f57_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l11684_e4161c2b5e_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l11685_a4a226eb9c_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l11678_064fc88d21_2.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l11683_6000346399_7.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l11679_ef59a3ad49_3.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("Set")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_40, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = _Vector([], 0)
                                            local_t2p_l11687_7cfafe4b65_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l11687_7cfafe4b65_44)
                                        value_47 = value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_43, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_33, value_35, value_39, value_50], 4))
                                    local_t2p_l11688_c8c6b9ca04_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l11688_c8c6b9ca04_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_25, value_27, value_29, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                        local_t2p_l11689_09eb6f57a5_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l11689_09eb6f57a5_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l11689_09eb6f57a5_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "catch"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l11690_e45f23bfe7_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l11690_e45f23bfe7_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l11689_09eb6f57a5_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l11690_e45f23bfe7_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l11691_44f6b95c01_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l11691_44f6b95c01_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = local_t2p_l11691_44f6b95c01_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l11689_09eb6f57a5_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l11690_e45f23bfe7_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = _Cell("")
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(0.0)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("()=>void 0")
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(False)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(True)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l11676_0c4a4bf05f_0.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            def value_85(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_34000____5afcd6c16a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_86 = capture0.get()
                                    value_87 = _Cell(value_86)
                                    return value_85(value_87)
                                return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_34000____5afcd6c16a, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_34000____5afcd6c16a), (state, capture0,))
                            value_88 = _roots.keep(value_85(value_84))
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_78, value_79, value_80, value_81, value_82, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _roots.keep(_Vector([value_91], 1))
                            local_t2p_l11692_2e6aec3f81_92 = _roots.bind(_Cell(value_92))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l11692_2e6aec3f81_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_73, value_75, value_77, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
                _roots.operands[0].append(value_98)
                return value_98
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024(state, local_t2p_l11701_a28005bd88_0, local_t2p_l11702_8f802ae770_1, local_t2p_l11703_5aea8ded15_2, local_t2p_l11704_f6fcf697de_3, local_t2p_l11705_f0b19def8c_4, local_t2p_l11706_826f227cfa_5, local_t2p_l11707_4c12ca2fb8_6, local_t2p_l11708_9ab3cd194f_7, local_t2p_l11709_f064a7fe19_8, local_t2p_l11710_2dee60b51e_9, local_t2p_l11711_0ba1c9f665_10, local_t2p_l11712_89ae43fc1d_11, local_t2p_l11713_7745095ed5_12, local_t2p_l11714_2b0401781f_13, local_t2p_l11715_afe7914f99_14, local_t2p_l11716_fb4318c89a_15, local_t2p_l11717_d4bb4db3cf_16, local_t2p_l11718_f3e9a06ce4_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024, unit_8312887ac02f, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024 = True
    with state._heap.frame(state, (local_t2p_l11701_a28005bd88_0, local_t2p_l11702_8f802ae770_1, local_t2p_l11703_5aea8ded15_2, local_t2p_l11704_f6fcf697de_3, local_t2p_l11705_f0b19def8c_4, local_t2p_l11706_826f227cfa_5, local_t2p_l11707_4c12ca2fb8_6, local_t2p_l11708_9ab3cd194f_7, local_t2p_l11709_f064a7fe19_8, local_t2p_l11710_2dee60b51e_9, local_t2p_l11711_0ba1c9f665_10, local_t2p_l11712_89ae43fc1d_11, local_t2p_l11713_7745095ed5_12, local_t2p_l11714_2b0401781f_13, local_t2p_l11715_afe7914f99_14, local_t2p_l11716_fb4318c89a_15, local_t2p_l11717_d4bb4db3cf_16, local_t2p_l11718_f3e9a06ce4_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11718_f3e9a06ce4_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l11718_f3e9a06ce4_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("preload_33665")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l11719_9a2a9e8b33_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l11719_9a2a9e8b33_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l11719_9a2a9e8b33_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "map"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l11720_13c6f5315d_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l11720_13c6f5315d_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l11719_9a2a9e8b33_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l11720_13c6f5315d_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l11721_06b231b1a7_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l11721_06b231b1a7_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l11721_06b231b1a7_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l11719_9a2a9e8b33_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l11720_13c6f5315d_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = _Cell("")
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(1.0)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("hinted=>this.arriveChunk(ownerId,hinted,generation,new Set).catch(()=>void 0)")
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(False)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l11701_a28005bd88_0.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l11718_f3e9a06ce4_17.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l11718_f3e9a06ce4_17.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("ownerId_33648")
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l11718_f3e9a06ce4_17.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("generation_33798")
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_62, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            def value_66(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_33934____9f33448f28(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_67 = capture0.get()
                                    value_68 = _Cell(value_67)
                                    value_69 = capture1.get()
                                    value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                                    value_71 = _Cell(value_70)
                                    value_72 = capture2.get()
                                    value_73 = _Cell(value_72)
                                    value_74 = capture3.get()
                                    value_75 = _Cell(value_74)
                                    return value_66(value_68, value_71, value_73, value_75)
                                return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_33934____9f33448f28, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_33934____9f33448f28), (state, capture0, capture1, capture2, capture3,))
                            value_76 = _roots.keep(value_66(value_51, value_55, value_60, value_65))
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_45, value_46, value_47, value_48, value_49, value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _roots.keep(_Vector([value_79], 1))
                            local_t2p_l11722_b2d86d8b87_80 = _roots.bind(_Cell(value_80))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_82 = _roots.keep(local_t2p_l11722_b2d86d8b87_80)
                        value_83 = value_82
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_40, value_42, value_44, value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = value_85
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l11718_f3e9a06ce4_17.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l11701_a28005bd88_0.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l11702_8f802ae770_1.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l11703_5aea8ded15_2.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l11704_f6fcf697de_3.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l11705_f0b19def8c_4.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l11706_826f227cfa_5.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l11707_4c12ca2fb8_6.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l11708_9ab3cd194f_7.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l11709_f064a7fe19_8.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l11710_2dee60b51e_9.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l11711_0ba1c9f665_10.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l11712_89ae43fc1d_11.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l11713_7745095ed5_12.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l11714_2b0401781f_13.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l11715_afe7914f99_14.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l11716_fb4318c89a_15.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l11717_d4bb4db3cf_16.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                def value_125(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_126 = capture0.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture1.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture2.get()
                        value_131 = _Cell(value_130)
                        value_132 = capture3.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture4.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture5.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture6.get()
                        value_139 = _Cell(value_138)
                        value_140 = capture7.get()
                        value_141 = _Cell(value_140)
                        value_142 = capture8.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture9.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture10.get()
                        value_147 = _Cell(value_146)
                        value_148 = capture11.get()
                        value_149 = _Cell(value_148)
                        value_150 = capture12.get()
                        value_151 = _Cell(value_150)
                        value_152 = capture13.get()
                        value_153 = _Cell(value_152)
                        value_154 = capture14.get()
                        value_155 = _Cell(value_154)
                        value_156 = capture15.get()
                        value_157 = _Cell(value_156)
                        value_158 = capture16.get()
                        value_159 = _Cell(value_158)
                        return value_125(value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141, value_143, value_145, value_147, value_149, value_151, value_153, value_155, value_157, value_159)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_33636_33_aed488085c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_160 = _roots.keep(value_125(value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124))
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_90, value_161)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974(state, local_t2p_l11723_1d3e6ddc8a_0, local_t2p_l11724_9b41cf308d_1, local_t2p_l11725_06ad813773_2, local_t2p_l11726_4dd9ccccfb_3, local_t2p_l11727_f41c8909a4_4, local_t2p_l11728_7e00c6aec0_5, local_t2p_l11729_facd943ea9_6, local_t2p_l11730_0c7c173307_7, local_t2p_l11731_b30da77eea_8, local_t2p_l11732_67b23649ca_9, local_t2p_l11733_a3f3d8d4c0_10, local_t2p_l11734_758109556e_11, local_t2p_l11735_9ac09ed33f_12, local_t2p_l11736_096a68ef96_13, local_t2p_l11737_05a4e575a6_14, local_t2p_l11738_729b9bb760_15, local_t2p_l11739_589a7a1eea_16, local_t2p_l11740_5204d19faf_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974 = True
    with state._heap.frame(state, (local_t2p_l11723_1d3e6ddc8a_0, local_t2p_l11724_9b41cf308d_1, local_t2p_l11725_06ad813773_2, local_t2p_l11726_4dd9ccccfb_3, local_t2p_l11727_f41c8909a4_4, local_t2p_l11728_7e00c6aec0_5, local_t2p_l11729_facd943ea9_6, local_t2p_l11730_0c7c173307_7, local_t2p_l11731_b30da77eea_8, local_t2p_l11732_67b23649ca_9, local_t2p_l11733_a3f3d8d4c0_10, local_t2p_l11734_758109556e_11, local_t2p_l11735_9ac09ed33f_12, local_t2p_l11736_096a68ef96_13, local_t2p_l11737_05a4e575a6_14, local_t2p_l11738_729b9bb760_15, local_t2p_l11739_589a7a1eea_16, local_t2p_l11740_5204d19faf_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11740_5204d19faf_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("arrival_33848")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11740_5204d19faf_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l11740_5204d19faf_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11723_1d3e6ddc8a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11724_9b41cf308d_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11725_06ad813773_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11726_4dd9ccccfb_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11727_f41c8909a4_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11728_7e00c6aec0_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11729_facd943ea9_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11730_0c7c173307_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11731_b30da77eea_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11732_67b23649ca_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11733_a3f3d8d4c0_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11734_758109556e_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11735_9ac09ed33f_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11736_096a68ef96_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11737_05a4e575a6_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l11738_729b9bb760_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l11739_589a7a1eea_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_33636_33_934b052024), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_a1af69b816 = False
def fn_boot_1_script_src_mjs_t2p_async_35055_35_a1af69b816(state, local_t2p_l12177_cbbecb8161_0, local_t2p_l12178_585d4753b1_1, local_t2p_l12179_6f984a48cb_2, local_t2p_l12180_22121eb089_3, local_t2p_l12181_f8d6208889_4, local_t2p_l12182_118cd9f5a1_5, local_t2p_l12183_47b2c09131_6, local_t2p_l12184_7bfbbbde7e_7, local_t2p_l12185_23123eac57_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35055_35_a1af69b816"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_a1af69b816, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_a1af69b816:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_a1af69b816 = True
    with state._heap.frame(state, (local_t2p_l12177_cbbecb8161_0, local_t2p_l12178_585d4753b1_1, local_t2p_l12179_6f984a48cb_2, local_t2p_l12180_22121eb089_3, local_t2p_l12181_f8d6208889_4, local_t2p_l12182_118cd9f5a1_5, local_t2p_l12183_47b2c09131_6, local_t2p_l12184_7bfbbbde7e_7, local_t2p_l12185_23123eac57_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12185_23123eac57_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12177_cbbecb8161_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l12178_585d4753b1_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l12179_6f984a48cb_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l12180_22121eb089_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12181_f8d6208889_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12182_118cd9f5a1_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l12183_47b2c09131_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l12184_7bfbbbde7e_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35055_35_e010f80e3c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture6.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture7.get()
                        value_45 = _Cell(value_44)
                        return value_28(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35055_35_e010f80e3c, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35055_35_e010f80e3c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_46 = _roots.keep(value_28(value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_47)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524(state, local_t2p_l12431_e83cb0cf06_0, local_t2p_l12432_b8973b5d58_1, local_t2p_l12433_a1bbe29c70_2, local_t2p_l12434_6ca6f93841_3, local_t2p_l12435_e9c0769f36_4, local_t2p_l12436_b9d79a5c19_5, local_t2p_l12437_5a3f726520_6, local_t2p_l12438_393f4764df_7, local_t2p_l12439_9655582107_8, local_t2p_l12440_7f160c68da_9, local_t2p_l12441_7cd8a1a8d6_10, local_t2p_l12442_2173a4d045_11, local_t2p_l12443_3f6f5d82b0_12, local_t2p_l12444_925e7fdf58_13, local_t2p_l12445_cfc0cbe59e_14, local_t2p_l12446_202e5cef86_15, local_t2p_l12447_ca7dc6d30a_16, local_t2p_l12448_8e60ccfc2d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524, unit_58ae29564c0d, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524 = True
    with state._heap.frame(state, (local_t2p_l12431_e83cb0cf06_0, local_t2p_l12432_b8973b5d58_1, local_t2p_l12433_a1bbe29c70_2, local_t2p_l12434_6ca6f93841_3, local_t2p_l12435_e9c0769f36_4, local_t2p_l12436_b9d79a5c19_5, local_t2p_l12437_5a3f726520_6, local_t2p_l12438_393f4764df_7, local_t2p_l12439_9655582107_8, local_t2p_l12440_7f160c68da_9, local_t2p_l12441_7cd8a1a8d6_10, local_t2p_l12442_2173a4d045_11, local_t2p_l12443_3f6f5d82b0_12, local_t2p_l12444_925e7fdf58_13, local_t2p_l12445_cfc0cbe59e_14, local_t2p_l12446_202e5cef86_15, local_t2p_l12447_ca7dc6d30a_16, local_t2p_l12448_8e60ccfc2d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12448_8e60ccfc2d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l12448_8e60ccfc2d_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l12431_e83cb0cf06_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l12432_b8973b5d58_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l12433_a1bbe29c70_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12434_6ca6f93841_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l12435_e9c0769f36_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l12436_b9d79a5c19_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l12437_5a3f726520_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l12438_393f4764df_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l12439_9655582107_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l12440_7f160c68da_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l12441_7cd8a1a8d6_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l12442_2173a4d045_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l12443_3f6f5d82b0_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l12444_925e7fdf58_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l12445_cfc0cbe59e_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l12446_202e5cef86_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l12447_ca7dc6d30a_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_4f686c9c39(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_4f686c9c39, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_4f686c9c39), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l12448_8e60ccfc2d_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l12431_e83cb0cf06_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l12432_b8973b5d58_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l12433_a1bbe29c70_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l12434_6ca6f93841_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l12435_e9c0769f36_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l12436_b9d79a5c19_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l12437_5a3f726520_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l12438_393f4764df_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l12439_9655582107_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l12440_7f160c68da_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l12441_7cd8a1a8d6_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l12442_2173a4d045_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l12443_3f6f5d82b0_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l12444_925e7fdf58_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l12445_cfc0cbe59e_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l12446_202e5cef86_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l12447_ca7dc6d30a_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_34213_34_d24ad8a33a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_34213_34_d24ad8a33a, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_34213_34_d24ad8a33a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6129c1710f = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_6129c1710f(state, local_t2p_l12511_9ba1f07cc2_0, local_t2p_l12512_704c5c4d85_1, local_t2p_l12513_9856f23610_2, local_t2p_l12514_0bf6ac9d74_3, local_t2p_l12515_a5f3606f24_4, local_t2p_l12516_d1930e1970_5, local_t2p_l12517_0b49a55b83_6, local_t2p_l12518_5c829ef338_7, local_t2p_l12519_724e4ea676_8, local_t2p_l12520_d405b1efca_9, local_t2p_l12521_c9f98cd284_10, local_t2p_l12522_3991196c40_11, local_t2p_l12523_a84478c109_12, local_t2p_l12524_380c245f73_13, local_t2p_l12525_b4e7658aef_14, local_t2p_l12526_692c34281f_15, local_t2p_l12527_1d404329b6_16, local_t2p_l12528_f4efed463f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_6129c1710f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6129c1710f, unit_2a1fc5025fbf, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6129c1710f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6129c1710f = True
    with state._heap.frame(state, (local_t2p_l12511_9ba1f07cc2_0, local_t2p_l12512_704c5c4d85_1, local_t2p_l12513_9856f23610_2, local_t2p_l12514_0bf6ac9d74_3, local_t2p_l12515_a5f3606f24_4, local_t2p_l12516_d1930e1970_5, local_t2p_l12517_0b49a55b83_6, local_t2p_l12518_5c829ef338_7, local_t2p_l12519_724e4ea676_8, local_t2p_l12520_d405b1efca_9, local_t2p_l12521_c9f98cd284_10, local_t2p_l12522_3991196c40_11, local_t2p_l12523_a84478c109_12, local_t2p_l12524_380c245f73_13, local_t2p_l12525_b4e7658aef_14, local_t2p_l12526_692c34281f_15, local_t2p_l12527_1d404329b6_16, local_t2p_l12528_f4efed463f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12528_f4efed463f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l12528_f4efed463f_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l12511_9ba1f07cc2_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l12512_704c5c4d85_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l12513_9856f23610_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12514_0bf6ac9d74_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l12515_a5f3606f24_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l12516_d1930e1970_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l12517_0b49a55b83_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l12518_5c829ef338_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l12519_724e4ea676_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l12520_d405b1efca_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l12521_c9f98cd284_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l12522_3991196c40_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l12523_a84478c109_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l12524_380c245f73_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l12525_b4e7658aef_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l12526_692c34281f_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l12527_1d404329b6_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_ee4435b58a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_ee4435b58a, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_ee4435b58a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l12528_f4efed463f_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l12511_9ba1f07cc2_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l12512_704c5c4d85_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l12513_9856f23610_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l12514_0bf6ac9d74_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l12515_a5f3606f24_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l12516_d1930e1970_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l12517_0b49a55b83_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l12518_5c829ef338_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l12519_724e4ea676_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l12520_d405b1efca_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l12521_c9f98cd284_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l12522_3991196c40_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l12523_a84478c109_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l12524_380c245f73_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l12525_b4e7658aef_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l12526_692c34281f_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l12527_1d404329b6_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_9cd92b107c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_9cd92b107c, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_9cd92b107c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_1546d97637 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_1546d97637(state, local_t2p_l13094_a1e2f331a9_0, local_t2p_l13095_d1fec537fd_1, local_t2p_l13096_2f8dd4bc48_2, local_t2p_l13097_f193a8542c_3, local_t2p_l13098_08211d7d0c_4, local_t2p_l13099_907a69b10f_5, local_t2p_l13100_6d44ae87b8_6, local_t2p_l13101_fd51626161_7, local_t2p_l13102_a41b04a963_8, local_t2p_l13103_ef6b1e97f0_9, local_t2p_l13104_18a56980ce_10, local_t2p_l13105_4873af482d_11, local_t2p_l13106_b2673ab4e4_12, local_t2p_l13107_b333ab441f_13, local_t2p_l13108_619cef4c0d_14, local_t2p_l13109_04f8438d7f_15, local_t2p_l13110_f3b471f6bd_16, local_t2p_l13111_2e2f1d9b40_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_1546d97637"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_1546d97637, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_1546d97637:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_1546d97637 = True
    with state._heap.frame(state, (local_t2p_l13094_a1e2f331a9_0, local_t2p_l13095_d1fec537fd_1, local_t2p_l13096_2f8dd4bc48_2, local_t2p_l13097_f193a8542c_3, local_t2p_l13098_08211d7d0c_4, local_t2p_l13099_907a69b10f_5, local_t2p_l13100_6d44ae87b8_6, local_t2p_l13101_fd51626161_7, local_t2p_l13102_a41b04a963_8, local_t2p_l13103_ef6b1e97f0_9, local_t2p_l13104_18a56980ce_10, local_t2p_l13105_4873af482d_11, local_t2p_l13106_b2673ab4e4_12, local_t2p_l13107_b333ab441f_13, local_t2p_l13108_619cef4c0d_14, local_t2p_l13109_04f8438d7f_15, local_t2p_l13110_f3b471f6bd_16, local_t2p_l13111_2e2f1d9b40_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13111_2e2f1d9b40_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13111_2e2f1d9b40_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:34233:34241:parameterInput")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l13111_2e2f1d9b40_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13094_a1e2f331a9_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13095_d1fec537fd_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13096_2f8dd4bc48_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13097_f193a8542c_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13098_08211d7d0c_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13099_907a69b10f_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13100_6d44ae87b8_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13101_fd51626161_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13102_a41b04a963_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13103_ef6b1e97f0_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13104_18a56980ce_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13105_4873af482d_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13106_b2673ab4e4_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13107_b333ab441f_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13108_619cef4c0d_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13109_04f8438d7f_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13110_f3b471f6bd_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_0caba2464a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_0caba2464a, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_0caba2464a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_7a6ffc5cc2 = False
def fn_boot_1_script_src_mjs_t2p_async_35315_35_7a6ffc5cc2(state, local_t2p_l13250_7bde77841f_0, local_t2p_l13251_41253cb616_1, local_t2p_l13252_7ba8aab399_2, local_t2p_l13253_b0f9de3c1a_3, local_t2p_l13254_f492b81c59_4, local_t2p_l13255_e6d70fa38c_5, local_t2p_l13256_063a01ade4_6, local_t2p_l13257_4a62fcbe25_7, local_t2p_l13258_ac1dc63c4b_8, local_t2p_l13259_c65056179b_9, local_t2p_l13260_d21c41617c_10, local_t2p_l13261_3f481351eb_11, local_t2p_l13262_f083c080c1_12, local_t2p_l13263_ded7ab5c33_13, local_t2p_l13264_38aba6b3fd_14, local_t2p_l13265_d543e8b5b7_15, local_t2p_l13266_256ad9e2d7_16, local_t2p_l13267_cc343e080b_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35315_35_7a6ffc5cc2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_7a6ffc5cc2, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_7a6ffc5cc2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_7a6ffc5cc2 = True
    with state._heap.frame(state, (local_t2p_l13250_7bde77841f_0, local_t2p_l13251_41253cb616_1, local_t2p_l13252_7ba8aab399_2, local_t2p_l13253_b0f9de3c1a_3, local_t2p_l13254_f492b81c59_4, local_t2p_l13255_e6d70fa38c_5, local_t2p_l13256_063a01ade4_6, local_t2p_l13257_4a62fcbe25_7, local_t2p_l13258_ac1dc63c4b_8, local_t2p_l13259_c65056179b_9, local_t2p_l13260_d21c41617c_10, local_t2p_l13261_3f481351eb_11, local_t2p_l13262_f083c080c1_12, local_t2p_l13263_ded7ab5c33_13, local_t2p_l13264_38aba6b3fd_14, local_t2p_l13265_d543e8b5b7_15, local_t2p_l13266_256ad9e2d7_16, local_t2p_l13267_cc343e080b_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13267_cc343e080b_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("visited_35364")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13267_cc343e080b_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l13267_cc343e080b_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13250_7bde77841f_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13251_41253cb616_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13252_7ba8aab399_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13253_b0f9de3c1a_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13254_f492b81c59_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13255_e6d70fa38c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13256_063a01ade4_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13257_4a62fcbe25_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13258_ac1dc63c4b_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13259_c65056179b_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13260_d21c41617c_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13261_3f481351eb_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13262_f083c080c1_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13263_ded7ab5c33_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13264_38aba6b3fd_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13265_d543e8b5b7_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13266_256ad9e2d7_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35315_35_2efffe916f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35315_35_2efffe916f, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35315_35_2efffe916f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6(state, local_t2p_l13677_2e1250e72f_0, local_t2p_l13678_29f94f1f7f_1, local_t2p_l13679_ac64fe8e3c_2, local_t2p_l13680_69496b7f82_3, local_t2p_l13681_1c8682cdea_4, local_t2p_l13682_83fdcc6e86_5, local_t2p_l13683_819d792b32_6, local_t2p_l13684_77d8224035_7, local_t2p_l13685_b5bd68cee5_8, local_t2p_l13686_92f5add161_9, local_t2p_l13687_e00a2cd74d_10, local_t2p_l13688_c1ad958754_11, local_t2p_l13689_628808e3f6_12, local_t2p_l13690_354e89af5d_13, local_t2p_l13691_97c18618d6_14, local_t2p_l13692_57b9e43f5c_15, local_t2p_l13693_fbc544edfa_16, local_t2p_l13694_50b6883dea_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6, unit_969820d42421, unit_a28d0c353178, unit_a3f5c78ce292, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6 = True
    with state._heap.frame(state, (local_t2p_l13677_2e1250e72f_0, local_t2p_l13678_29f94f1f7f_1, local_t2p_l13679_ac64fe8e3c_2, local_t2p_l13680_69496b7f82_3, local_t2p_l13681_1c8682cdea_4, local_t2p_l13682_83fdcc6e86_5, local_t2p_l13683_819d792b32_6, local_t2p_l13684_77d8224035_7, local_t2p_l13685_b5bd68cee5_8, local_t2p_l13686_92f5add161_9, local_t2p_l13687_e00a2cd74d_10, local_t2p_l13688_c1ad958754_11, local_t2p_l13689_628808e3f6_12, local_t2p_l13690_354e89af5d_13, local_t2p_l13691_97c18618d6_14, local_t2p_l13692_57b9e43f5c_15, local_t2p_l13693_fbc544edfa_16, local_t2p_l13694_50b6883dea_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13694_50b6883dea_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l13694_50b6883dea_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l13677_2e1250e72f_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l13678_29f94f1f7f_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l13679_ac64fe8e3c_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l13680_69496b7f82_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l13681_1c8682cdea_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l13682_83fdcc6e86_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l13683_819d792b32_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l13684_77d8224035_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l13685_b5bd68cee5_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l13686_92f5add161_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l13687_e00a2cd74d_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l13688_c1ad958754_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l13689_628808e3f6_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l13690_354e89af5d_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l13691_97c18618d6_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l13692_57b9e43f5c_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l13693_fbc544edfa_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l13694_50b6883dea_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l13677_2e1250e72f_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l13678_29f94f1f7f_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l13679_ac64fe8e3c_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l13680_69496b7f82_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l13681_1c8682cdea_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l13682_83fdcc6e86_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l13683_819d792b32_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l13684_77d8224035_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l13685_b5bd68cee5_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l13686_92f5add161_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l13687_e00a2cd74d_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l13688_c1ad958754_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l13689_628808e3f6_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l13690_354e89af5d_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l13691_97c18618d6_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l13692_57b9e43f5c_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l13693_fbc544edfa_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_36_ced7a76d9e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_36_ced7a76d9e, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_36_ced7a76d9e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1(state, local_t2p_l13758_1bee5820ab_0, local_t2p_l13759_e4628a36dd_1, local_t2p_l13760_fbd08dee90_2, local_t2p_l13761_f82254339c_3, local_t2p_l13762_146806a83b_4, local_t2p_l13763_5c2da744d7_5, local_t2p_l13764_6e25fad207_6, local_t2p_l13765_24caed1e89_7, local_t2p_l13766_61e3f90312_8, local_t2p_l13767_6538c51907_9, local_t2p_l13768_0490bb9f18_10, local_t2p_l13769_5f1ef56612_11, local_t2p_l13770_0fbabdf1fd_12, local_t2p_l13771_69464d719c_13, local_t2p_l13772_5d6d35ceaf_14, local_t2p_l13773_29095eaf9b_15, local_t2p_l13774_17df498beb_16, local_t2p_l13775_5bb4317826_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1, unit_35b2ee1751ba, unit_51fda80c043a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1 = True
    with state._heap.frame(state, (local_t2p_l13758_1bee5820ab_0, local_t2p_l13759_e4628a36dd_1, local_t2p_l13760_fbd08dee90_2, local_t2p_l13761_f82254339c_3, local_t2p_l13762_146806a83b_4, local_t2p_l13763_5c2da744d7_5, local_t2p_l13764_6e25fad207_6, local_t2p_l13765_24caed1e89_7, local_t2p_l13766_61e3f90312_8, local_t2p_l13767_6538c51907_9, local_t2p_l13768_0490bb9f18_10, local_t2p_l13769_5f1ef56612_11, local_t2p_l13770_0fbabdf1fd_12, local_t2p_l13771_69464d719c_13, local_t2p_l13772_5d6d35ceaf_14, local_t2p_l13773_29095eaf9b_15, local_t2p_l13774_17df498beb_16, local_t2p_l13775_5bb4317826_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13775_5bb4317826_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13775_5bb4317826_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("row_36075")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = 0.0
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_25, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l13775_5bb4317826_17.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l13758_1bee5820ab_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l13759_e4628a36dd_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l13760_fbd08dee90_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l13761_f82254339c_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l13762_146806a83b_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l13763_5c2da744d7_5.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l13764_6e25fad207_6.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l13765_24caed1e89_7.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l13766_61e3f90312_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l13767_6538c51907_9.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l13768_0490bb9f18_10.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l13769_5f1ef56612_11.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l13770_0fbabdf1fd_12.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l13771_69464d719c_13.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l13772_5d6d35ceaf_14.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l13773_29095eaf9b_15.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l13774_17df498beb_16.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35927_36_61c094d1b7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture2.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture3.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture4.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture5.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture6.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture7.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture8.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture9.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture10.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture11.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture12.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture13.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture14.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture15.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture16.get()
                        value_106 = _Cell(value_105)
                        return value_72(value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35927_36_61c094d1b7, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35927_36_61c094d1b7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_107 = _roots.keep(value_72(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71))
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_108)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94(state, local_t2p_l13906_e833d8d5b6_0, local_t2p_l13907_6a7b3ae43c_1, local_t2p_l13908_66b31f4a6d_2, local_t2p_l13909_249681becd_3, local_t2p_l13910_ced7b1413d_4, local_t2p_l13911_439cc79a38_5, local_t2p_l13912_5b44858601_6, local_t2p_l13913_bee5dd1b14_7, local_t2p_l13914_0015d9b2a3_8, local_t2p_l13915_41038804c8_9, local_t2p_l13916_6b1d8905cf_10, local_t2p_l13917_d04b4fdaa3_11, local_t2p_l13918_b3776c44ad_12, local_t2p_l13919_63bdc196f6_13, local_t2p_l13920_b58cad3c17_14, local_t2p_l13921_c067921093_15, local_t2p_l13922_2ee32ec90c_16, local_t2p_l13923_187699ec8d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94, unit_2a1fc5025fbf, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94 = True
    with state._heap.frame(state, (local_t2p_l13906_e833d8d5b6_0, local_t2p_l13907_6a7b3ae43c_1, local_t2p_l13908_66b31f4a6d_2, local_t2p_l13909_249681becd_3, local_t2p_l13910_ced7b1413d_4, local_t2p_l13911_439cc79a38_5, local_t2p_l13912_5b44858601_6, local_t2p_l13913_bee5dd1b14_7, local_t2p_l13914_0015d9b2a3_8, local_t2p_l13915_41038804c8_9, local_t2p_l13916_6b1d8905cf_10, local_t2p_l13917_d04b4fdaa3_11, local_t2p_l13918_b3776c44ad_12, local_t2p_l13919_63bdc196f6_13, local_t2p_l13920_b58cad3c17_14, local_t2p_l13921_c067921093_15, local_t2p_l13922_2ee32ec90c_16, local_t2p_l13923_187699ec8d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13923_187699ec8d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l13923_187699ec8d_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("loadCache")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l13924_c0dd5f07e2_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l13924_c0dd5f07e2_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l13924_c0dd5f07e2_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "get"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l13925_3f4afa16ab_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l13925_3f4afa16ab_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l13924_c0dd5f07e2_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l13925_3f4afa16ab_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l13926_df63676a82_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l13926_df63676a82_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l13926_df63676a82_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l13924_c0dd5f07e2_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l13925_3f4afa16ab_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l13923_187699ec8d_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_35951")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l13927_fe77837865_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l13927_fe77837865_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_42, value_44, value_46, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l13923_187699ec8d_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l13906_e833d8d5b6_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l13907_6a7b3ae43c_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l13908_66b31f4a6d_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l13909_249681becd_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l13910_ced7b1413d_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l13911_439cc79a38_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l13912_5b44858601_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l13913_bee5dd1b14_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l13914_0015d9b2a3_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l13915_41038804c8_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l13916_6b1d8905cf_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l13917_d04b4fdaa3_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l13918_b3776c44ad_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l13919_63bdc196f6_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l13920_b58cad3c17_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l13921_c067921093_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l13922_2ee32ec90c_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35927_35_efb5199cfb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture7.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture8.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture9.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture10.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture11.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture12.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture13.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture14.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture15.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture16.get()
                        value_131 = _Cell(value_130)
                        return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35927_35_efb5199cfb, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35927_35_efb5199cfb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_132 = _roots.keep(value_97(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_133)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_c6d96afcd9 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_35_c6d96afcd9(state, local_t2p_l13928_2ec4367e87_0, local_t2p_l13929_e0fc926fd6_1, local_t2p_l13930_7bdb89378f_2, local_t2p_l13931_21b80c38e2_3, local_t2p_l13932_88242b6a68_4, local_t2p_l13933_d335c8f1e9_5, local_t2p_l13934_b8cb1a7f4b_6, local_t2p_l13935_ed1a641b6f_7, local_t2p_l13936_94d331eb2e_8, local_t2p_l13937_d9b53e2a55_9, local_t2p_l13938_3b344b613f_10, local_t2p_l13939_3e8bdb51ce_11, local_t2p_l13940_46e22a01b5_12, local_t2p_l13941_997174b3ce_13, local_t2p_l13942_1aaebcafd2_14, local_t2p_l13943_f1e087d449_15, local_t2p_l13944_b7dd31ae16_16, local_t2p_l13945_d0570d292f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_35_c6d96afcd9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_c6d96afcd9, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_c6d96afcd9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_c6d96afcd9 = True
    with state._heap.frame(state, (local_t2p_l13928_2ec4367e87_0, local_t2p_l13929_e0fc926fd6_1, local_t2p_l13930_7bdb89378f_2, local_t2p_l13931_21b80c38e2_3, local_t2p_l13932_88242b6a68_4, local_t2p_l13933_d335c8f1e9_5, local_t2p_l13934_b8cb1a7f4b_6, local_t2p_l13935_ed1a641b6f_7, local_t2p_l13936_94d331eb2e_8, local_t2p_l13937_d9b53e2a55_9, local_t2p_l13938_3b344b613f_10, local_t2p_l13939_3e8bdb51ce_11, local_t2p_l13940_46e22a01b5_12, local_t2p_l13941_997174b3ce_13, local_t2p_l13942_1aaebcafd2_14, local_t2p_l13943_f1e087d449_15, local_t2p_l13944_b7dd31ae16_16, local_t2p_l13945_d0570d292f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13945_d0570d292f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("id_35951")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13945_d0570d292f_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l13945_d0570d292f_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13928_2ec4367e87_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13929_e0fc926fd6_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13930_7bdb89378f_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13931_21b80c38e2_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13932_88242b6a68_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13933_d335c8f1e9_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13934_b8cb1a7f4b_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13935_ed1a641b6f_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13936_94d331eb2e_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13937_d9b53e2a55_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13938_3b344b613f_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13939_3e8bdb51ce_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13940_46e22a01b5_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13941_997174b3ce_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13942_1aaebcafd2_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13943_f1e087d449_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13944_b7dd31ae16_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_35927_36_65f3c3ba94), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_3_db8117d1b9 = False
def fn_boot_1_script_src_mjs_t2p_async_method_3_db8117d1b9(state, local_t2p_l14022_5640af7287_0, local_t2p_l14023_2732669317_1, local_t2p_l14024_33faf90e33_2, local_t2p_l14025_7a83b49c6b_3, local_t2p_l14026_d30bc750dc_4, local_t2p_l14027_38bba5a2a6_5, local_t2p_l14028_25807f33b3_6, local_t2p_l14029_b3c228cf91_7, local_t2p_l14030_ee73fdfe2c_8, local_t2p_l14031_23e621b1bd_9, local_t2p_l14032_1f2bc4be92_10, local_t2p_l14033_62232919c9_11, local_t2p_l14034_5b2dce92b2_12, local_t2p_l14035_570a090462_13, local_t2p_l14036_990d3f0b1f_14, local_t2p_l14037_f451428ccc_15, local_t2p_l14038_1427da80e3_16, local_t2p_l14039_22b5471aff_17, local_t2p_l14040_17d30d3129_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_3_db8117d1b9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_db8117d1b9, unit_4d89f1d7a209, unit_969820d42421, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_db8117d1b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_db8117d1b9 = True
    with state._heap.frame(state, (local_t2p_l14022_5640af7287_0, local_t2p_l14023_2732669317_1, local_t2p_l14024_33faf90e33_2, local_t2p_l14025_7a83b49c6b_3, local_t2p_l14026_d30bc750dc_4, local_t2p_l14027_38bba5a2a6_5, local_t2p_l14028_25807f33b3_6, local_t2p_l14029_b3c228cf91_7, local_t2p_l14030_ee73fdfe2c_8, local_t2p_l14031_23e621b1bd_9, local_t2p_l14032_1f2bc4be92_10, local_t2p_l14033_62232919c9_11, local_t2p_l14034_5b2dce92b2_12, local_t2p_l14035_570a090462_13, local_t2p_l14036_990d3f0b1f_14, local_t2p_l14037_f451428ccc_15, local_t2p_l14038_1427da80e3_16, local_t2p_l14039_22b5471aff_17, local_t2p_l14040_17d30d3129_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l14039_22b5471aff_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l14040_17d30d3129_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l14041_48fc686236_24 = value_24
                _roots.scopes[-1].append(local_t2p_l14041_48fc686236_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l14041_48fc686236_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:35934:35943:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l14040_17d30d3129_18.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_29, value_30, value_35)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l14041_48fc686236_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("specifier_35934")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("specifier")
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(True)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_38, value_39, value_40, value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l14041_48fc686236_24
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l14022_5640af7287_0.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l14023_2732669317_1.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l14024_33faf90e33_2.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l14025_7a83b49c6b_3.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l14026_d30bc750dc_4.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l14027_38bba5a2a6_5.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l14028_25807f33b3_6.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l14029_b3c228cf91_7.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l14030_ee73fdfe2c_8.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l14031_23e621b1bd_9.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l14032_1f2bc4be92_10.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l14033_62232919c9_11.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l14034_5b2dce92b2_12.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l14035_570a090462_13.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l14036_990d3f0b1f_14.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l14037_f451428ccc_15.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l14038_1427da80e3_16.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                                def clone():
                                    value_80 = capture0.get()
                                    value_81 = _Cell(value_80)
                                    value_82 = capture1.get()
                                    value_83 = _Cell(value_82)
                                    value_84 = capture2.get()
                                    value_85 = _Cell(value_84)
                                    value_86 = capture3.get()
                                    value_87 = _Cell(value_86)
                                    value_88 = capture4.get()
                                    value_89 = _Cell(value_88)
                                    value_90 = capture5.get()
                                    value_91 = _Cell(value_90)
                                    value_92 = capture6.get()
                                    value_93 = _Cell(value_92)
                                    value_94 = capture7.get()
                                    value_95 = _Cell(value_94)
                                    value_96 = capture8.get()
                                    value_97 = _Cell(value_96)
                                    value_98 = capture9.get()
                                    value_99 = _Cell(value_98)
                                    value_100 = capture10.get()
                                    value_101 = _Cell(value_100)
                                    value_102 = capture11.get()
                                    value_103 = _Cell(value_102)
                                    value_104 = capture12.get()
                                    value_105 = _Cell(value_104)
                                    value_106 = capture13.get()
                                    value_107 = _Cell(value_106)
                                    value_108 = capture14.get()
                                    value_109 = _Cell(value_108)
                                    value_110 = capture15.get()
                                    value_111 = _Cell(value_110)
                                    value_112 = capture16.get()
                                    value_113 = _Cell(value_112)
                                    return value_79(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                                return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                            value_114 = _roots.keep(value_79(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78))
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_44, value_115)
                            _stmt_stack[-1].append(value_116)
                            raise _Return(value_116)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_27:
                        if value_27.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l14042_44f3613247_116 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l14041_48fc686236_24
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l14042_44f3613247_116.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_119, value_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l14041_48fc686236_24
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    raise _Return(value_125)
                                except (_Return, _Thrown) as _stmt_error:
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
                            pass
                    except BaseException as value_27:
                        value_26 = value_27
                if value_26 is not None:
                    raise value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_36826____ceaa9d9802 = False
def fn_boot_1_script_src_mjs_t2p_fn_36826____ceaa9d9802(state, local_t2p_l14079_5883932959_0, local_t2p_l14080_ed8c21d643_1, local_t2p_l14081_7d139ef077_2, local_t2p_l14082_2afeacd6de_3, local_t2p_l14083_830b669902_4, local_t2p_l14084_991bb2a4a9_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_36826____ceaa9d9802"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_36826____ceaa9d9802, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_36826____ceaa9d9802:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_fn_36826____ceaa9d9802 = True
    with state._heap.frame(state, (local_t2p_l14079_5883932959_0, local_t2p_l14080_ed8c21d643_1, local_t2p_l14081_7d139ef077_2, local_t2p_l14082_2afeacd6de_3, local_t2p_l14083_830b669902_4, local_t2p_l14084_991bb2a4a9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l14080_ed8c21d643_1.get()
                        local_t2p_l14085_72be774dee_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l14085_72be774dee_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l14085_72be774dee_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "arriveGraphRow"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l14086_2b282e64a1_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l14086_2b282e64a1_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l14085_72be774dee_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l14086_2b282e64a1_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l14087_b581492baa_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l14087_b581492baa_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l14087_b581492baa_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l14085_72be774dee_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l14086_2b282e64a1_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l14081_7d139ef077_2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_31], 1))
                            local_t2p_l14088_b9d9d1c5ca_32 = _roots.bind(_Cell(value_32))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l14088_b9d9d1c5ca_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_23, value_25, value_27, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_6f303b36d1 = False
def fn_boot_1_script_src_mjs_t2p_async_36500_36_6f303b36d1(state, local_t2p_l14173_bde726c18f_0, local_t2p_l14174_061acae868_1, local_t2p_l14175_b87644f682_2, local_t2p_l14176_8516813fe4_3, local_t2p_l14177_fa3d7a9437_4, local_t2p_l14178_c2ae15c976_5, local_t2p_l14179_21f4c2e4ce_6, local_t2p_l14180_99fbb1d439_7, local_t2p_l14181_2638bf386a_8, local_t2p_l14182_52da97f325_9, local_t2p_l14183_0bc6ef61bb_10, local_t2p_l14184_e4cea56cc9_11, local_t2p_l14185_052812cce0_12, local_t2p_l14186_94ef5b3527_13, local_t2p_l14187_4b548a8a42_14, local_t2p_l14188_f0cb637260_15, local_t2p_l14189_c0a4e641ba_16, local_t2p_l14190_62a22cedac_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36500_36_6f303b36d1"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_6f303b36d1, unit_51fda80c043a, unit_757fa30fdc3a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_6f303b36d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_6f303b36d1 = True
    with state._heap.frame(state, (local_t2p_l14173_bde726c18f_0, local_t2p_l14174_061acae868_1, local_t2p_l14175_b87644f682_2, local_t2p_l14176_8516813fe4_3, local_t2p_l14177_fa3d7a9437_4, local_t2p_l14178_c2ae15c976_5, local_t2p_l14179_21f4c2e4ce_6, local_t2p_l14180_99fbb1d439_7, local_t2p_l14181_2638bf386a_8, local_t2p_l14182_52da97f325_9, local_t2p_l14183_0bc6ef61bb_10, local_t2p_l14184_e4cea56cc9_11, local_t2p_l14185_052812cce0_12, local_t2p_l14186_94ef5b3527_13, local_t2p_l14187_4b548a8a42_14, local_t2p_l14188_f0cb637260_15, local_t2p_l14189_c0a4e641ba_16, local_t2p_l14190_62a22cedac_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14190_62a22cedac_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14190_62a22cedac_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("row_36602")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = 0.0
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_25, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l14190_62a22cedac_17.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l14173_bde726c18f_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l14174_061acae868_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l14175_b87644f682_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l14176_8516813fe4_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l14177_fa3d7a9437_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l14178_c2ae15c976_5.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l14179_21f4c2e4ce_6.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l14180_99fbb1d439_7.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l14181_2638bf386a_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l14182_52da97f325_9.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l14183_0bc6ef61bb_10.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l14184_e4cea56cc9_11.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l14185_052812cce0_12.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l14186_94ef5b3527_13.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l14187_4b548a8a42_14.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l14188_f0cb637260_15.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l14189_c0a4e641ba_16.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_36500_36_b2f451ab79(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture2.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture3.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture4.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture5.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture6.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture7.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture8.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture9.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture10.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture11.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture12.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture13.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture14.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture15.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture16.get()
                        value_106 = _Cell(value_105)
                        return value_72(value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_36500_36_b2f451ab79, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_36500_36_b2f451ab79), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_107 = _roots.keep(value_72(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71))
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_108)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_3e4dee4368 = False
def fn_boot_1_script_src_mjs_t2p_async_36500_36_3e4dee4368(state, local_t2p_l14250_4d756fd0c3_0, local_t2p_l14251_8fe321521f_1, local_t2p_l14252_e1f06037ea_2, local_t2p_l14253_330dd15b52_3, local_t2p_l14254_3936644823_4, local_t2p_l14255_af0e04c60d_5, local_t2p_l14256_e43d9cca4a_6, local_t2p_l14257_bfaa58ff8e_7, local_t2p_l14258_2b79217a14_8, local_t2p_l14259_ca7633a61d_9, local_t2p_l14260_1814feb3be_10, local_t2p_l14261_108e05bb8a_11, local_t2p_l14262_8235b65fff_12, local_t2p_l14263_0d90ece8c4_13, local_t2p_l14264_c929255fc5_14, local_t2p_l14265_43cbbd8416_15, local_t2p_l14266_a654159764_16, local_t2p_l14267_1f6b4a1a76_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36500_36_3e4dee4368"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_3e4dee4368, unit_72981a21d3ff, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_3e4dee4368:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_3e4dee4368 = True
    with state._heap.frame(state, (local_t2p_l14250_4d756fd0c3_0, local_t2p_l14251_8fe321521f_1, local_t2p_l14252_e1f06037ea_2, local_t2p_l14253_330dd15b52_3, local_t2p_l14254_3936644823_4, local_t2p_l14255_af0e04c60d_5, local_t2p_l14256_e43d9cca4a_6, local_t2p_l14257_bfaa58ff8e_7, local_t2p_l14258_2b79217a14_8, local_t2p_l14259_ca7633a61d_9, local_t2p_l14260_1814feb3be_10, local_t2p_l14261_108e05bb8a_11, local_t2p_l14262_8235b65fff_12, local_t2p_l14263_0d90ece8c4_13, local_t2p_l14264_c929255fc5_14, local_t2p_l14265_43cbbd8416_15, local_t2p_l14266_a654159764_16, local_t2p_l14267_1f6b4a1a76_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14267_1f6b4a1a76_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("row_36602")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l14267_1f6b4a1a76_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l14267_1f6b4a1a76_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14250_4d756fd0c3_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14251_8fe321521f_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14252_e1f06037ea_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14253_330dd15b52_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14254_3936644823_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14255_af0e04c60d_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14256_e43d9cca4a_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14257_bfaa58ff8e_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14258_2b79217a14_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14259_ca7633a61d_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14260_1814feb3be_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14261_108e05bb8a_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14262_8235b65fff_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l14263_0d90ece8c4_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l14264_c929255fc5_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l14265_43cbbd8416_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l14266_a654159764_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_4fdce8bdc5 = False
def fn_boot_1_script_src_mjs_t2p_async_36500_36_4fdce8bdc5(state, local_t2p_l14366_90ca78afab_0, local_t2p_l14367_ba29a01fde_1, local_t2p_l14368_967bf2f504_2, local_t2p_l14369_4ab2bafabb_3, local_t2p_l14370_c126c95f49_4, local_t2p_l14371_8996171a82_5, local_t2p_l14372_ad2d00c065_6, local_t2p_l14373_f79aef1ec4_7, local_t2p_l14374_ed4bb515a8_8, local_t2p_l14375_725c354375_9, local_t2p_l14376_49deb4746d_10, local_t2p_l14377_9bbbce8b56_11, local_t2p_l14378_ca8d31db3f_12, local_t2p_l14379_c7e2078a45_13, local_t2p_l14380_09539a2491_14, local_t2p_l14381_3fcb33020a_15, local_t2p_l14382_0d5c550961_16, local_t2p_l14383_6b39aaca36_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36500_36_4fdce8bdc5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_4fdce8bdc5, unit_06e791b0c2d8, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_4fdce8bdc5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_4fdce8bdc5 = True
    with state._heap.frame(state, (local_t2p_l14366_90ca78afab_0, local_t2p_l14367_ba29a01fde_1, local_t2p_l14368_967bf2f504_2, local_t2p_l14369_4ab2bafabb_3, local_t2p_l14370_c126c95f49_4, local_t2p_l14371_8996171a82_5, local_t2p_l14372_ad2d00c065_6, local_t2p_l14373_f79aef1ec4_7, local_t2p_l14374_ed4bb515a8_8, local_t2p_l14375_725c354375_9, local_t2p_l14376_49deb4746d_10, local_t2p_l14377_9bbbce8b56_11, local_t2p_l14378_ca8d31db3f_12, local_t2p_l14379_c7e2078a45_13, local_t2p_l14380_09539a2491_14, local_t2p_l14381_3fcb33020a_15, local_t2p_l14382_0d5c550961_16, local_t2p_l14383_6b39aaca36_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14383_6b39aaca36_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l14383_6b39aaca36_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l14384_1f900c2126_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l14384_1f900c2126_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l14384_1f900c2126_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "resolveModuleId"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l14385_6e79054024_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l14385_6e79054024_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l14384_1f900c2126_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l14385_6e79054024_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l14386_3f1964fc6a_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l14386_3f1964fc6a_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l14386_3f1964fc6a_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l14384_1f900c2126_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l14385_6e79054024_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l14383_6b39aaca36_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("id_36509")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l14387_4cc7136a8e_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l14387_4cc7136a8e_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_39, value_41, value_43, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l14383_6b39aaca36_17.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l14366_90ca78afab_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l14367_ba29a01fde_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l14368_967bf2f504_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l14369_4ab2bafabb_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l14370_c126c95f49_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l14371_8996171a82_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l14372_ad2d00c065_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l14373_f79aef1ec4_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l14374_ed4bb515a8_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l14375_725c354375_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l14376_49deb4746d_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l14377_9bbbce8b56_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l14378_ca8d31db3f_12.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l14379_c7e2078a45_13.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l14380_09539a2491_14.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l14381_3fcb33020a_15.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l14382_0d5c550961_16.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                def value_94(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_36500_36_4aa328bb53(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_95 = capture0.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture1.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture2.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture3.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture4.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture5.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture6.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture7.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture8.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture9.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture10.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture11.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture12.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture13.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture14.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture15.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture16.get()
                        value_128 = _Cell(value_127)
                        return value_94(value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_36500_36_4aa328bb53, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_36500_36_4aa328bb53), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_129 = _roots.keep(value_94(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93))
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_130)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_37279____d1ac79d1fd = False
def fn_boot_1_script_src_mjs_t2p_fn_37279____d1ac79d1fd(state, local_t2p_l14956_c3e76277a6_0, local_t2p_l14957_94b61c9106_1, local_t2p_l14958_7eeeec261c_2, local_t2p_l14959_7f99587d9b_3, local_t2p_l14960_60a5950cff_4, local_t2p_l14961_32fa59b4a6_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_37279____d1ac79d1fd"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_37279____d1ac79d1fd, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_37279____d1ac79d1fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_boot_1_script_src_mjs_t2p_fn_37279____d1ac79d1fd = True
    with state._heap.frame(state, (local_t2p_l14956_c3e76277a6_0, local_t2p_l14957_94b61c9106_1, local_t2p_l14958_7eeeec261c_2, local_t2p_l14959_7f99587d9b_3, local_t2p_l14960_60a5950cff_4, local_t2p_l14961_32fa59b4a6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l14961_32fa59b4a6_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("id")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l14957_94b61c9106_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_11, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4 = False
def fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4(state, local_t2p_l15817_08faf984d3_0, local_t2p_l15818_c7689a3c6a_1, local_t2p_l15819_8fb8fbed38_2, local_t2p_l15820_d939997ffc_3, local_t2p_l15821_ae2cd10fbd_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4, unit_4d89f1d7a209, unit_75a536f41d06
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        _linked_fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4 = True
    with state._heap.frame(state, (local_t2p_l15817_08faf984d3_0, local_t2p_l15818_c7689a3c6a_1, local_t2p_l15819_8fb8fbed38_2, local_t2p_l15820_d939997ffc_3, local_t2p_l15821_ae2cd10fbd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l15817_08faf984d3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l15821_ae2cd10fbd_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l15818_c7689a3c6a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l15819_8fb8fbed38_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l15821_ae2cd10fbd_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_fn_76____af27d2e16b(state, value_7, value_9, value_11, value_13, value_18)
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
