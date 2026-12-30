# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_a777f088ce = False
def fn_packages_client_ui_primitives_src_client_a777f088ce(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a777f088ce"
    global _linked_fn_packages_client_ui_primitives_src_client_a777f088ce, unit_1d188701d029, unit_46f8a3a121a1, unit_5c580ef3b36b, unit_5f1acd6a945c, unit_b1be0327ba90, unit_ec79ae7e7dc3
    if not _linked_fn_packages_client_ui_primitives_src_client_a777f088ce:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_b as unit_1d188701d029
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_3 as unit_46f8a3a121a1
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_d as unit_b1be0327ba90
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_a as unit_ec79ae7e7dc3
        _linked_fn_packages_client_ui_primitives_src_client_a777f088ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ICON_REGULAR_STROKE")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("ICON_REGULAR_STROKE_376")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_ec79ae7e7dc3.fn_packages_client_ui_primitives_src_client_4f1dcc780e(state)
                    def clone():
                        return value_5()
                    return _Function(unit_ec79ae7e7dc3.fn_packages_client_ui_primitives_src_client_4f1dcc780e, invoke, clone, state._function_code(unit_ec79ae7e7dc3.fn_packages_client_ui_primitives_src_client_4f1dcc780e), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("ICON_MEDIUM_STROKE")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("ICON_MEDIUM_STROKE_475")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_1d188701d029.fn_packages_client_ui_primitives_src_client_54aa960b26(state)
                    def clone():
                        return value_14()
                    return _Function(unit_1d188701d029.fn_packages_client_ui_primitives_src_client_54aa960b26, invoke, clone, state._function_code(unit_1d188701d029.fn_packages_client_ui_primitives_src_client_54aa960b26), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("ICON_ARTWORK")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("ICON_ARTWORK_840")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_b1be0327ba90.fn_packages_client_ui_primitives_src_client_af993155ef(state)
                    def clone():
                        return value_23()
                    return _Function(unit_b1be0327ba90.fn_packages_client_ui_primitives_src_client_af993155ef, invoke, clone, state._function_code(unit_b1be0327ba90.fn_packages_client_ui_primitives_src_client_af993155ef), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("iconSymbolId")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("iconSymbolId_98024")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_e01ae38bff(state)
                    def clone():
                        return value_32()
                    return _Function(unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_e01ae38bff, invoke, clone, state._function_code(unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_e01ae38bff), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("ICON_SYMBOLS")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("ICON_SYMBOLS_98343")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_a9007fddcd(state)
                    def clone():
                        return value_41()
                    return _Function(unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_a9007fddcd, invoke, clone, state._function_code(unit_46f8a3a121a1.fn_packages_client_ui_primitives_src_client_a9007fddcd), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45], 5))
                local_t2p_l31111_675326404e_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l31111_675326404e_46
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

_linked_fn_packages_client_ui_primitives_src_client_84b9b3d21a = False
def fn_packages_client_ui_primitives_src_client_84b9b3d21a(state, local_t2p_l31228_b5d59582bd_0, local_t2p_l31229_1a81d95311_1, local_t2p_l31230_b3226afd24_2, local_t2p_l31231_5bef23e17b_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_84b9b3d21a"
    global _linked_fn_packages_client_ui_primitives_src_client_84b9b3d21a, unit_1d188701d029, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_84b9b3d21a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_b as unit_1d188701d029
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_84b9b3d21a = True
    with state._heap.frame(state, (local_t2p_l31228_b5d59582bd_0, local_t2p_l31229_1a81d95311_1, local_t2p_l31230_b3226afd24_2, local_t2p_l31231_5bef23e17b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31231_5bef23e17b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31228_b5d59582bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31229_1a81d95311_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31231_5bef23e17b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1d188701d029.fn_packages_client_ui_primitives_src_client_881e0ca900(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_221004179a = False
def fn_packages_client_ui_primitives_src_client_221004179a(state, local_t2p_l31324_36d83428bb_0, local_t2p_l31325_8fcf99ad16_1, local_t2p_l31326_d6dbde8f5e_2, local_t2p_l31327_6103a819ef_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_221004179a"
    global _linked_fn_packages_client_ui_primitives_src_client_221004179a, unit_49ae0bd5d9d8, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_221004179a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_8 as unit_49ae0bd5d9d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_221004179a = True
    with state._heap.frame(state, (local_t2p_l31324_36d83428bb_0, local_t2p_l31325_8fcf99ad16_1, local_t2p_l31326_d6dbde8f5e_2, local_t2p_l31327_6103a819ef_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31327_6103a819ef_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31324_36d83428bb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31325_8fcf99ad16_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31327_6103a819ef_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_49ae0bd5d9d8.fn_packages_client_ui_primitives_src_client_e2451720f3(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_61905c09d9 = False
def fn_packages_client_ui_primitives_src_client_61905c09d9(state, local_t2p_l31364_357dc0473d_0, local_t2p_l31365_6f3103753a_1, local_t2p_l31366_6f01c43197_2, local_t2p_l31367_9f00cc7043_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_61905c09d9"
    global _linked_fn_packages_client_ui_primitives_src_client_61905c09d9, unit_0ca359fb8c13, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_61905c09d9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_4 as unit_0ca359fb8c13
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_61905c09d9 = True
    with state._heap.frame(state, (local_t2p_l31364_357dc0473d_0, local_t2p_l31365_6f3103753a_1, local_t2p_l31366_6f01c43197_2, local_t2p_l31367_9f00cc7043_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31367_9f00cc7043_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31364_357dc0473d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31365_6f3103753a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31367_9f00cc7043_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_0ca359fb8c13.fn_packages_client_ui_primitives_src_client_5eba67e175(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_7f9b689578 = False
def fn_packages_client_ui_primitives_src_client_7f9b689578(state, local_t2p_l31516_ed0c54bf9c_0, local_t2p_l31517_2fc83304b0_1, local_t2p_l31518_b761a30312_2, local_t2p_l31519_428e54c5ab_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_7f9b689578"
    global _linked_fn_packages_client_ui_primitives_src_client_7f9b689578, unit_51fda80c043a, unit_d6472616a742
    if not _linked_fn_packages_client_ui_primitives_src_client_7f9b689578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_0 as unit_d6472616a742
        _linked_fn_packages_client_ui_primitives_src_client_7f9b689578 = True
    with state._heap.frame(state, (local_t2p_l31516_ed0c54bf9c_0, local_t2p_l31517_2fc83304b0_1, local_t2p_l31518_b761a30312_2, local_t2p_l31519_428e54c5ab_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31519_428e54c5ab_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31516_ed0c54bf9c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31517_2fc83304b0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31519_428e54c5ab_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d6472616a742.fn_packages_client_ui_primitives_src_client_ba5254b24a(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_ed6a4d7002 = False
def fn_packages_client_ui_primitives_src_client_ed6a4d7002(state, local_t2p_l31639_ac03b12b8b_0, local_t2p_l31640_5aa164d755_1, local_t2p_l31641_08ae6a6408_2, local_t2p_l31642_a570119f95_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_ed6a4d7002"
    global _linked_fn_packages_client_ui_primitives_src_client_ed6a4d7002, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_ed6a4d7002:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_ed6a4d7002 = True
    with state._heap.frame(state, (local_t2p_l31639_ac03b12b8b_0, local_t2p_l31640_5aa164d755_1, local_t2p_l31641_08ae6a6408_2, local_t2p_l31642_a570119f95_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31642_a570119f95_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\"><path d=\"M5.54492 2.06738C5.91034 2.06754 6.26318 2.20149 6.53711 2.44336L7.94043 3.68164V4.7998C7.71462 4.74105 7.50367 4.63139 7.32617 4.47461L5.87598 3.19238C5.78477 3.11185 5.66658 3.06754 5.54492 3.06738H2.94922C2.67322 3.06738 2.44946 3.29145 2.44922 3.56738V12.4326C2.44927 12.7087 2.67311 12.9326 2.94922 12.9326H12.9326C13.2086 12.9325 13.4326 12.7086 13.4326 12.4326V8.53613H14.4326V12.4326C14.4326 13.2609 13.7609 13.9325 12.9326 13.9326H2.94922C2.12083 13.9326 1.44927 13.261 1.44922 12.4326V3.56738C1.44946 2.73916 2.12094 2.06738 2.94922 2.06738H5.54492Z\" fill=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M9.75977 4.50208H14.5509\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M12.1492 6.89758L12.1492 2.10642\" stroke=\"currentColor\"></path></svg>"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_334447cbb1 = False
def fn_packages_client_ui_primitives_src_client_334447cbb1(state, local_t2p_l31675_ec17e9b94d_0, local_t2p_l31676_c0bd44eda0_1, local_t2p_l31677_04eecc6194_2, local_t2p_l31678_e5df1d931e_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_334447cbb1"
    global _linked_fn_packages_client_ui_primitives_src_client_334447cbb1, unit_51fda80c043a, unit_dcd04e017289
    if not _linked_fn_packages_client_ui_primitives_src_client_334447cbb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_1 as unit_dcd04e017289
        _linked_fn_packages_client_ui_primitives_src_client_334447cbb1 = True
    with state._heap.frame(state, (local_t2p_l31675_ec17e9b94d_0, local_t2p_l31676_c0bd44eda0_1, local_t2p_l31677_04eecc6194_2, local_t2p_l31678_e5df1d931e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31678_e5df1d931e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31675_ec17e9b94d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31676_c0bd44eda0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31678_e5df1d931e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_dcd04e017289.fn_packages_client_ui_primitives_src_client_a06395025c(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_7d0e1a7172 = False
def fn_packages_client_ui_primitives_src_client_7d0e1a7172(state, local_t2p_l31763_c890ba4832_0, local_t2p_l31764_780d5b0204_1, local_t2p_l31765_4be87c6777_2, local_t2p_l31766_20d276254c_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_7d0e1a7172"
    global _linked_fn_packages_client_ui_primitives_src_client_7d0e1a7172, unit_1d188701d029, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_7d0e1a7172:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_b as unit_1d188701d029
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_7d0e1a7172 = True
    with state._heap.frame(state, (local_t2p_l31763_c890ba4832_0, local_t2p_l31764_780d5b0204_1, local_t2p_l31765_4be87c6777_2, local_t2p_l31766_20d276254c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31766_20d276254c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31763_c890ba4832_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31764_780d5b0204_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31766_20d276254c_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1d188701d029.fn_packages_client_ui_primitives_src_client_a746474b99(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_92c0ba2c1d = False
def fn_packages_client_ui_primitives_src_client_92c0ba2c1d(state, local_t2p_l31913_4d741b0c7e_0, local_t2p_l31914_f5e838f19a_1, local_t2p_l31915_4922a0b122_2, local_t2p_l31916_4225b59fc5_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_92c0ba2c1d"
    global _linked_fn_packages_client_ui_primitives_src_client_92c0ba2c1d, unit_51fda80c043a, unit_ec79ae7e7dc3
    if not _linked_fn_packages_client_ui_primitives_src_client_92c0ba2c1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_a as unit_ec79ae7e7dc3
        _linked_fn_packages_client_ui_primitives_src_client_92c0ba2c1d = True
    with state._heap.frame(state, (local_t2p_l31913_4d741b0c7e_0, local_t2p_l31914_f5e838f19a_1, local_t2p_l31915_4922a0b122_2, local_t2p_l31916_4225b59fc5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31916_4225b59fc5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31913_4d741b0c7e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l31914_f5e838f19a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31916_4225b59fc5_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ec79ae7e7dc3.fn_packages_client_ui_primitives_src_client_daee1e6f9f(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_abfe5275c0 = False
def fn_packages_client_ui_primitives_src_client_abfe5275c0(state, local_t2p_l31996_b595d95e1f_0, local_t2p_l31997_063671d2f6_1, local_t2p_l31998_3ba324e2cd_2, local_t2p_l31999_91399fe7bd_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_abfe5275c0"
    global _linked_fn_packages_client_ui_primitives_src_client_abfe5275c0, unit_5c580ef3b36b, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_abfe5275c0:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_abfe5275c0 = True
    with state._heap.frame(state, (local_t2p_l31996_b595d95e1f_0, local_t2p_l31997_063671d2f6_1, local_t2p_l31998_3ba324e2cd_2, local_t2p_l31999_91399fe7bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31999_91399fe7bd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = state.global_packages_client_ui_primitives_src_client_f81d3b8fea.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("ICON_MEDIUM_STROKE")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16)
                if value_17:
                    value_19 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\""
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l31999_91399fe7bd_3.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = "\"><rect x=\"5.15\" y=\"1.65\" width=\"5.7\" height=\"8.7\" rx=\"2.85\"></rect><path d=\"M2.35 8.675C3.075 11.3 5.2 13.125 8 13.125C10.8 13.125 12.925 11.3 13.65 8.675M8 13.125V15\"></path></svg>"
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_18 = value_32
                else:
                    value_33 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\""
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l31999_91399fe7bd_3.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = "\"><rect x=\"5\" y=\"1.5\" width=\"6\" height=\"9\" rx=\"3\"></rect><path d=\"M2.35 8.675C3.075 11.3 5.2 13.125 8 13.125C10.8 13.125 12.925 11.3 13.65 8.675M8 13.125V15\"></path></svg>"
                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_40, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_35, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_18 = value_46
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

_linked_fn_packages_client_ui_primitives_src_client_7bf42d242d = False
def fn_packages_client_ui_primitives_src_client_7bf42d242d(state, local_t2p_l32016_b07f79565f_0, local_t2p_l32017_dc3865083a_1, local_t2p_l32018_f056f7aabc_2, local_t2p_l32019_a455505c6e_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_7bf42d242d"
    global _linked_fn_packages_client_ui_primitives_src_client_7bf42d242d, unit_51fda80c043a, unit_d6472616a742
    if not _linked_fn_packages_client_ui_primitives_src_client_7bf42d242d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_0 as unit_d6472616a742
        _linked_fn_packages_client_ui_primitives_src_client_7bf42d242d = True
    with state._heap.frame(state, (local_t2p_l32016_b07f79565f_0, local_t2p_l32017_dc3865083a_1, local_t2p_l32018_f056f7aabc_2, local_t2p_l32019_a455505c6e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32019_a455505c6e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32016_b07f79565f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32017_dc3865083a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32019_a455505c6e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d6472616a742.fn_packages_client_ui_primitives_src_client_ed943fc636(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_54dc797842 = False
def fn_packages_client_ui_primitives_src_client_54dc797842(state, local_t2p_l32084_36a736378b_0, local_t2p_l32085_b9d29586f1_1, local_t2p_l32086_ec407717a7_2, local_t2p_l32087_97d8c164de_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_54dc797842"
    global _linked_fn_packages_client_ui_primitives_src_client_54dc797842, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_54dc797842:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_54dc797842 = True
    with state._heap.frame(state, (local_t2p_l32084_36a736378b_0, local_t2p_l32085_b9d29586f1_1, local_t2p_l32086_ec407717a7_2, local_t2p_l32087_97d8c164de_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32087_97d8c164de_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "\" stroke-linecap=\"round\"><path vector-effect=\"non-scaling-stroke\" d=\"M2.5 5.4C2.5 4.1 3.05 3.25 3.8 2.8\" stroke=\"currentColor\"></path><path d=\"M2 4.9H3.5C3.94183 4.9 4.3 5.25817 4.3 5.7V6.2C4.3 6.64183 3.94183 7 3.5 7H2.5C2.22386 7 2 6.77614 2 6.5V4.9Z\" fill=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M5.9 5.4C5.9 4.1 6.45 3.25 7.2 2.8\" stroke=\"currentColor\"></path><path d=\"M5.4 4.9H6.9C7.34183 4.9 7.7 5.25817 7.7 5.7V6.2C7.7 6.64183 7.34183 7 6.9 7H5.9C5.62386 7 5.4 6.77614 5.4 6.5V4.9Z\" fill=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M10.5 3H14\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M10.5 6.5H14\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M2.5 10H14\" stroke=\"currentColor\"></path><path vector-effect=\"non-scaling-stroke\" d=\"M2.5 13.5H14\" stroke=\"currentColor\"></path></svg>"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_e6294ecf1b = False
def fn_packages_client_ui_primitives_src_client_e6294ecf1b(state, local_t2p_l32088_e7ef1f91a2_0, local_t2p_l32089_cdbc84665c_1, local_t2p_l32090_44a8f3346e_2, local_t2p_l32091_2832079958_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_e6294ecf1b"
    global _linked_fn_packages_client_ui_primitives_src_client_e6294ecf1b, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_e6294ecf1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_e6294ecf1b = True
    with state._heap.frame(state, (local_t2p_l32088_e7ef1f91a2_0, local_t2p_l32089_cdbc84665c_1, local_t2p_l32090_44a8f3346e_2, local_t2p_l32091_2832079958_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32091_2832079958_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32088_e7ef1f91a2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32089_cdbc84665c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32091_2832079958_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_54dc797842(state, value_6, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_95a11cfc3e = False
def fn_packages_client_ui_primitives_src_client_95a11cfc3e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_95a11cfc3e"
    global _linked_fn_packages_client_ui_primitives_src_client_95a11cfc3e, unit_d6472616a742
    if not _linked_fn_packages_client_ui_primitives_src_client_95a11cfc3e:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_0 as unit_d6472616a742
        _linked_fn_packages_client_ui_primitives_src_client_95a11cfc3e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d6472616a742.fn_packages_client_ui_primitives_src_client_82691dc9b1(state)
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

_linked_fn_packages_client_ui_primitives_src_client_bb99ce9aaf = False
def fn_packages_client_ui_primitives_src_client_bb99ce9aaf(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_bb99ce9aaf"
    global _linked_fn_packages_client_ui_primitives_src_client_bb99ce9aaf, unit_dcd04e017289
    if not _linked_fn_packages_client_ui_primitives_src_client_bb99ce9aaf:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.artwork_e34c5b91e6.functions import part_1 as unit_dcd04e017289
        _linked_fn_packages_client_ui_primitives_src_client_bb99ce9aaf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_dcd04e017289.fn_packages_client_ui_primitives_src_client_8ca2baa23b(state)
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
