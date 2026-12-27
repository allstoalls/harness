# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_src_client_index_t_bddaffd0ee = False
def fn_packages_client_store_src_client_index_t_bddaffd0ee(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3):
    "Generated function: fn_packages_client_store_src_client_index_t_bddaffd0ee"
    global _linked_fn_packages_client_store_src_client_index_t_bddaffd0ee, unit_11a149723aa0, unit_37653c0f357c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3cec2912a92, unit_fa6768f26563
    if not _linked_fn_packages_client_store_src_client_index_t_bddaffd0ee:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_b as unit_37653c0f357c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_c as unit_f3cec2912a92
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_src_client_index_t_bddaffd0ee = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("schedule")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l104_7e36effbcb_7 = value_7
                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("scheduled")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l105_94afa48e74_11 = value_11
                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l104_7e36effbcb_7
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("requestAnimationFrame")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_15, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = "function"
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsStrictEqual_113284____28d7d3f397(state, value_20, value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsTruthy_130006____41f08c9c03(state, value_27)
                if value_28:
                    value_30 = _Cell("")
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(1.0)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell("")
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(True)
                    _stmt_stack[-1].append(value_34)
                    def value_35():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_11a149723aa0.fn_packages_client_store_src_client_index_t_82595aa7f5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_35()
                        return _Function(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_82595aa7f5, invoke, clone, state._function_code(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_82595aa7f5), (state, ))
                    value_36 = _roots.keep(value_35())
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_30, value_31, value_32, value_33, value_34, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_29 = value_38
                else:
                    value_39 = _Cell("")
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(1.0)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell("")
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(False)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(True)
                    _stmt_stack[-1].append(value_43)
                    def value_44():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_a2927f1c98(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_44()
                        return _Function(unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_a2927f1c98, invoke, clone, state._function_code(unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_a2927f1c98), (state, ))
                    value_45 = _roots.keep(value_44())
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_39, value_40, value_41, value_42, value_43, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_29 = value_47
                value_48 = _Cell(value_29)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l105_94afa48e74_11
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = False
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_52,))
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = _Cell("")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(0.0)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l103_c6600a5705_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l104_7e36effbcb_7
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l105_94afa48e74_11
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_37653c0f357c.fn_packages_client_store_src_client_index_t_cbac214de9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _storage._copy_1aae260824799b(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture1.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture2.get()
                        value_74 = _Cell(value_73)
                        return value_67(value_70, value_72, value_74)
                    return _Function(unit_37653c0f357c.fn_packages_client_store_src_client_index_t_cbac214de9, invoke, clone, state._function_code(unit_37653c0f357c.fn_packages_client_store_src_client_index_t_cbac214de9), (state, capture0, capture1, capture2,))
                value_75 = _roots.keep(value_67(value_62, value_64, value_66))
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_56, value_57, value_58, value_59, value_60, value_76)
                _stmt_stack[-1].append(value_77)
                _roots.operands[0].append(value_77)
                return value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_store_src_client_index_t_62f5082a2a(state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l267_652bd99482_3):
    "Generated function: fn_packages_client_store_src_client_index_t_62f5082a2a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l264_f5e4a8caf5_0.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l267_652bd99482_3, _leaf_result))

_linked_fn_packages_client_store_src_client_index_t_e0e6154e16 = False
def fn_packages_client_store_src_client_index_t_e0e6154e16(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, local_t2p_l370_2b87c65c33_2, local_t2p_l371_6ecd3c440e_3, local_t2p_l372_e9c71ca793_4):
    "Generated function: fn_packages_client_store_src_client_index_t_e0e6154e16"
    global _linked_fn_packages_client_store_src_client_index_t_e0e6154e16, unit_11a149723aa0, unit_8bbb157562b1
    if not _linked_fn_packages_client_store_src_client_index_t_e0e6154e16:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_store_src_client_index_t_e0e6154e16 = True
    with state._heap.frame(state, (local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, local_t2p_l370_2b87c65c33_2, local_t2p_l371_6ecd3c440e_3, local_t2p_l372_e9c71ca793_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l368_362cc58a57_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l372_e9c71ca793_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l369_94f30f14f9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l370_2b87c65c33_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l372_e9c71ca793_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_11a149723aa0.fn_packages_client_store_src_client_index_t_38e754a92c(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_packages_client_store_src_client_index_t_63167f2e49 = False
def fn_packages_client_store_src_client_index_t_63167f2e49(state, local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4, local_t2p_l525_a3d70e171d_5):
    "Generated function: fn_packages_client_store_src_client_index_t_63167f2e49"
    global _linked_fn_packages_client_store_src_client_index_t_63167f2e49, unit_11a149723aa0, unit_4d89f1d7a209, unit_51fda80c043a, unit_6a83fca0839d, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a2e5f9424655, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b10c8f6c7b26, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fc543a7604cb
    if not _linked_fn_packages_client_store_src_client_index_t_63167f2e49:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_3 as unit_6a83fca0839d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_e as unit_a2e5f9424655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_d as unit_b10c8f6c7b26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_7 as unit_fc543a7604cb
        _linked_fn_packages_client_store_src_client_index_t_63167f2e49 = True
    with state._heap.frame(state, (local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4, local_t2p_l525_a3d70e171d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("persistKey")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l526_573d1a5220_9 = value_9
                _roots.scopes[-1].append(local_t2p_l526_573d1a5220_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("store")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l527_e0c5459c24_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("actions")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l528_c499f3437c_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l526_573d1a5220_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l520_24a0ed1c81_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("persist")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("undefined")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsStrictEqual_113284____28d7d3f397(state, value_25, value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsTruthy_130006____41f08c9c03(state, value_33)
                if value_34:
                    value_36 = _Cell("undefined")
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(True)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_35 = value_38
                else:
                    value_39 = local_t2p_l525_a3d70e171d_5.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell("undefined")
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(True)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsStrictEqual_113284____28d7d3f397(state, value_40, value_44)
                    value_46 = value_45
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_46,))
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsTruthy_130006____41f08c9c03(state, value_48)
                    if value_49:
                        value_51 = local_t2p_l520_24a0ed1c81_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("persist")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_50 = value_54
                    else:
                        value_55 = local_t2p_l520_24a0ed1c81_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("persist")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToStringChecked_129612__654ad54111(state, value_59)
                        value_61 = "" + value_60
                        value_62 = local_t2p_l525_a3d70e171d_5.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsToString_132660____30382b5edb(state, value_63)
                        value_65 = value_64 + ""
                        value_66 = "." + value_65
                        value_67 = value_61 + value_66
                        value_68 = value_67
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_50 = value_69
                    value_35 = value_50
                value_70 = _Cell(value_35)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l527_e0c5459c24_13.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("packages_client_store_src_client_index_ts:5154")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("createSnapshotStore")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(2.0)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(True)
                _stmt_stack[-1].append(value_79)
                def value_80():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_11a149723aa0.fn_packages_client_store_src_client_index_t_106f68ee95(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_80()
                    return _Function(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_106f68ee95, invoke, clone, state._function_code(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_106f68ee95), (state, ))
                value_81 = _roots.keep(value_80())
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_74, value_75, value_76, value_77, value_78, value_79, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_87 = local_t2p_l520_24a0ed1c81_0.get()
                                local_t2p_l529_e1ecbfe862_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_87)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l529_e1ecbfe862_87
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = "init"
                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_91,))
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1223_d42a7feef2(state, value_90, value_93)
                                _stmt_stack[-1].append(value_94)
                                local_t2p_l530_ba9203539e_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l530_ba9203539e_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l529_e1ecbfe862_87
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l530_ba9203539e_94
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_97, value_99)
                                _stmt_stack[-1].append(value_100)
                                local_t2p_l531_fc838e851f_100 = value_100
                                _roots.scopes[-1].append(local_t2p_l531_fc838e851f_100)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_102 = local_t2p_l531_fc838e851f_100
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l529_e1ecbfe862_87
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l530_ba9203539e_94
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            with _roots.heap.scope_context:
                                try:
                                    value_108 = _Vector([], 0)
                                    local_t2p_l532_691e756ac2_108 = _roots.bind(_Cell(value_108))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_110 = _roots.keep(local_t2p_l532_691e756ac2_108)
                                value_111 = value_110
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsCallPropertyMember_1263_ff835f8495(state, value_103, value_105, value_107, value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l526_573d1a5220_9
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("undefined")
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(True)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_120, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsStrictEqual_113284____28d7d3f397(state, value_119, value_123)
                        value_125 = not (value_124)
                        value_126 = value_125
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsTruthy_130006____41f08c9c03(state, value_128)
                        if value_129:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_131)
                                    local_t2p_l533_ecda6dd5e5_131 = value_131
                                    _roots.scopes[-1].append(local_t2p_l533_ecda6dd5e5_131)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l533_ecda6dd5e5_131
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell("persist")
                                    _stmt_stack[-1].append(value_135)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_136)
                                            local_t2p_l534_4bfc2a95c8_136 = value_136
                                            _roots.scopes[-1].append(local_t2p_l534_4bfc2a95c8_136)
                                        with _roots.heap.statement_context:
                                            value_138 = local_t2p_l534_4bfc2a95c8_136
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell("name")
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = local_t2p_l526_573d1a5220_9
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_139, value_140, value_144)
                                        value_146 = local_t2p_l534_4bfc2a95c8_136
                                        value_147 = value_146
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_134, value_135, value_148)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_150 = local_t2p_l533_ecda6dd5e5_131
                                value_151 = value_150
                            value_130 = value_151
                        else:
                            value_152 = _Cell("undefined")
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(True)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_152, value_153)
                            _stmt_stack[-1].append(value_154)
                            value_130 = value_154
                        value_155 = _Cell(value_130)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _roots.keep(_Vector([value_115, value_155], 2))
                        local_t2p_l535_ce7ac7303c_156 = _roots.bind(_Cell(value_156))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_158 = _roots.keep(local_t2p_l535_ce7ac7303c_156)
                    value_159 = value_158
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("createSnapshotStore")
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(True)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_84, value_86, value_160, value_161, value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_73, value_164)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = local_t2p_l528_c499f3437c_17.get()
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_168)
                        local_t2p_l536_9efe786c56_168 = value_168
                        _roots.scopes[-1].append(local_t2p_l536_9efe786c56_168)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_170 = local_t2p_l536_9efe786c56_168
                    value_171 = value_170
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_172)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_174 = _Cell("Object")
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(True)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_174, value_175)
                                _stmt_stack[-1].append(value_176)
                                local_t2p_l537_b6bbef3564_176 = value_176
                                _roots.scopes[-1].append(local_t2p_l537_b6bbef3564_176)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_178 = local_t2p_l537_b6bbef3564_176
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = "keys"
                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_180,))
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1223_d42a7feef2(state, value_179, value_182)
                                _stmt_stack[-1].append(value_183)
                                local_t2p_l538_5b7157ca52_183 = value_183
                                _roots.scopes[-1].append(local_t2p_l538_5b7157ca52_183)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_185 = local_t2p_l537_b6bbef3564_176
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = local_t2p_l538_5b7157ca52_183
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_186, value_188)
                                _stmt_stack[-1].append(value_189)
                                local_t2p_l539_8d81df9e6d_189 = value_189
                                _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_189)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_191 = local_t2p_l539_8d81df9e6d_189
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = local_t2p_l537_b6bbef3564_176
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l538_5b7157ca52_183
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l520_24a0ed1c81_0.get()
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell("actions")
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_198, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _roots.keep(_Vector([value_201], 1))
                                    local_t2p_l540_bee0969299_202 = _roots.bind(_Cell(value_202))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_204 = _roots.keep(local_t2p_l540_bee0969299_202)
                                value_205 = value_204
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsCallPropertyMember_1263_ff835f8495(state, value_192, value_194, value_196, value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = value_207
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273711____a2a8ae1ecc(state, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l541_21c83f85b0_210 = _roots.bind(_Cell(value_210))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l541_21c83f85b0_210.get()
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(0.0)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_277025____98695c872f(state, value_213, value_214)
                        local_t2p_l542_38d677de85_215 = value_215
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_217 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_219 = local_t2p_l542_38d677de85_215
                                            value_220 = value_219 >= 0.0
                                            value_221 = value_220
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_221:
                                            break
                                        try:
                                            def value_222():
                                                nonlocal local_t2p_l542_38d677de85_215
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_223 = local_t2p_l541_21c83f85b0_210.get()
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = local_t2p_l542_38d677de85_215
                                                        value_226 = _Cell(value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfAt_278552____bbd79b15ab(state, value_224, value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = _Cell(value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToStringChecked_129612__654ad54111(state, value_228)
                                                        local_t2p_l543_2f6cc98940_229 = value_229
                                                    with _roots.heap.statement_context:
                                                        value_231 = _Cell("mutate")
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(False)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_231, value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        local_t2p_l544_4bfd037262_233 = value_233
                                                        _roots.scopes[-1].append(local_t2p_l544_4bfd037262_233)
                                                    with _roots.heap.statement_context:
                                                        value_235 = local_t2p_l544_4bfd037262_233
                                                        value_236 = _Cell(value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = local_t2p_l520_24a0ed1c81_0.get()
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell("actions")
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_238, value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = _Cell(value_240)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = local_t2p_l543_2f6cc98940_229
                                                        value_243 = value_242
                                                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_243,))
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_344943____52896700ae(state, value_241, value_245)
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell(value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_236, value_247)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_249 = local_t2p_l528_c499f3437c_17.get()
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                local_t2p_l545_923cc8f8e1_251 = value_251
                                                                _roots.scopes[-1].append(local_t2p_l545_923cc8f8e1_251)
                                                            try:
                                                                value_253 = local_t2p_l543_2f6cc98940_229
                                                                value_254 = value_253
                                                                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_254,))
                                                                local_t2p_l546_a6850d7b55_255 = value_255
                                                                _roots.scopes[-1].append(local_t2p_l546_a6850d7b55_255)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_257 = _Cell("")
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = _Cell(0.0)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = _Cell("")
                                                                    _stmt_stack[-1].append(value_259)
                                                                    value_260 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_260)
                                                                    value_261 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_261)
                                                                    value_262 = local_t2p_l527_e0c5459c24_13.get()
                                                                    _stmt_stack[-1].append(value_262)
                                                                    value_263 = _Cell(value_262)
                                                                    _stmt_stack[-1].append(value_263)
                                                                    value_264 = local_t2p_l544_4bfd037262_233
                                                                    value_265 = _Cell(value_264)
                                                                    _stmt_stack[-1].append(value_265)
                                                                    def value_266(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_b10c8f6c7b26.fn_packages_client_store_src_client_index_t_8437a29d95(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_267 = capture0.get()
                                                                            value_268 = _Cell(value_267)
                                                                            value_269 = capture1.get()
                                                                            value_270 = _Cell(value_269)
                                                                            return value_266(value_268, value_270)
                                                                        return _Function(unit_b10c8f6c7b26.fn_packages_client_store_src_client_index_t_8437a29d95, invoke, clone, state._function_code(unit_b10c8f6c7b26.fn_packages_client_store_src_client_index_t_8437a29d95), (state, capture0, capture1,))
                                                                    value_271 = _roots.keep(value_266(value_263, value_265))
                                                                    value_272 = _Cell(value_271)
                                                                    _stmt_stack[-1].append(value_272)
                                                                    value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_257, value_258, value_259, value_260, value_261, value_272)
                                                                    _stmt_stack[-1].append(value_273)
                                                                    local_t2p_l547_9596fa1b52_273 = value_273
                                                                    _roots.scopes[-1].append(local_t2p_l547_9596fa1b52_273)
                                                                with _roots.heap.statement_context:
                                                                    value_275 = local_t2p_l545_923cc8f8e1_251
                                                                    value_276 = _Cell(value_275)
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = local_t2p_l546_a6850d7b55_255
                                                                    value_278 = _Cell(value_277)
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = local_t2p_l547_9596fa1b52_273
                                                                    value_280 = _Cell(value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKeyMode_340675____37a0a7a1ee(state, value_276, value_278, value_280, value_281)
                                                                value_283 = local_t2p_l547_9596fa1b52_273
                                                                value_284 = value_283
                                                            value_285 = _roots.keep(value_284)
                                            value_222()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_286():
                                                nonlocal local_t2p_l542_38d677de85_215
                                                _stmt_stack.append([])
                                                try:
                                                    value_287 = local_t2p_l541_21c83f85b0_210.get()
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = _Cell(value_287)
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = local_t2p_l542_38d677de85_215
                                                    value_290 = value_289 + 1.0
                                                    value_291 = _Cell(value_290)
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_277025____98695c872f(state, value_288, value_291)
                                                    local_t2p_l542_38d677de85_215 = value_292
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_286()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_218:
                                if value_218.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l548_ea772ff224_292 = _roots.bind(_Cell(value_218.value))
                                        with _roots.heap.statement_context:
                                            value_294 = None
                                            try:
                                                try:
                                                    def value_296():
                                                        nonlocal local_t2p_l542_38d677de85_215
                                                        with _roots.heap.statement_context:
                                                            value_297 = local_t2p_l541_21c83f85b0_210.get()
                                                            _stmt_stack[-1].append(value_297)
                                                            value_298 = _Cell(value_297)
                                                            _stmt_stack[-1].append(value_298)
                                                            value_299 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_276173____4b3b8c8221(state, value_298)
                                                    value_296()
                                                except _Thrown as value_295:
                                                    if value_295.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l549_ee579b0f4e_299 = _roots.bind(_Cell(value_295.value))
                                                    else:
                                                        raise
                                            except BaseException as value_295:
                                                value_294 = value_295
                                            if not isinstance(value_294, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_294):
                                                        pass
                                                except BaseException as value_295:
                                                    value_294 = value_295
                                            if value_294 is not None:
                                                raise value_294
                                        _stmt_stack.append([])
                                        try:
                                            value_301 = local_t2p_l548_ea772ff224_292.get()
                                            _stmt_stack[-1].append(value_301)
                                            raise _Thrown("_exception_1aae260824799b", value_301, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_218:
                            value_217 = value_218
                        if not isinstance(value_217, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_217):
                                    _stmt_stack.append([])
                                    try:
                                        value_302 = local_t2p_l541_21c83f85b0_210.get()
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = _Cell(value_302)
                                        _stmt_stack[-1].append(value_303)
                                        value_304 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_276173____4b3b8c8221(state, value_303)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_218:
                                value_217 = value_218
                        if value_217 is not None:
                            raise value_217
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_305 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_305)
                        local_t2p_l550_f2642d36b1_305 = value_305
                        _roots.scopes[-1].append(local_t2p_l550_f2642d36b1_305)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_307 = local_t2p_l550_f2642d36b1_305
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell("actions")
                        _stmt_stack[-1].append(value_309)
                        value_310 = local_t2p_l528_c499f3437c_17.get()
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_308, value_309, value_313)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_315 = local_t2p_l550_f2642d36b1_305
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(0.0)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell("")
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(False)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(True)
                        _stmt_stack[-1].append(value_322)
                        value_323 = local_t2p_l527_e0c5459c24_13.get()
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        def value_325(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_6a83fca0839d.fn_packages_client_store_src_client_index_t_d29d410f79(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_326 = capture0.get()
                                value_327 = _Cell(value_326)
                                return value_325(value_327)
                            return _Function(unit_6a83fca0839d.fn_packages_client_store_src_client_index_t_d29d410f79, invoke, clone, state._function_code(unit_6a83fca0839d.fn_packages_client_store_src_client_index_t_d29d410f79), (state, capture0,))
                        value_328 = _roots.keep(value_325(value_324))
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_318, value_319, value_320, value_321, value_322, value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_316, value_317, value_331)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_333 = local_t2p_l550_f2642d36b1_305
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell(1.0)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell("")
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell(False)
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(True)
                        _stmt_stack[-1].append(value_340)
                        value_341 = local_t2p_l527_e0c5459c24_13.get()
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        def value_343(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_c356f199dd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_344 = capture0.get()
                                value_345 = _Cell(value_344)
                                return value_343(value_345)
                            return _Function(unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_c356f199dd, invoke, clone, state._function_code(unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_c356f199dd), (state, capture0,))
                        value_346 = _roots.keep(value_343(value_342))
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_336, value_337, value_338, value_339, value_340, value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_334, value_335, value_349)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l550_f2642d36b1_305
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell("store")
                        _stmt_stack[-1].append(value_353)
                        value_354 = local_t2p_l527_e0c5459c24_13.get()
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_352, value_353, value_357)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_359 = local_t2p_l550_f2642d36b1_305
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell("clearPersisted")
                        _stmt_stack[-1].append(value_361)
                        value_362 = _Cell("clearPersisted")
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell(0.0)
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell("")
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(False)
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(True)
                        _stmt_stack[-1].append(value_366)
                        value_367 = local_t2p_l526_573d1a5220_9
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        def value_369(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_aeefc37527(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_370 = capture0.get()
                                value_371 = _Cell(value_370)
                                return value_369(value_371)
                            return _Function(unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_aeefc37527, invoke, clone, state._function_code(unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_aeefc37527), (state, capture0,))
                        value_372 = _roots.keep(value_369(value_368))
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_362, value_363, value_364, value_365, value_366, value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_360, value_361, value_375)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_377 = local_t2p_l550_f2642d36b1_305
                    value_378 = value_377
                raise _Return(value_378)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_379)
                raise _Return(value_379)
            except (_Return, _Thrown) as _stmt_error:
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
