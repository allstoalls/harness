# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf = False
def fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf, unit_02e8c38ac988, unit_232313f05355, unit_5f1acd6a945c, unit_8708833b1cd3, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Loader")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1_135d58562b_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("EntryTree")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("EntryTree")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l2_2f5406a576_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Loader")
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1_135d58562b_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2_2f5406a576_11
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture1.get()
                                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                                value_23 = _Cell(value_22)
                                return value_18(value_20, value_23)
                            return _Function(fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217), (state, capture0, capture1,))
                        value_24 = _roots.keep(value_18(value_15, value_17))
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l2_2f5406a576_11
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_13, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l3_4724bf89c3_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l3_4724bf89c3_28
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("prototype")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l4_683efe3e44_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l4_683efe3e44_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l4_683efe3e44_33
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("commit")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("commit")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(1.0)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l1_135d58562b_5
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l2_2f5406a576_11
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        def value_44(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_45 = capture0.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture1.get()
                                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                                value_49 = _Cell(value_48)
                                return value_44(value_46, value_49)
                            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb), (state, capture0, capture1,))
                        value_50 = _roots.keep(value_44(value_41, value_43))
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_38, value_39, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_36, value_37, value_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l4_683efe3e44_33
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("Service")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("Service")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_58, value_59, value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("check")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("")
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(0.0)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l1_135d58562b_5
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l2_2f5406a576_11
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        def value_74(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_vendor_loader_src_index_ts_t2p_call_7485_86c0b94fba(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_75 = capture0.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture1.get()
                                value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                                value_79 = _Cell(value_78)
                                return value_74(value_76, value_79)
                            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7485_86c0b94fba, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7485_86c0b94fba), (state, capture0, capture1,))
                        value_80 = _roots.keep(value_74(value_71, value_73))
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_68, value_69, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("method")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_56, value_67, value_83, value_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l4_683efe3e44_33
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("showLog")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("showLog")
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(2.0)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l1_135d58562b_5
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l2_2f5406a576_11
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        def value_95(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_96 = capture0.get()
                                value_97 = _Cell(value_96)
                                value_98 = capture1.get()
                                value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                                value_100 = _Cell(value_99)
                                return value_95(value_97, value_100)
                            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae), (state, capture0, capture1,))
                        value_101 = _roots.keep(value_95(value_92, value_94))
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_89, value_90, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_87, value_88, value_104)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l4_683efe3e44_33
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("locate")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("locate")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(0.0)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l1_135d58562b_5
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l2_2f5406a576_11
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        def value_115(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_116 = capture0.get()
                                value_117 = _Cell(value_116)
                                value_118 = capture1.get()
                                value_119 = _storage._copy_e18b50ad06c684(value_118, True)
                                value_120 = _Cell(value_119)
                                return value_115(value_117, value_120)
                            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011), (state, capture0, capture1,))
                        value_121 = _roots.keep(value_115(value_112, value_114))
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_109, value_110, value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_107, value_108, value_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_126 = local_t2p_l4_683efe3e44_33
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("exit")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("exit")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(0.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l1_135d58562b_5
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l2_2f5406a576_11
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        def value_135(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_vendor_loader_src_index_ts_t2p_call_8226_2c3f232f9d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_136 = capture0.get()
                                value_137 = _Cell(value_136)
                                value_138 = capture1.get()
                                value_139 = _storage._copy_e18b50ad06c684(value_138, True)
                                value_140 = _Cell(value_139)
                                return value_135(value_137, value_140)
                            return _Function(fn_vendor_loader_src_index_ts_t2p_call_8226_2c3f232f9d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_8226_2c3f232f9d), (state, capture0, capture1,))
                        value_141 = _roots.keep(value_135(value_132, value_134))
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_129, value_130, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_127, value_128, value_144)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l4_683efe3e44_33
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("unwrapExports")
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("unwrapExports")
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(1.0)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l1_135d58562b_5
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l2_2f5406a576_11
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        def value_155(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_156 = capture0.get()
                                value_157 = _Cell(value_156)
                                value_158 = capture1.get()
                                value_159 = _storage._copy_e18b50ad06c684(value_158, True)
                                value_160 = _Cell(value_159)
                                return value_155(value_157, value_160)
                            return _Function(fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2), (state, capture0, capture1,))
                        value_161 = _roots.keep(value_155(value_152, value_154))
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_149, value_150, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_147, value_148, value_164)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_166 = local_t2p_l1_135d58562b_5
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = local_t2p_l3_4724bf89c3_28
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_169)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_171 = local_t2p_l3_4724bf89c3_28
                    value_172 = value_171
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_175 = state.global_vendor_loader_src_index_ts_t2p_default_e_dda9349721.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("Loader")
                _stmt_stack[-1].append(value_179)
                value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_176, value_181)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869 = False
def fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869, unit_02e8c38ac988, unit_4851991deb95, unit_5eff9a3dc39c, unit_6cd9b1975144, unit_74c57addc6ff, unit_8708833b1cd3, unit_98de00645690, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src import internal_8c65d5718f as unit_98de00645690
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
                value_12 = _Cell(value_11)
                value_13 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                value_14 = _Cell(value_13)
                value_15 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                value_16 = _Cell(value_15)
                value_17 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
                value_18 = _Cell(value_17)
                value_19 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
                value_20 = _Cell(value_19)
                value_21 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
                value_22 = _Cell(value_21)
                value_23 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                value_24 = _Cell(value_23)
                value_25 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                value_26 = _Cell(value_25)
                value_27 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25.get()
                value_28 = _Cell(value_27)
                value_29 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28], 14)
                local_t2p_l5_b0cb50bf84_29 = _roots.bind(_Cell(value_29))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = local_t2p_l5_b0cb50bf84_29
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d = False
def fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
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
                value_4 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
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
                value_7 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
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

_linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387 = False
def fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d(state)
                    def clone():
                        return value_1()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de(state)
                    def clone():
                        return value_11()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb(state)
                    def clone():
                        return value_16()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a(state)
                    def clone():
                        return value_21()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d(state)
                    def clone():
                        return value_26()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("Loader")
                _stmt_stack[-1].append(value_31)
                value_32 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("Loader_2737")
                _stmt_stack[-1].append(value_34)
                def value_35():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603(state)
                    def clone():
                        return value_35()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603), (state, ))
                value_36 = _roots.keep(value_35())
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_31, value_33, value_34, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("default")
                _stmt_stack[-1].append(value_40)
                value_41 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_43)
                def value_44():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd(state)
                    def clone():
                        return value_44()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd), (state, ))
                value_45 = _roots.keep(value_44())
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_40, value_42, value_43, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_39, value_48], 8))
                local_t2p_l6_67104717c4_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l6_67104717c4_49
                _roots.operands[0].append(value_51)
                return value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca = False
def fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Context")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Inject")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
                    def clone():
                        return value_10()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Service")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
                    def clone():
                        return value_17()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("ValidationError")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
                    def clone():
                        return value_24()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7(state)
                    def clone():
                        return value_31()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("isNullable")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7(state)
                    def clone():
                        return value_38()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("ModuleLoader")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./internal.ts")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d(state)
                    def clone():
                        return value_45()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("Entry")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("./config/entry.ts")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d(state)
                    def clone():
                        return value_52()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("EntryGroup")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("./config/group.ts")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c(state)
                    def clone():
                        return value_59()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("default")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("./config/isolate.ts")
                _stmt_stack[-1].append(value_65)
                def value_66():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de(state)
                    def clone():
                        return value_66()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_64, value_65, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("EntryTree")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("./config/tree.ts")
                _stmt_stack[-1].append(value_72)
                def value_73():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb(state)
                    def clone():
                        return value_73()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb), (state, ))
                value_74 = _roots.keep(value_73())
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_71, value_72, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("interpolate")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("./config/utils.ts")
                _stmt_stack[-1].append(value_79)
                def value_80():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a(state)
                    def clone():
                        return value_80()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a), (state, ))
                value_81 = _roots.keep(value_80())
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_78, value_79, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56, value_63, value_70, value_77, value_84], 12))
                local_t2p_l7_cf2c831fd4_85 = _roots.bind(_Cell(value_85))
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l7_cf2c831fd4_85
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e = False
def fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7 = False
def fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d = False
def fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d, unit_98de00645690
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d:
        from harness._translated.units.vendor.loader.src import internal_8c65d5718f as unit_98de00645690
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d = False
def fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d, unit_74c57addc6ff
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d:
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c = False
def fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c, unit_4851991deb95
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de = False
def fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb = False
def fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a = False
def fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_method_73_9ab27c81dc = False
def fn_vendor_loader_src_index_ts_t2p_method_73_9ab27c81dc(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_73_9ab27c81dc"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_73_9ab27c81dc, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_73_9ab27c81dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_method_73_9ab27c81dc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, _leaf_result))

_linked_fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb = False
def fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_7387_dffe853afb = True
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l12_ce5cecb714_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14_1e0578a88a_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l13_7c5e0b83ce_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l15_c11a0aeb31_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_index_ts_t2p_method_73_9ab27c81dc(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_index_ts_t2p_method_74_147445c218 = False
def fn_vendor_loader_src_index_ts_t2p_method_74_147445c218(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_74_147445c218"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_74_147445c218, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_74_147445c218:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_method_74_147445c218 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("config")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l19_4c1a73dcb3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l19_4c1a73dcb3_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("Service")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("Service")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_11, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("prototype")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("Service")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("Service")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("resolveIntercept")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_18, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l20_414de710bd_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l20_414de710bd_28
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = "call"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_31, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l21_5df930dc86_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l20_414de710bd_28
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l21_5df930dc86_35
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_38, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l22_ac72df1520_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l22_ac72df1520_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l22_ac72df1520_41
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l20_414de710bd_28
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l21_5df930dc86_35
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    with _roots.heap.scope_context:
                        try:
                            value_49 = local_t2p_l17_abcbcd630c_1.get()
                            value_50 = _Cell(value_49)
                            value_51 = _Vector([value_50], 1)
                            local_t2p_l23_70c7383ef8_51 = _roots.bind(_Cell(value_51))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_53 = _roots.keep(local_t2p_l23_70c7383ef8_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_44, value_46, value_48, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_60 = local_t2p_l19_4c1a73dcb3_6
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("await")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l24_80c640f929_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l24_80c640f929_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = local_t2p_l24_80c640f929_65
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                    if value_69:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = local_t2p_l17_abcbcd630c_1.get()
                                local_t2p_l25_e68f9c066f_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_71)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l25_e68f9c066f_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = "getTasks"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l26_3953cfda15_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_78)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l25_e68f9c066f_71
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l26_3953cfda15_78
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l27_bbe1d21ecf_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_84)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_86 = local_t2p_l27_bbe1d21ecf_84
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l25_e68f9c066f_71
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l26_3953cfda15_78
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                try:
                                    value_92 = _Vector([], 0)
                                    local_t2p_l28_fa5f01525c_92 = _roots.bind(_Cell(value_92))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = _roots.keep(local_t2p_l28_fa5f01525c_92)
                                value_95 = value_94
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = value_97
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell("length")
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_70 = value_101
                    else:
                        value_102 = local_t2p_l24_80c640f929_65
                        value_70 = value_102
                    value_103 = _roots.keep(value_70)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_104)
                if value_105:
                    try:
                        value_106 = False
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                        _roots.operands[0].append(value_107)
                        return value_107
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
            try:
                value_108 = True
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
                _roots.operands[0].append(value_109)
                return value_109
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_110)
                return value_110
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_loader_src_index_ts_t2p_call_7485_86c0b94fba(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7485_86c0b94fba"
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l31_c45a39a612_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l30_f4b3324412_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_vendor_loader_src_index_ts_t2p_method_74_147445c218(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_method_76_8b443dddb4 = False
def fn_vendor_loader_src_index_ts_t2p_method_76_8b443dddb4(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_76_8b443dddb4"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_76_8b443dddb4, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_76_8b443dddb4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_index_ts_t2p_method_76_8b443dddb4 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l36_817f2a98e4_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("options")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("group")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l38_1ba6fabe56_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = local_t2p_l38_1ba6fabe56_12
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                    if value_16:
                        value_18 = local_t2p_l38_1ba6fabe56_12
                        value_17 = value_18
                    else:
                        value_19 = local_t2p_l36_817f2a98e4_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("parent")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("tree")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("enableLogs")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                        value_31 = not (value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_17 = value_33
                    value_34 = _roots.keep(value_17)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                if value_36:
                    try:
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_37)
                        return value_37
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
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l34_ff37ecc8ca_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("ctx")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("Context")
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("Context")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_44, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("root")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_42, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l39_f5e4bdac94_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l39_f5e4bdac94_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = "logger"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_55, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l40_8779ef86a9_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l39_f5e4bdac94_52
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l40_8779ef86a9_59
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l41_2e65edf862_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = local_t2p_l41_2e65edf862_65
                    value_68 = value_67.tag
                    value_69 = value_68 == 0
                    value_70 = value_69
                    if not value_69:
                        value_71 = local_t2p_l41_2e65edf862_65
                        value_72 = value_71.tag
                        value_73 = value_72 == 1
                        value_70 = value_73
                    if value_70:
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_75)
                        value_74 = value_75
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l41_2e65edf862_65
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l39_f5e4bdac94_52
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l40_8779ef86a9_59
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                with _roots.heap.scope_context:
                                    try:
                                        value_82 = "loader"
                                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                        value_84 = _Cell(value_83)
                                        value_85 = _Vector([value_84], 1)
                                        local_t2p_l42_cf6373f4d7_85 = _roots.bind(_Cell(value_85))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_87 = _roots.keep(local_t2p_l42_cf6373f4d7_85)
                                    value_88 = value_87
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_89)
                                _stmt_stack[-1].append(value_90)
                                local_t2p_l43_afdf41e8b9_90 = value_90
                                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_90)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l43_afdf41e8b9_90
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = "info"
                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_93, value_96)
                                _stmt_stack[-1].append(value_97)
                                local_t2p_l44_98e87f3811_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l43_afdf41e8b9_90
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l44_98e87f3811_97
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                                _stmt_stack[-1].append(value_103)
                                local_t2p_l45_43479e4ff3_103 = value_103
                                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_103)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_105 = local_t2p_l45_43479e4ff3_103
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l43_afdf41e8b9_90
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l44_98e87f3811_97
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_111 = "%s plugin %C"
                                    value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l37_91a9f6584d_4.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l36_817f2a98e4_3.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("options")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("name")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _roots.keep(_Vector([value_113, value_115, value_123], 3))
                                    local_t2p_l46_1d7e83e9bb_124 = _roots.bind(_Cell(value_124))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_126 = _roots.keep(local_t2p_l46_1d7e83e9bb_124)
                                value_127 = value_126
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_106, value_108, value_110, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = value_129
                        value_74 = value_130
                    value_131 = _roots.keep(value_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_132)
                return value_132
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae = False
def fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_7681_c0c5cb9bae = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l49_dfa465f779_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l48_6e13c3f6c3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l50_a93244f920_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l50_a93244f920_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_loader_src_index_ts_t2p_method_76_8b443dddb4(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_method_79_8b8766ba99 = False
def fn_vendor_loader_src_index_ts_t2p_method_79_8b8766ba99(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_79_8b8766ba99"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_79_8b8766ba99, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_79_8b8766ba99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_method_79_8b8766ba99 = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l54_0591951947_3.get()
                        local_t2p_l55_88de113ff7_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l55_88de113ff7_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = local_t2p_l52_4223434bf1_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("ctx")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("fiber")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_10 = value_17
                    else:
                        value_18 = local_t2p_l55_88de113ff7_5
                        value_10 = value_18
                    value_19 = _roots.keep(value_10)
                local_t2p_l56_3eec12e389_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    _stmt_stack.append([])
                    try:
                        value_21 = 1.0
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                        value_25 = value_24
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_25:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = _Cell("next")
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l57_b6d032597d_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l56_3eec12e389_19.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell("entry")
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                                if value_35:
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l56_3eec12e389_19.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell("entry")
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell("id")
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                                        _stmt_stack[-1].append(value_42)
                                        _roots.operands[0].append(value_42)
                                        return value_42
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_43 = local_t2p_l57_b6d032597d_28
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l56_3eec12e389_19.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell("parent")
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell("fiber")
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l56_3eec12e389_19.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l57_b6d032597d_28
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_55, value_59)
                                value_61 = value_60
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                                if value_64:
                                    try:
                                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _roots.operands[0].append(value_65)
                                        return value_65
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
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_66 = local_t2p_l57_b6d032597d_28
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                            _stmt_stack[-1].append(value_68)
                                            local_t2p_l58_6c79e4146d_68 = value_68
                                            _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_68)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_70 = local_t2p_l58_6c79e4146d_68
                                            local_t2p_l56_3eec12e389_19.value = value_70
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_71 = local_t2p_l58_6c79e4146d_68
                                        value_72 = value_71
                                    value_73 = _roots.keep(value_72)
                            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011 = False
def fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_7951_dde27af011 = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l61_2f58a2b6a6_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l60_9f8a8b22eb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l62_b3013a9588_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_index_ts_t2p_method_79_8b8766ba99(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_index_ts_t2p_method_82_a71fe42b8f = False
def fn_vendor_loader_src_index_ts_t2p_method_82_a71fe42b8f(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_82_a71fe42b8f"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_82_a71fe42b8f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_82_a71fe42b8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_method_82_a71fe42b8f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, _leaf_result))

def fn_vendor_loader_src_index_ts_t2p_call_8226_2c3f232f9d(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_8226_2c3f232f9d"
    with state._heap.frame(state, (local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l66_5e235f308e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l68_7c1e8a52bd_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l67_c324e1f797_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_vendor_loader_src_index_ts_t2p_method_82_a71fe42b8f(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_method_83_8d7086d210 = False
def fn_vendor_loader_src_index_ts_t2p_method_83_8d7086d210(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_83_8d7086d210"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_83_8d7086d210, unit_232313f05355, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_83_8d7086d210:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_method_83_8d7086d210 = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("isNullable")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isNullable")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l73_0c46b7f83c_3.get()
                        value_14 = _Cell(value_13)
                        value_15 = _Vector([value_14], 1)
                        local_t2p_l74_dfd2936577_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l74_dfd2936577_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("isNullable")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_19, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                if value_24:
                    try:
                        value_25 = local_t2p_l73_0c46b7f83c_3.get()
                        _roots.operands[0].append(value_25)
                        return value_25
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l73_0c46b7f83c_3.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("default")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l75_8904cfc5f1_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = local_t2p_l75_8904cfc5f1_29
                                value_32 = value_31.tag
                                value_33 = value_32 == 0
                                value_34 = value_33
                                if not value_33:
                                    value_35 = local_t2p_l75_8904cfc5f1_29
                                    value_36 = value_35.tag
                                    value_37 = value_36 == 1
                                    value_34 = value_37
                                if value_34:
                                    value_39 = local_t2p_l73_0c46b7f83c_3.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_38 = value_39
                                else:
                                    value_40 = local_t2p_l75_8904cfc5f1_29
                                    value_38 = value_40
                                value_41 = _roots.keep(value_38)
                            local_t2p_l76_7abea40ec6_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_41)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_43 = local_t2p_l76_7abea40ec6_41
                            local_t2p_l73_0c46b7f83c_3.value = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = local_t2p_l76_7abea40ec6_41
                        value_45 = value_44
                    value_46 = _roots.keep(value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l73_0c46b7f83c_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("__esModule")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                value_53 = not (value_52)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_56)
                if value_57:
                    try:
                        value_58 = local_t2p_l73_0c46b7f83c_3.get()
                        _roots.operands[0].append(value_58)
                        return value_58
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
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l73_0c46b7f83c_3.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("default")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l77_93acd82ba8_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l77_93acd82ba8_62
                    value_65 = value_64.tag
                    value_66 = value_65 == 0
                    value_67 = value_66
                    if not value_66:
                        value_68 = local_t2p_l77_93acd82ba8_62
                        value_69 = value_68.tag
                        value_70 = value_69 == 1
                        value_67 = value_70
                    if value_67:
                        value_72 = local_t2p_l73_0c46b7f83c_3.get()
                        _stmt_stack[-1].append(value_72)
                        value_71 = value_72
                    else:
                        value_73 = local_t2p_l77_93acd82ba8_62
                        value_71 = value_73
                    value_74 = _roots.keep(value_71)
                _roots.operands[0].append(value_74)
                return value_74
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2 = False
def fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_8317_c0e0639da2 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l80_57d75c6e32_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l79_e582939d8a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l81_ac80d6242e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_index_ts_t2p_method_83_8d7086d210(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8 = False
def fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8"
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8, unit_232313f05355, unit_5f1acd6a945c, unit_8708833b1cd3, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8 = True
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l87_b8501ed3b0_5.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("entry")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                        value_14 = not (value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l89_8ab40717a2_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l89_8ab40717a2_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                    if value_20:
                        value_22 = local_t2p_l89_8ab40717a2_16
                        value_21 = value_22
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l87_b8501ed3b0_5.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("parent")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("fiber")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l90_7eadb0def4_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = local_t2p_l90_7eadb0def4_29
                            value_32 = value_31.tag
                            value_33 = value_32 == 0
                            value_34 = value_33
                            if not value_33:
                                value_35 = local_t2p_l90_7eadb0def4_29
                                value_36 = value_35.tag
                                value_37 = value_36 == 1
                                value_34 = value_37
                            if value_34:
                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_39)
                                value_38 = value_39
                            else:
                                value_40 = local_t2p_l90_7eadb0def4_29
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("entry")
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                _stmt_stack[-1].append(value_43)
                                value_38 = value_43
                            value_44 = _roots.keep(value_38)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l87_b8501ed3b0_5.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("entry")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_45, value_50)
                        value_52 = value_51
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_21 = value_53
                    value_54 = _roots.keep(value_21)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l88_53a4f681e3_6.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = _Vector([], 0)
                                local_t2p_l91_73f9084c56_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l91_73f9084c56_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("next")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(True)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_58, value_60, value_65, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        raise _Return(value_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l88_53a4f681e3_6.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                try:
                                    value_75 = _Vector([], 0)
                                    local_t2p_l92_887e886a3b_75 = _roots.bind(_Cell(value_75))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = _roots.keep(local_t2p_l92_887e886a3b_75)
                                value_78 = value_77
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("next")
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(True)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_72, value_74, value_79, value_80, value_81)
                            _stmt_stack[-1].append(value_82)
                            raise _Return(value_82)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_70:
                        if value_70.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l93_bae8f70828_82 = _roots.bind(_Cell(value_70.value))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_84():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_85 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = _Cell("ValidationError")
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _Cell("ValidationError")
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_86, value_87, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        local_t2p_l94_457d2acd90_89 = value_89
                                                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_89)
                                                    with _roots.heap.statement_context:
                                                        value_91 = local_t2p_l94_457d2acd90_89
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = "is"
                                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        local_t2p_l95_83189293b8_96 = value_96
                                                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_96)
                                                    with _roots.heap.statement_context:
                                                        value_98 = local_t2p_l94_457d2acd90_89
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = local_t2p_l95_83189293b8_96
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        local_t2p_l96_15cb31a92e_102 = value_102
                                                        _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_102)
                                                    value_104 = local_t2p_l96_15cb31a92e_102
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = local_t2p_l94_457d2acd90_89
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l95_83189293b8_96
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_110 = local_t2p_l93_bae8f70828_82.get()
                                                            value_111 = _Cell(value_110)
                                                            value_112 = _Vector([value_111], 1)
                                                            local_t2p_l97_710aa6b62f_112 = _roots.bind(_Cell(value_112))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_114 = _roots.keep(local_t2p_l97_710aa6b62f_112)
                                                        value_115 = value_114
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = value_117
                                                return value_118
                                            value_119 = _roots.keep(value_84())
                                            local_t2p_l98_fb80d8a83a_119 = value_119
                                            _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_119)
                                        value_121 = local_t2p_l98_fb80d8a83a_119
                                        value_122 = _Cell(value_121)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_122)
                                        if value_123:
                                            def value_125():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_126 = local_t2p_l83_8862fa430a_1.get()
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        local_t2p_l99_92f082e013_128 = value_128
                                                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_128)
                                                    with _roots.heap.statement_context:
                                                        value_130 = local_t2p_l99_92f082e013_128
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = "get"
                                                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_131, value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        local_t2p_l100_b145b592de_135 = value_135
                                                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_135)
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l99_92f082e013_128
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = local_t2p_l100_b145b592de_135
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        local_t2p_l101_11840e347f_141 = value_141
                                                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_141)
                                                    value_143 = local_t2p_l101_11840e347f_141
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = local_t2p_l99_92f082e013_128
                                                    value_146 = _Cell(value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = local_t2p_l100_b145b592de_135
                                                    value_148 = _Cell(value_147)
                                                    _stmt_stack[-1].append(value_148)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_149 = local_t2p_l87_b8501ed3b0_5.get()
                                                            value_150 = _Cell(value_149)
                                                            value_151 = _Vector([value_150], 1)
                                                            local_t2p_l102_cfdbf1cea5_151 = _roots.bind(_Cell(value_151))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_153 = _roots.keep(local_t2p_l102_cfdbf1cea5_151)
                                                        value_154 = value_153
                                                    value_155 = _Cell(value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_144, value_146, value_148, value_155)
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = value_156
                                                return value_157
                                            value_158 = _roots.keep(value_125())
                                            value_159 = _Cell(value_158)
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = local_t2p_l87_b8501ed3b0_5.get()
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = _Cell("entry")
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_161, value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = _Cell(value_163)
                                            _stmt_stack[-1].append(value_164)
                                            value_165 = _Cell("options")
                                            _stmt_stack[-1].append(value_165)
                                            value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = _Cell(value_166)
                                            _stmt_stack[-1].append(value_167)
                                            value_168 = _Cell("config")
                                            _stmt_stack[-1].append(value_168)
                                            value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = _Cell(value_169)
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_159, value_170)
                                            value_172 = value_171
                                            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_172,))
                                            _stmt_stack[-1].append(value_173)
                                            value_124 = value_173
                                        else:
                                            value_174 = local_t2p_l98_fb80d8a83a_119
                                            value_124 = value_174
                                        value_175 = _roots.keep(value_124)
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_176)
                                    if value_177:
                                        def value_178():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_179 = local_t2p_l87_b8501ed3b0_5.get()
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = _Cell("entry")
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_180, value_181)
                                                        _stmt_stack[-1].append(value_182)
                                                        local_t2p_l103_c6600a5705_182 = value_182
                                                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_182)
                                                    with _roots.heap.statement_context:
                                                        value_184 = local_t2p_l103_c6600a5705_182
                                                        value_185 = _Cell(value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = "traceValidation"
                                                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = _Cell(value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_185, value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        local_t2p_l104_7e36effbcb_189 = value_189
                                                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_189)
                                                    with _roots.heap.statement_context:
                                                        value_191 = local_t2p_l103_c6600a5705_182
                                                        value_192 = _Cell(value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = local_t2p_l104_7e36effbcb_189
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_192, value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        local_t2p_l105_94afa48e74_195 = value_195
                                                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_195)
                                                    value_197 = local_t2p_l105_94afa48e74_195
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = local_t2p_l103_c6600a5705_182
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l104_7e36effbcb_189
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_203 = local_t2p_l93_bae8f70828_82.get()
                                                            value_204 = _Cell(value_203)
                                                            value_205 = _Vector([value_204], 1)
                                                            local_t2p_l106_ce297db04e_205 = _roots.bind(_Cell(value_205))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_207 = _roots.keep(local_t2p_l106_ce297db04e_205)
                                                        value_208 = value_207
                                                    value_209 = _Cell(value_208)
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_198, value_200, value_202, value_209)
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = value_210
                                        value_178()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_212 = local_t2p_l93_bae8f70828_82.get()
                                    _stmt_stack[-1].append(value_212)
                                    raise _Thrown("_exception_e18b50ad06c684", value_212, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_70:
                    value_69 = value_70
                if not isinstance(value_69, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_69):
                            pass
                    except BaseException as value_70:
                        value_69 = value_70
                if value_69 is not None:
                    raise value_69
            _stmt_stack.append([])
            try:
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_213)
                raise _Return(value_213)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc = False
def fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4, local_t2p_l112_d2555c70f0_5):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc = True
    with state._heap.frame(state, (local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4, local_t2p_l112_d2555c70f0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l108_d9cd7b3475_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l112_d2555c70f0_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l109_9cb708f1bd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l110_ea352cdc7a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l112_d2555c70f0_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l112_d2555c70f0_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44 = False
def fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, local_t2p_l117_eddef7ff3e_4, local_t2p_l118_0f6ac37989_5, local_t2p_l119_ee62bc8e3f_6):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44"
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44, unit_232313f05355, unit_4851991deb95, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44 = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, local_t2p_l117_eddef7ff3e_4, local_t2p_l118_0f6ac37989_5, local_t2p_l119_ee62bc8e3f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("config")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l120_83e9545801_10 = value_10
                _roots.scopes[-1].append(local_t2p_l120_83e9545801_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l120_83e9545801_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l119_ee62bc8e3f_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l121_e79894b9e9_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l121_e79894b9e9_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("next")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_28 = local_t2p_l118_0f6ac37989_5.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("entry")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                        value_34 = not (value_33)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l122_6062ad4e09_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l122_6062ad4e09_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                    if value_40:
                        value_42 = local_t2p_l122_6062ad4e09_36
                        value_41 = value_42
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l118_0f6ac37989_5.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("parent")
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell("fiber")
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l123_b768544202_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l123_b768544202_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = local_t2p_l123_b768544202_49
                            value_52 = value_51.tag
                            value_53 = value_52 == 0
                            value_54 = value_53
                            if not value_53:
                                value_55 = local_t2p_l123_b768544202_49
                                value_56 = value_55.tag
                                value_57 = value_56 == 1
                                value_54 = value_57
                            if value_54:
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_59)
                                value_58 = value_59
                            else:
                                value_60 = local_t2p_l123_b768544202_49
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell("entry")
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                                _stmt_stack[-1].append(value_63)
                                value_58 = value_63
                            value_64 = _roots.keep(value_58)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l118_0f6ac37989_5.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("entry")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_65, value_70)
                        value_72 = value_71
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        value_41 = value_73
                    value_74 = _roots.keep(value_41)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_75)
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l120_83e9545801_10
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        _roots.operands[0].append(value_79)
                        return value_79
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_80 = local_t2p_l114_c1b047f1d0_1.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l124_90f030d837_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l124_90f030d837_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l124_90f030d837_82
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = "set"
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l125_dfc203f750_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l125_dfc203f750_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l124_90f030d837_82
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l125_dfc203f750_89
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l126_a538c967b7_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = local_t2p_l126_a538c967b7_95
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l124_90f030d837_82
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = local_t2p_l125_dfc203f750_89
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_103 = local_t2p_l118_0f6ac37989_5.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l120_83e9545801_10
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _roots.keep(_Vector([value_104, value_108], 2))
                            local_t2p_l127_ca7e0756c7_109 = _roots.bind(_Cell(value_109))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_111 = _roots.keep(local_t2p_l127_ca7e0756c7_109)
                        value_112 = value_111
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = value_114
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_116 = local_t2p_l118_0f6ac37989_5.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("runtime")
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l128_3a025aedb1_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = local_t2p_l128_3a025aedb1_119
                    value_122 = value_121.tag
                    value_123 = value_122 == 0
                    value_124 = value_123
                    if not value_123:
                        value_125 = local_t2p_l128_3a025aedb1_119
                        value_126 = value_125.tag
                        value_127 = value_126 == 1
                        value_124 = value_127
                    if value_124:
                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_129)
                        value_128 = value_129
                    else:
                        value_130 = local_t2p_l128_3a025aedb1_119
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell("callback")
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_131, value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("EntryGroup")
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("EntryGroup")
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_136, value_137, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("key")
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_134, value_143)
                        _stmt_stack[-1].append(value_144)
                        value_128 = value_144
                    value_145 = _roots.keep(value_128)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                if value_147:
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l120_83e9545801_10
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                        _stmt_stack[-1].append(value_150)
                        _roots.operands[0].append(value_150)
                        return value_150
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("interpolate")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("interpolate")
                _stmt_stack[-1].append(value_154)
                value_155 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_152, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_159 = local_t2p_l118_0f6ac37989_5.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell("ctx")
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_160, value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l120_83e9545801_10
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _roots.keep(_Vector([value_163, value_167], 2))
                        local_t2p_l129_56603719a4_168 = _roots.bind(_Cell(value_168))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_170 = _roots.keep(local_t2p_l129_56603719a4_168)
                    value_171 = value_170
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("interpolate")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(True)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_156, value_158, value_172, value_173, value_174)
                _stmt_stack[-1].append(value_175)
                _roots.operands[0].append(value_175)
                return value_175
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_176)
                return value_176
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72 = False
def fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4, local_t2p_l135_096085a258_5):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72 = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4, local_t2p_l135_096085a258_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l130_57da4bd172_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l135_096085a258_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l132_5f21fb8a24_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l133_93c8fd8dd5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l135_096085a258_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l135_096085a258_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe = False
def fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe"
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("schema")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l142_7614050236_9 = value_9
                _roots.scopes[-1].append(local_t2p_l142_7614050236_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("unparse")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l143_6d81c35155_13 = value_13
                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("entry")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l144_afba9a0f90_17 = value_17
                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("legacy")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l145_0cd52f4c23_21 = value_21
                _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = local_t2p_l140_e536a2cffc_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("entry")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_27)
                        value_29 = not (value_28)
                        value_30 = value_29
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l146_e0c98ecf34_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l146_e0c98ecf34_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                    if value_35:
                        value_37 = local_t2p_l146_e0c98ecf34_31
                        value_36 = value_37
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l140_e536a2cffc_4.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell("parent")
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("fiber")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l147_f90dc91665_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = local_t2p_l147_f90dc91665_44
                            value_47 = value_46.tag
                            value_48 = value_47 == 0
                            value_49 = value_48
                            if not value_48:
                                value_50 = local_t2p_l147_f90dc91665_44
                                value_51 = value_50.tag
                                value_52 = value_51 == 1
                                value_49 = value_52
                            if value_49:
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_54)
                                value_53 = value_54
                            else:
                                value_55 = local_t2p_l147_f90dc91665_44
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell("entry")
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                                _stmt_stack[-1].append(value_58)
                                value_53 = value_58
                            value_59 = _roots.keep(value_53)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l140_e536a2cffc_4.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("entry")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_60, value_65)
                        value_67 = value_66
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_36 = value_68
                    value_69 = _roots.keep(value_36)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    try:
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_72)
                        return value_72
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
                value_73 = local_t2p_l142_7614050236_9
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l140_e536a2cffc_4.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("runtime")
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l148_6d4368a803_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = local_t2p_l148_6d4368a803_78
                    value_81 = value_80.tag
                    value_82 = value_81 == 0
                    value_83 = value_82
                    if not value_82:
                        value_84 = local_t2p_l148_6d4368a803_78
                        value_85 = value_84.tag
                        value_86 = value_85 == 1
                        value_83 = value_86
                    if value_83:
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_88)
                        value_87 = value_88
                    else:
                        value_89 = local_t2p_l148_6d4368a803_78
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("Config")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_87 = value_92
                    value_93 = _roots.keep(value_87)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l143_6d81c35155_13
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l142_7614050236_9
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l149_a3697c3e83_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = local_t2p_l149_a3697c3e83_100
                    value_103 = value_102.tag
                    value_104 = value_103 == 0
                    value_105 = value_104
                    if not value_104:
                        value_106 = local_t2p_l149_a3697c3e83_100
                        value_107 = value_106.tag
                        value_108 = value_107 == 1
                        value_105 = value_108
                    if value_105:
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_110)
                        value_109 = value_110
                    else:
                        value_111 = local_t2p_l149_a3697c3e83_100
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = "simplify"
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_112, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_109 = value_116
                    value_117 = _roots.keep(value_109)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l140_e536a2cffc_4.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructurable_395932___4a7d06e0ff(state, value_121)
                _stmt_stack[-1].append(value_122)
                local_t2p_l150_e87f8ce08f_122 = value_122
                _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_124 = local_t2p_l144_afba9a0f90_17
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l150_e87f8ce08f_122
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("entry")
                _stmt_stack[-1].append(value_128)
                value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_125, value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_132 = local_t2p_l145_0cd52f4c23_21
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l151_9fc4f6207a_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_134)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l151_9fc4f6207a_134
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l144_afba9a0f90_17
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("options")
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_137, value_144)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_146 = local_t2p_l151_9fc4f6207a_134
                    value_147 = value_146
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_150 = local_t2p_l144_afba9a0f90_17
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell("options")
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_153, value_154)
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l152_3241db987f_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_155)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_157 = "config"
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                        local_t2p_l153_32630c5be0_158 = value_158
                        _roots.scopes[-1].append(local_t2p_l153_32630c5be0_158)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_160 = local_t2p_l143_6d81c35155_13
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_163)
                            if value_164:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_166 = local_t2p_l143_6d81c35155_13
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                                        _stmt_stack[-1].append(value_168)
                                        local_t2p_l154_d6377fcd0c_168 = value_168
                                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_168)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_170 = local_t2p_l154_d6377fcd0c_168
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = "call"
                                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_171, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        local_t2p_l155_a896252f35_175 = value_175
                                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_175)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_177 = local_t2p_l154_d6377fcd0c_168
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = local_t2p_l155_a896252f35_175
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_178, value_180)
                                        _stmt_stack[-1].append(value_181)
                                        local_t2p_l156_cfe87aebb9_181 = value_181
                                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_181)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_183 = local_t2p_l156_cfe87aebb9_181
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = local_t2p_l154_d6377fcd0c_168
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = local_t2p_l155_a896252f35_175
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_189 = local_t2p_l142_7614050236_9
                                            value_190 = _Cell(value_189)
                                            _stmt_stack[-1].append(value_190)
                                            value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                                            _stmt_stack[-1].append(value_191)
                                            value_192 = _Cell(value_191)
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = local_t2p_l141_870182163f_5.get()
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = _Cell(value_193)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = _roots.keep(_Vector([value_192, value_194], 2))
                                            local_t2p_l157_50fb04dc1b_195 = _roots.bind(_Cell(value_195))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_197 = _roots.keep(local_t2p_l157_50fb04dc1b_195)
                                        value_198 = value_197
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_184, value_186, value_188, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = value_200
                                value_165 = value_201
                            else:
                                value_202 = local_t2p_l141_870182163f_5.get()
                                _stmt_stack[-1].append(value_202)
                                value_165 = value_202
                            local_t2p_l158_d72a5b5a82_202 = value_165
                            _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_202)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_204 = local_t2p_l152_3241db987f_155
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = local_t2p_l153_32630c5be0_158
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = local_t2p_l158_d72a5b5a82_202
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(True)
                            _stmt_stack[-1].append(value_210)
                            value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_205, value_207, value_209, value_210)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_212 = local_t2p_l158_d72a5b5a82_202
                        value_213 = value_212
                    value_214 = _roots.keep(value_213)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_215 = local_t2p_l144_afba9a0f90_17
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell("parent")
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_218, value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell("tree")
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_221, value_222)
                        _stmt_stack[-1].append(value_223)
                        local_t2p_l159_6525af1b89_223 = value_223
                        _roots.scopes[-1].append(local_t2p_l159_6525af1b89_223)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_225 = local_t2p_l159_6525af1b89_223
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = "commit"
                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                        _stmt_stack[-1].append(value_230)
                        local_t2p_l160_dba3228c45_230 = value_230
                        _roots.scopes[-1].append(local_t2p_l160_dba3228c45_230)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_232 = local_t2p_l159_6525af1b89_223
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = local_t2p_l160_dba3228c45_230
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                        _stmt_stack[-1].append(value_236)
                        local_t2p_l161_56399994a4_236 = value_236
                        _roots.scopes[-1].append(local_t2p_l161_56399994a4_236)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_238 = local_t2p_l161_56399994a4_236
                    value_239 = _Cell(value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = local_t2p_l159_6525af1b89_223
                    value_241 = _Cell(value_240)
                    _stmt_stack[-1].append(value_241)
                    value_242 = local_t2p_l160_dba3228c45_230
                    value_243 = _Cell(value_242)
                    _stmt_stack[-1].append(value_243)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_244)
                                    local_t2p_l162_8080691cd2_244 = value_244
                                    _roots.scopes[-1].append(local_t2p_l162_8080691cd2_244)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_246 = local_t2p_l162_8080691cd2_244
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell("id")
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = local_t2p_l144_afba9a0f90_17
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell("options")
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_252, value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = _Cell("id")
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_255, value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_247, value_248, value_258)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_260 = local_t2p_l162_8080691cd2_244
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell("group")
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = local_t2p_l144_afba9a0f90_17
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell("parent")
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_266, value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = _Cell(value_268)
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_261, value_262, value_269)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_271 = local_t2p_l162_8080691cd2_244
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _Cell("options")
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = local_t2p_l144_afba9a0f90_17
                                    value_275 = _Cell(value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell("options")
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_277, value_278)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = _Cell(value_279)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_272, value_273, value_280)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_282 = local_t2p_l162_8080691cd2_244
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = _Cell("legacy")
                                    _stmt_stack[-1].append(value_284)
                                    value_285 = local_t2p_l145_0cd52f4c23_21
                                    value_286 = _Cell(value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = _Cell(value_287)
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_283, value_284, value_288)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_290 = local_t2p_l162_8080691cd2_244
                                value_291 = value_290
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = _roots.keep(_Vector([value_292], 1))
                            local_t2p_l163_2b47db7f96_293 = _roots.bind(_Cell(value_293))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_295 = _roots.keep(local_t2p_l163_2b47db7f96_293)
                        value_296 = value_295
                    value_297 = _Cell(value_296)
                    _stmt_stack[-1].append(value_297)
                    value_298 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_297)
                    _stmt_stack[-1].append(value_298)
                    value_299 = value_298
            except (_Return, _Thrown) as _stmt_error:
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
                value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_300)
                return value_300
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0 = False
def fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3, local_t2p_l168_b0cb593167_4):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0 = True
    with state._heap.frame(state, (local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3, local_t2p_l168_b0cb593167_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l164_eedf7b2887_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l168_b0cb593167_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l165_e9f40e69ab_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l166_17780fbaaa_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l168_b0cb593167_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l168_b0cb593167_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9 = False
def fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5, local_t2p_l175_9a4619eb6b_6, local_t2p_l176_e12fe5541c_7):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9"
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9 = True
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5, local_t2p_l175_9a4619eb6b_6, local_t2p_l176_e12fe5541c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l174_40543aba3e_5.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("entry")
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
                        local_t2p_l177_6943ff4e80_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = local_t2p_l177_6943ff4e80_17
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                    if value_21:
                        value_23 = local_t2p_l177_6943ff4e80_17
                        value_22 = value_23
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l174_40543aba3e_5.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell("parent")
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("fiber")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l178_3fae759af4_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l178_3fae759af4_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l178_3fae759af4_30
                            value_33 = value_32.tag
                            value_34 = value_33 == 0
                            value_35 = value_34
                            if not value_34:
                                value_36 = local_t2p_l178_3fae759af4_30
                                value_37 = value_36.tag
                                value_38 = value_37 == 1
                                value_35 = value_38
                            if value_35:
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_40)
                                value_39 = value_40
                            else:
                                value_41 = local_t2p_l178_3fae759af4_30
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("entry")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                value_39 = value_44
                            value_45 = _roots.keep(value_39)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l174_40543aba3e_5.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("entry")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_46, value_51)
                        value_53 = value_52
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_22 = value_54
                    value_55 = _roots.keep(value_22)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_56)
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l176_e12fe5541c_7.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        with _roots.heap.scope_context:
                            try:
                                value_62 = _Vector([], 0)
                                local_t2p_l179_3f91bb9e57_62 = _roots.bind(_Cell(value_62))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = _roots.keep(local_t2p_l179_3f91bb9e57_62)
                            value_65 = value_64
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("next")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(True)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_59, value_61, value_66, value_67, value_68)
                        _stmt_stack[-1].append(value_69)
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l170_ee05324780_1.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l180_1b5db7117d_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l180_1b5db7117d_72
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = "showLog"
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l181_d33c509333_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l181_d33c509333_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l180_1b5db7117d_72
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l181_d33c509333_79
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l182_cadb927072_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l182_cadb927072_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_87 = local_t2p_l182_cadb927072_85
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l180_1b5db7117d_72
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l181_d33c509333_79
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_93 = local_t2p_l174_40543aba3e_5.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell("entry")
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_94, value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = "reload"
                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _roots.keep(_Vector([value_97, value_100], 2))
                            local_t2p_l183_c8ce4b4dfb_101 = _roots.bind(_Cell(value_101))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_103 = _roots.keep(local_t2p_l183_c8ce4b4dfb_101)
                        value_104 = value_103
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = value_106
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_108 = local_t2p_l176_e12fe5541c_7.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                with _roots.heap.scope_context:
                    try:
                        value_112 = _Vector([], 0)
                        local_t2p_l184_b59a86a168_112 = _roots.bind(_Cell(value_112))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = _roots.keep(local_t2p_l184_b59a86a168_112)
                    value_115 = value_114
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("next")
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(True)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_109, value_111, value_116, value_117, value_118)
                _stmt_stack[-1].append(value_119)
                _roots.operands[0].append(value_119)
                return value_119
            except (_Return, _Thrown) as _stmt_error:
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
                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_120)
                return value_120
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e = False
def fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e(state, local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1, local_t2p_l187_a8ac76b31e_2, local_t2p_l188_42f5e9db0d_3, local_t2p_l189_8a5c294126_4, local_t2p_l190_f685e4f0ec_5):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e = True
    with state._heap.frame(state, (local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1, local_t2p_l187_a8ac76b31e_2, local_t2p_l188_42f5e9db0d_3, local_t2p_l189_8a5c294126_4, local_t2p_l190_f685e4f0ec_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l185_cf50a3ed13_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l186_9ff616a9ae_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l190_f685e4f0ec_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l187_a8ac76b31e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l188_42f5e9db0d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l189_8a5c294126_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l190_f685e4f0ec_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l190_f685e4f0ec_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f = False
def fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, local_t2p_l195_c327a541d6_4, local_t2p_l196_c7afb23433_5, local_t2p_l197_205f8a75d2_6):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f"
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_74c57addc6ff, unit_8708833b1cd3, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f = True
    with state._heap.frame(state, (local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, local_t2p_l195_c327a541d6_4, local_t2p_l196_c7afb23433_5, local_t2p_l197_205f8a75d2_6,)) as _roots:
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
                local_t2p_l198_da5bf2b888_10 = value_10
                _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("legacy")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l199_7c77063e68_14 = value_14
                _roots.scopes[-1].append(local_t2p_l199_7c77063e68_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_16 = local_t2p_l197_205f8a75d2_6.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("parent")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("Entry")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("Entry")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_22, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("key")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_20, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l200_41909c15b8_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l200_41909c15b8_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l200_41909c15b8_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                    if value_34:
                        value_36 = local_t2p_l197_205f8a75d2_6.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("entry")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                        value_42 = not (value_41)
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_35 = value_44
                    else:
                        value_45 = local_t2p_l200_41909c15b8_30
                        value_35 = value_45
                    value_46 = _roots.keep(value_35)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                if value_48:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_49 = local_t2p_l197_205f8a75d2_6.get()
                                local_t2p_l201_6cec617665_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l201_6cec617665_49)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_51 = "entry"
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                local_t2p_l202_29620d5fd4_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_52)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l197_205f8a75d2_6.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell("parent")
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("Entry")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("Entry")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, value_61, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("key")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_58, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    local_t2p_l203_4e0e49947a_68 = value_68
                                    _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l201_6cec617665_49
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l202_29620d5fd4_52
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l203_4e0e49947a_68
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(True)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_71, value_73, value_75, value_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = local_t2p_l203_4e0e49947a_68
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_81 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("Inject")
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell("Inject")
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_82, value_83, value_84)
                                _stmt_stack[-1].append(value_85)
                                local_t2p_l204_5d2babe075_85 = value_85
                                _roots.scopes[-1].append(local_t2p_l204_5d2babe075_85)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l204_5d2babe075_85
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = "resolve"
                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                                _stmt_stack[-1].append(value_92)
                                local_t2p_l205_1523613f66_92 = value_92
                                _roots.scopes[-1].append(local_t2p_l205_1523613f66_92)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l204_5d2babe075_85
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l205_1523613f66_92
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                                _stmt_stack[-1].append(value_98)
                                local_t2p_l206_5d7f623191_98 = value_98
                                _roots.scopes[-1].append(local_t2p_l206_5d7f623191_98)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_100 = local_t2p_l206_5d7f623191_98
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l204_5d2babe075_85
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l205_1523613f66_92
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l197_205f8a75d2_6.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("entry")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell("options")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_110, value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell("inject")
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_113, value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l197_205f8a75d2_6.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("inject")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _roots.keep(_Vector([value_116, value_121], 2))
                                    local_t2p_l207_f203ca8f52_122 = _roots.bind(_Cell(value_122))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_124 = _roots.keep(local_t2p_l207_f203ca8f52_122)
                                value_125 = value_124
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = value_127
                    except (_Return, _Thrown) as _stmt_error:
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
                value_129 = local_t2p_l197_205f8a75d2_6.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("uid")
                _stmt_stack[-1].append(value_131)
                value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_133)
                if value_134:
                    try:
                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_135)
                        return value_135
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
                value_136 = local_t2p_l197_205f8a75d2_6.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("entry")
                _stmt_stack[-1].append(value_138)
                value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_140)
                value_142 = not (value_141)
                value_143 = value_142
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_145)
                if value_146:
                    try:
                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_147)
                        return value_147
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
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l197_205f8a75d2_6.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("parent")
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("fiber")
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_152, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l208_22c452a454_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l208_22c452a454_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_156 = local_t2p_l208_22c452a454_154
                    value_157 = value_156.tag
                    value_158 = value_157 == 0
                    value_159 = value_158
                    if not value_158:
                        value_160 = local_t2p_l208_22c452a454_154
                        value_161 = value_160.tag
                        value_162 = value_161 == 1
                        value_159 = value_162
                    if value_159:
                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_164)
                        value_163 = value_164
                    else:
                        value_165 = local_t2p_l208_22c452a454_154
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell("entry")
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_166, value_167)
                        _stmt_stack[-1].append(value_168)
                        value_163 = value_168
                    value_169 = _roots.keep(value_163)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = local_t2p_l197_205f8a75d2_6.get()
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("entry")
                _stmt_stack[-1].append(value_173)
                value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_172, value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_170, value_175)
                value_177 = value_176
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_177,))
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_179)
                if value_180:
                    try:
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_181)
                        return value_181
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
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l193_447a231ebb_2.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("registry")
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_183, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l209_724b6680cc_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l209_724b6680cc_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_187 = local_t2p_l209_724b6680cc_185
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = "has"
                        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_188, value_191)
                        _stmt_stack[-1].append(value_192)
                        local_t2p_l210_0f00f135c2_192 = value_192
                        _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_192)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_194 = local_t2p_l209_724b6680cc_185
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = local_t2p_l210_0f00f135c2_192
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_195, value_197)
                        _stmt_stack[-1].append(value_198)
                        local_t2p_l211_804722c2e7_198 = value_198
                        _roots.scopes[-1].append(local_t2p_l211_804722c2e7_198)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_200 = local_t2p_l211_804722c2e7_198
                    value_201 = _Cell(value_200)
                    _stmt_stack[-1].append(value_201)
                    value_202 = local_t2p_l209_724b6680cc_185
                    value_203 = _Cell(value_202)
                    _stmt_stack[-1].append(value_203)
                    value_204 = local_t2p_l210_0f00f135c2_192
                    value_205 = _Cell(value_204)
                    _stmt_stack[-1].append(value_205)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l197_205f8a75d2_6.get()
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell("runtime")
                            _stmt_stack[-1].append(value_208)
                            value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_207, value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = _Cell("callback")
                            _stmt_stack[-1].append(value_211)
                            value_212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_210, value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = _roots.keep(_Vector([value_213], 1))
                            local_t2p_l212_c44a312e45_214 = _roots.bind(_Cell(value_214))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_216 = _roots.keep(local_t2p_l212_c44a312e45_214)
                        value_217 = value_216
                    value_218 = _Cell(value_217)
                    _stmt_stack[-1].append(value_218)
                    value_219 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_201, value_203, value_205, value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = value_219
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                value_223 = not (value_222)
                value_224 = value_223
                value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_224,))
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_226)
                if value_227:
                    try:
                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_228)
                        return value_228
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
                value_229 = local_t2p_l197_205f8a75d2_6.get()
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell("entry")
                _stmt_stack[-1].append(value_231)
                value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_230, value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell("parent")
                _stmt_stack[-1].append(value_234)
                value_235 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_233, value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell("tree")
                _stmt_stack[-1].append(value_237)
                value_238 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_236, value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell("ctx")
                _stmt_stack[-1].append(value_240)
                value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell("fiber")
                _stmt_stack[-1].append(value_243)
                value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_242, value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("uid")
                _stmt_stack[-1].append(value_246)
                value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_245, value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_248)
                value_250 = not (value_249)
                value_251 = value_250
                value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_251,))
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_253)
                if value_254:
                    try:
                        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_255)
                        return value_255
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
                value_256 = local_t2p_l197_205f8a75d2_6.get()
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructurable_395932___4a7d06e0ff(state, value_257)
                _stmt_stack[-1].append(value_258)
                local_t2p_l213_82c75efeee_258 = value_258
                _roots.scopes[-1].append(local_t2p_l213_82c75efeee_258)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_260 = local_t2p_l198_da5bf2b888_10
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = local_t2p_l213_82c75efeee_258
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("entry")
                _stmt_stack[-1].append(value_264)
                value_265 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_263, value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_261, value_266)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_268 = local_t2p_l192_b4c235048b_1.get()
                        local_t2p_l214_0cab2ba1c0_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_268)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_270 = local_t2p_l214_0cab2ba1c0_268
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = "showLog"
                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_271, value_274)
                        _stmt_stack[-1].append(value_275)
                        local_t2p_l215_d22d0faa12_275 = value_275
                        _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_275)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_277 = local_t2p_l214_0cab2ba1c0_268
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = local_t2p_l215_d22d0faa12_275
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_278, value_280)
                        _stmt_stack[-1].append(value_281)
                        local_t2p_l216_8c17a7d239_281 = value_281
                        _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_281)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_283 = local_t2p_l216_8c17a7d239_281
                    value_284 = _Cell(value_283)
                    _stmt_stack[-1].append(value_284)
                    value_285 = local_t2p_l214_0cab2ba1c0_268
                    value_286 = _Cell(value_285)
                    _stmt_stack[-1].append(value_286)
                    value_287 = local_t2p_l215_d22d0faa12_275
                    value_288 = _Cell(value_287)
                    _stmt_stack[-1].append(value_288)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_289 = local_t2p_l198_da5bf2b888_10
                            value_290 = _Cell(value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = "unload"
                            value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
                            _stmt_stack[-1].append(value_294)
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = _roots.keep(_Vector([value_292, value_295], 2))
                            local_t2p_l217_b4ca42f6f8_296 = _roots.bind(_Cell(value_296))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_298 = _roots.keep(local_t2p_l217_b4ca42f6f8_296)
                        value_299 = value_298
                    value_300 = _Cell(value_299)
                    _stmt_stack[-1].append(value_300)
                    value_301 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_284, value_286, value_288, value_300)
                    _stmt_stack[-1].append(value_301)
                    value_302 = value_301
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_303 = local_t2p_l197_205f8a75d2_6.get()
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = _Cell("parent")
                _stmt_stack[-1].append(value_305)
                value_306 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_304, value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell("fiber")
                _stmt_stack[-1].append(value_308)
                value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_307, value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell("state")
                _stmt_stack[-1].append(value_311)
                value_312 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_310, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = 5.0
                value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_314,))
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_313, value_316)
                value_318 = value_317
                value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_318,))
                _stmt_stack[-1].append(value_319)
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_320)
                if value_321:
                    try:
                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_322)
                        return value_322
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
                value_323 = local_t2p_l198_da5bf2b888_10
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell(value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell("parent")
                _stmt_stack[-1].append(value_327)
                value_328 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_326, value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = _Cell(value_328)
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell("tree")
                _stmt_stack[-1].append(value_330)
                value_331 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_329, value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell("store")
                _stmt_stack[-1].append(value_333)
                value_334 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_332, value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell(value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = local_t2p_l198_da5bf2b888_10
                value_337 = _Cell(value_336)
                _stmt_stack[-1].append(value_337)
                value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337)
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell(value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell("options")
                _stmt_stack[-1].append(value_340)
                value_341 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_339, value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell("id")
                _stmt_stack[-1].append(value_343)
                value_344 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_342, value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_335, value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = local_t2p_l198_da5bf2b888_10
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_347, value_351)
                value_353 = not (value_352)
                value_354 = value_353
                value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_354,))
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_356)
                if value_357:
                    try:
                        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_358)
                        return value_358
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
                value_359 = local_t2p_l198_da5bf2b888_10
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell("disabled")
                _stmt_stack[-1].append(value_363)
                value_364 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_362, value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_365)
                if value_366:
                    try:
                        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_367)
                        return value_367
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
                value_368 = local_t2p_l199_7c77063e68_14
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_370 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_370)
                        local_t2p_l218_d0778f7314_370 = value_370
                        _roots.scopes[-1].append(local_t2p_l218_d0778f7314_370)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_372 = local_t2p_l218_d0778f7314_370
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = local_t2p_l198_da5bf2b888_10
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell("options")
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_377, value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_373, value_380)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_382 = local_t2p_l218_d0778f7314_370
                    value_383 = value_382
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_369, value_384)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_386 = local_t2p_l198_da5bf2b888_10
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell("options")
                        _stmt_stack[-1].append(value_390)
                        value_391 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_389, value_390)
                        _stmt_stack[-1].append(value_391)
                        local_t2p_l219_02df5149c4_391 = value_391
                        _roots.scopes[-1].append(local_t2p_l219_02df5149c4_391)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_393 = "disabled"
                        value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_393,))
                        local_t2p_l220_e44eb8cb0e_394 = value_394
                        _roots.scopes[-1].append(local_t2p_l220_e44eb8cb0e_394)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_396 = True
                            value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_396,))
                            local_t2p_l221_d6c300ab65_397 = value_397
                            _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_397)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_399 = local_t2p_l219_02df5149c4_391
                            value_400 = _Cell(value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = local_t2p_l220_e44eb8cb0e_394
                            value_402 = _Cell(value_401)
                            _stmt_stack[-1].append(value_402)
                            value_403 = local_t2p_l221_d6c300ab65_397
                            value_404 = _Cell(value_403)
                            _stmt_stack[-1].append(value_404)
                            value_405 = _Cell(True)
                            _stmt_stack[-1].append(value_405)
                            value_406 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_400, value_402, value_404, value_405)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_407 = local_t2p_l221_d6c300ab65_397
                        value_408 = value_407
                    value_409 = _roots.keep(value_408)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_410 = local_t2p_l198_da5bf2b888_10
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = _Cell("parent")
                        _stmt_stack[-1].append(value_414)
                        value_415 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_413, value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell("tree")
                        _stmt_stack[-1].append(value_417)
                        value_418 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_416, value_417)
                        _stmt_stack[-1].append(value_418)
                        local_t2p_l222_6f0d581dde_418 = value_418
                        _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_418)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_420 = local_t2p_l222_6f0d581dde_418
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = "commit"
                        value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_422,))
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_421, value_424)
                        _stmt_stack[-1].append(value_425)
                        local_t2p_l223_5ab93ccfa9_425 = value_425
                        _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_425)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_427 = local_t2p_l222_6f0d581dde_418
                        value_428 = _Cell(value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = local_t2p_l223_5ab93ccfa9_425
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_428, value_430)
                        _stmt_stack[-1].append(value_431)
                        local_t2p_l224_cf6aece5de_431 = value_431
                        _roots.scopes[-1].append(local_t2p_l224_cf6aece5de_431)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_433 = local_t2p_l224_cf6aece5de_431
                    value_434 = _Cell(value_433)
                    _stmt_stack[-1].append(value_434)
                    value_435 = local_t2p_l222_6f0d581dde_418
                    value_436 = _Cell(value_435)
                    _stmt_stack[-1].append(value_436)
                    value_437 = local_t2p_l223_5ab93ccfa9_425
                    value_438 = _Cell(value_437)
                    _stmt_stack[-1].append(value_438)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_439 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_439)
                                    local_t2p_l225_a8efe57cb0_439 = value_439
                                    _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_439)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_441 = local_t2p_l225_a8efe57cb0_439
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = _Cell("id")
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = local_t2p_l198_da5bf2b888_10
                                    value_445 = _Cell(value_444)
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = _Cell(value_446)
                                    _stmt_stack[-1].append(value_447)
                                    value_448 = _Cell("options")
                                    _stmt_stack[-1].append(value_448)
                                    value_449 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_447, value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = _Cell(value_449)
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = _Cell("id")
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_450, value_451)
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = _Cell(value_452)
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_442, value_443, value_453)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_455 = local_t2p_l225_a8efe57cb0_439
                                    value_456 = _Cell(value_455)
                                    _stmt_stack[-1].append(value_456)
                                    value_457 = _Cell("group")
                                    _stmt_stack[-1].append(value_457)
                                    value_458 = local_t2p_l198_da5bf2b888_10
                                    value_459 = _Cell(value_458)
                                    _stmt_stack[-1].append(value_459)
                                    value_460 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_459)
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = _Cell(value_460)
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = _Cell("parent")
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_461, value_462)
                                    _stmt_stack[-1].append(value_463)
                                    value_464 = _Cell(value_463)
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_456, value_457, value_464)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_466 = local_t2p_l225_a8efe57cb0_439
                                    value_467 = _Cell(value_466)
                                    _stmt_stack[-1].append(value_467)
                                    value_468 = _Cell("options")
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = local_t2p_l198_da5bf2b888_10
                                    value_470 = _Cell(value_469)
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470)
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = _Cell(value_471)
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = _Cell("options")
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_472, value_473)
                                    _stmt_stack[-1].append(value_474)
                                    value_475 = _Cell(value_474)
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_467, value_468, value_475)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_477 = local_t2p_l225_a8efe57cb0_439
                                    value_478 = _Cell(value_477)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = _Cell("legacy")
                                    _stmt_stack[-1].append(value_479)
                                    value_480 = local_t2p_l199_7c77063e68_14
                                    value_481 = _Cell(value_480)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_481)
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = _Cell(value_482)
                                    _stmt_stack[-1].append(value_483)
                                    value_484 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_478, value_479, value_483)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_485 = local_t2p_l225_a8efe57cb0_439
                                value_486 = value_485
                            value_487 = _Cell(value_486)
                            _stmt_stack[-1].append(value_487)
                            value_488 = _roots.keep(_Vector([value_487], 1))
                            local_t2p_l226_6c9e9c148d_488 = _roots.bind(_Cell(value_488))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_490 = _roots.keep(local_t2p_l226_6c9e9c148d_488)
                        value_491 = value_490
                    value_492 = _Cell(value_491)
                    _stmt_stack[-1].append(value_492)
                    value_493 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_434, value_436, value_438, value_492)
                    _stmt_stack[-1].append(value_493)
                    value_494 = value_493
            except (_Return, _Thrown) as _stmt_error:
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
                value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_495)
                return value_495
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4 = False
def fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5, local_t2p_l233_e0ea624ee3_6):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4"
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4 = True
    with state._heap.frame(state, (local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5, local_t2p_l233_e0ea624ee3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l227_2d4d13c241_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l228_6a7fb1bc94_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l229_5aaa784563_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l233_e0ea624ee3_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l230_8e22a7c75d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l231_a364d5672e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l233_e0ea624ee3_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73 = False
def fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4, local_t2p_l239_4a1fc9c484_5) -> None:
    "Generated function: fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73"
    global _linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_6cd9b1975144, unit_8708833b1cd3, unit_8bbb157562b1, unit_978244ecfe9e, unit_98de00645690, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.loader.src import internal_8c65d5718f as unit_98de00645690
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73 = True
    with state._heap.frame(state, (local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4, local_t2p_l239_4a1fc9c484_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l238_82cc8a8f4f_4.get()
                        local_t2p_l240_b2de68daa3_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l240_b2de68daa3_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l241_ea025e53d8_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l241_ea025e53d8_13
                            value_16 = value_15
                        value_12 = value_16
                    else:
                        value_17 = local_t2p_l240_b2de68daa3_7
                        value_12 = value_17
                    value_18 = _roots.keep(value_12)
                local_t2p_l242_b6edf2537f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("self")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l243_ca8ea9adc4_22 = value_22
                _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("sources")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l244_a1c0e986e2_26 = value_26
                _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l236_fe30b3e5b5_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l237_c486ecb3d7_3.get()
                        value_33 = _Cell(value_32)
                        value_34 = _Vector([value_33], 1)
                        local_t2p_l245_2dbae27358_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l245_2dbae27358_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l239_4a1fc9c484_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5(state, value_29, value_31, value_38, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("config")
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l242_b6edf2537f_18
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_43, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("envData")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                if value_53:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_55 = _Cell("JSON")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l246_0cb76d6b74_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l246_0cb76d6b74_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l246_0cb76d6b74_57
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = "parse"
                            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                            _stmt_stack[-1].append(value_64)
                            local_t2p_l247_8ba40fafca_64 = value_64
                            _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_66 = local_t2p_l246_0cb76d6b74_57
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l247_8ba40fafca_64
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                            _stmt_stack[-1].append(value_70)
                            local_t2p_l248_babe08786a_70 = value_70
                            _roots.scopes[-1].append(local_t2p_l248_babe08786a_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = local_t2p_l248_babe08786a_70
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l246_0cb76d6b74_57
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l247_8ba40fafca_64
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        with _roots.heap.scope_context:
                            try:
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_79 = _Cell(value_78)
                                value_80 = _Vector([value_79], 1)
                                local_t2p_l249_fdaedc4341_80 = _roots.bind(_Cell(value_80))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_82 = _roots.keep(local_t2p_l249_fdaedc4341_80)
                            value_83 = value_82
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = value_85
                    value_54 = value_86
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_87)
                            local_t2p_l250_56655f14ae_87 = value_87
                            _roots.scopes[-1].append(local_t2p_l250_56655f14ae_87)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l250_56655f14ae_87
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell("startTime")
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = _Cell("Date")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(True)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l251_ee109d0e5e_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_94)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l251_ee109d0e5e_94
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = "now"
                                    value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_97, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l252_8ef0626be3_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l251_ee109d0e5e_94
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l252_8ef0626be3_101
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_104, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    local_t2p_l253_976a7ba71d_107 = value_107
                                    _roots.scopes[-1].append(local_t2p_l253_976a7ba71d_107)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_109 = local_t2p_l253_976a7ba71d_107
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l251_ee109d0e5e_94
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l252_8ef0626be3_101
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                with _roots.heap.scope_context:
                                    try:
                                        value_115 = _Vector([], 0)
                                        local_t2p_l254_9eb1c5a67d_115 = _roots.bind(_Cell(value_115))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_117 = _roots.keep(local_t2p_l254_9eb1c5a67d_115)
                                    value_118 = value_117
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_110, value_112, value_114, value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = value_120
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_122)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_124 = local_t2p_l250_56655f14ae_87
                        value_125 = value_124
                    value_54 = value_125
                value_126 = _Cell(value_54)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_49, value_50, value_126)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("name")
                _stmt_stack[-1].append(value_130)
                value_131 = "loader"
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_129, value_130, value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("internal")
                _stmt_stack[-1].append(value_137)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_138 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("ModuleLoader")
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("ModuleLoader")
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_139, value_140, value_141)
                        _stmt_stack[-1].append(value_142)
                        local_t2p_l255_f3b5395029_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l255_f3b5395029_142)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l255_f3b5395029_142
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = "fromInternal"
                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_145, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l256_f6bd75e590_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_149)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l255_f3b5395029_142
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l256_f6bd75e590_149
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_152, value_154)
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l257_5f50f1db47_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_155)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_157 = local_t2p_l257_5f50f1db47_155
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = local_t2p_l255_f3b5395029_142
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = local_t2p_l256_f6bd75e590_149
                    value_162 = _Cell(value_161)
                    _stmt_stack[-1].append(value_162)
                    with _roots.heap.scope_context:
                        try:
                            value_163 = _Vector([], 0)
                            local_t2p_l258_e93f55970c_163 = _roots.bind(_Cell(value_163))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_165 = _roots.keep(local_t2p_l258_e93f55970c_163)
                        value_166 = value_165
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_158, value_160, value_162, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = value_168
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_136, value_137, value_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("builtins")
                _stmt_stack[-1].append(value_174)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_175 = _Cell("Object")
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(True)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_175, value_176)
                        _stmt_stack[-1].append(value_177)
                        local_t2p_l259_a965fa378c_177 = value_177
                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_177)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_179 = local_t2p_l259_a965fa378c_177
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = "create"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_180, value_183)
                        _stmt_stack[-1].append(value_184)
                        local_t2p_l260_14554628c3_184 = value_184
                        _roots.scopes[-1].append(local_t2p_l260_14554628c3_184)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_186 = local_t2p_l259_a965fa378c_177
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l260_14554628c3_184
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_187, value_189)
                        _stmt_stack[-1].append(value_190)
                        local_t2p_l261_2cf8e99793_190 = value_190
                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_190)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_192 = local_t2p_l261_2cf8e99793_190
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = local_t2p_l259_a965fa378c_177
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = local_t2p_l260_14554628c3_184
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    with _roots.heap.scope_context:
                        try:
                            value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_199 = _Cell(value_198)
                            value_200 = _Vector([value_199], 1)
                            local_t2p_l262_1a84a42345_200 = _roots.bind(_Cell(value_200))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_202 = _roots.keep(local_t2p_l262_1a84a42345_200)
                        value_203 = value_202
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_193, value_195, value_197, value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = value_205
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_173, value_174, value_207)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_209 = local_t2p_l242_b6edf2537f_18
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("baseUrl")
                _stmt_stack[-1].append(value_211)
                value_212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_210, value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_213)
                if value_214:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_215 = local_t2p_l235_26c22d455c_1.get()
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell(value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = _Cell("ctx")
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                                _stmt_stack[-1].append(value_218)
                                local_t2p_l263_8a9df07565_218 = value_218
                                _roots.scopes[-1].append(local_t2p_l263_8a9df07565_218)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_220 = "baseUrl"
                                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                                local_t2p_l264_f5e4a8caf5_221 = value_221
                                _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_221)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_223 = local_t2p_l242_b6edf2537f_18
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell("baseUrl")
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_224, value_225)
                                    _stmt_stack[-1].append(value_226)
                                    local_t2p_l265_b22032509d_226 = value_226
                                    _roots.scopes[-1].append(local_t2p_l265_b22032509d_226)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_228 = local_t2p_l263_8a9df07565_218
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = local_t2p_l264_f5e4a8caf5_221
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = local_t2p_l265_b22032509d_226
                                    value_233 = _Cell(value_232)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = _Cell(True)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_229, value_231, value_233, value_234)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_236 = local_t2p_l265_b22032509d_226
                                value_237 = value_236
                            value_238 = _roots.keep(value_237)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_239 = local_t2p_l243_ca8ea9adc4_22
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_240, value_242)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_244 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_247)
                value_248 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_245, value_246, value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_252 = local_t2p_l235_26c22d455c_1.get()
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell("Service")
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell("Service")
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_255, value_256, value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell("tracker")
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_259, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_263 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_263)
                                local_t2p_l266_fee92970db_263 = value_263
                                _roots.scopes[-1].append(local_t2p_l266_fee92970db_263)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_265 = local_t2p_l266_fee92970db_263
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell("associate")
                                _stmt_stack[-1].append(value_267)
                                value_268 = "loader"
                                value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_266, value_267, value_270)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_272 = local_t2p_l266_fee92970db_263
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell("property")
                                _stmt_stack[-1].append(value_274)
                                value_275 = "ctx"
                                value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                                _stmt_stack[-1].append(value_276)
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_273, value_274, value_277)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_279 = local_t2p_l266_fee92970db_263
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell("noShadow")
                                _stmt_stack[-1].append(value_281)
                                value_282 = True
                                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_282,))
                                _stmt_stack[-1].append(value_283)
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_280, value_281, value_284)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_286 = local_t2p_l266_fee92970db_263
                            value_287 = value_286
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _roots.keep(_Vector([value_253, value_262, value_288], 3))
                        local_t2p_l267_652bd99482_289 = _roots.bind(_Cell(value_289))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_291 = _roots.keep(local_t2p_l267_652bd99482_289)
                    value_292 = value_291
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(True)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_249, value_251, value_293, value_294, value_295)
                _stmt_stack[-1].append(value_296)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_297 = local_t2p_l237_c486ecb3d7_3.get()
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell("reflect")
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_298, value_299)
                        _stmt_stack[-1].append(value_300)
                        local_t2p_l268_7121389634_300 = value_300
                        _roots.scopes[-1].append(local_t2p_l268_7121389634_300)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l268_7121389634_300
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = "provide"
                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_303, value_306)
                        _stmt_stack[-1].append(value_307)
                        local_t2p_l269_2fffba3d24_307 = value_307
                        _roots.scopes[-1].append(local_t2p_l269_2fffba3d24_307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_309 = local_t2p_l268_7121389634_300
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = local_t2p_l269_2fffba3d24_307
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_310, value_312)
                        _stmt_stack[-1].append(value_313)
                        local_t2p_l270_e75ef8568a_313 = value_313
                        _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_313)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_315 = local_t2p_l270_e75ef8568a_313
                    value_316 = _Cell(value_315)
                    _stmt_stack[-1].append(value_316)
                    value_317 = local_t2p_l268_7121389634_300
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = local_t2p_l269_2fffba3d24_307
                    value_320 = _Cell(value_319)
                    _stmt_stack[-1].append(value_320)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_321 = "loader"
                            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = local_t2p_l235_26c22d455c_1.get()
                            _stmt_stack[-1].append(value_324)
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = local_t2p_l235_26c22d455c_1.get()
                            _stmt_stack[-1].append(value_326)
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                            _stmt_stack[-1].append(value_328)
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell("Service")
                            _stmt_stack[-1].append(value_330)
                            value_331 = _Cell("Service")
                            _stmt_stack[-1].append(value_331)
                            value_332 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_329, value_330, value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = _Cell(value_332)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell("check")
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_333, value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_327, value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = _roots.keep(_Vector([value_323, value_325, value_338], 3))
                            local_t2p_l271_bf8de92c10_339 = _roots.bind(_Cell(value_339))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_341 = _roots.keep(local_t2p_l271_bf8de92c10_339)
                        value_342 = value_341
                    value_343 = _Cell(value_342)
                    _stmt_stack[-1].append(value_343)
                    value_344 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_316, value_318, value_320, value_343)
                    _stmt_stack[-1].append(value_344)
                    value_345 = value_344
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_346 = local_t2p_l244_a1c0e986e2_26
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell("WeakMap")
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(True)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_348, value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                with _roots.heap.scope_context:
                    try:
                        value_352 = _Vector([], 0)
                        local_t2p_l272_de3e04135b_352 = _roots.bind(_Cell(value_352))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_354 = _roots.keep(local_t2p_l272_de3e04135b_352)
                    value_355 = value_354
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_351, value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_347, value_358)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_360 = local_t2p_l237_c486ecb3d7_3.get()
                        local_t2p_l273_599ca134c8_360 = value_360
                        _roots.scopes[-1].append(local_t2p_l273_599ca134c8_360)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_362 = local_t2p_l273_599ca134c8_360
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = "on"
                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_364,))
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_363, value_366)
                        _stmt_stack[-1].append(value_367)
                        local_t2p_l274_814c01004e_367 = value_367
                        _roots.scopes[-1].append(local_t2p_l274_814c01004e_367)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_369 = local_t2p_l273_599ca134c8_360
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = local_t2p_l274_814c01004e_367
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_370, value_372)
                        _stmt_stack[-1].append(value_373)
                        local_t2p_l275_13f950b6f8_373 = value_373
                        _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_373)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_375 = local_t2p_l275_13f950b6f8_373
                    value_376 = _Cell(value_375)
                    _stmt_stack[-1].append(value_376)
                    value_377 = local_t2p_l273_599ca134c8_360
                    value_378 = _Cell(value_377)
                    _stmt_stack[-1].append(value_378)
                    value_379 = local_t2p_l274_814c01004e_367
                    value_380 = _Cell(value_379)
                    _stmt_stack[-1].append(value_380)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_381 = "internal/config"
                            value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                            _stmt_stack[-1].append(value_382)
                            value_383 = _Cell(value_382)
                            _stmt_stack[-1].append(value_383)
                            value_384 = _Cell("")
                            _stmt_stack[-1].append(value_384)
                            value_385 = _Cell(2.0)
                            _stmt_stack[-1].append(value_385)
                            value_386 = _Cell("")
                            _stmt_stack[-1].append(value_386)
                            value_387 = _Cell(False)
                            _stmt_stack[-1].append(value_387)
                            value_388 = _Cell(True)
                            _stmt_stack[-1].append(value_388)
                            value_389 = local_t2p_l234_99f8724dff_0.get()
                            _stmt_stack[-1].append(value_389)
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = local_t2p_l244_a1c0e986e2_26
                            value_392 = _Cell(value_391)
                            _stmt_stack[-1].append(value_392)
                            def value_393(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_394 = capture0.get()
                                    value_395 = _Cell(value_394)
                                    value_396 = capture1.get()
                                    value_397 = _Cell(value_396)
                                    return value_393(value_395, value_397)
                                return _Function(fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc), (state, capture0, capture1,))
                            value_398 = _roots.keep(value_393(value_390, value_392))
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            value_400 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_384, value_385, value_386, value_387, value_388, value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_402 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_402)
                                    local_t2p_l276_55f02fefb6_402 = value_402
                                    _roots.scopes[-1].append(local_t2p_l276_55f02fefb6_402)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_404 = local_t2p_l276_55f02fefb6_402
                                    value_405 = _Cell(value_404)
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = _Cell("prepend")
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = True
                                    value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_407,))
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = _Cell(value_408)
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_405, value_406, value_409)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_411 = local_t2p_l276_55f02fefb6_402
                                value_412 = value_411
                            value_413 = _Cell(value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = _roots.keep(_Vector([value_383, value_401, value_413], 3))
                            local_t2p_l277_0aa4415d08_414 = _roots.bind(_Cell(value_414))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_416 = _roots.keep(local_t2p_l277_0aa4415d08_414)
                        value_417 = value_416
                    value_418 = _Cell(value_417)
                    _stmt_stack[-1].append(value_418)
                    value_419 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_376, value_378, value_380, value_418)
                    _stmt_stack[-1].append(value_419)
                    value_420 = value_419
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_421 = local_t2p_l237_c486ecb3d7_3.get()
                        local_t2p_l278_ed361bf816_421 = value_421
                        _roots.scopes[-1].append(local_t2p_l278_ed361bf816_421)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_423 = local_t2p_l278_ed361bf816_421
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = "on"
                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_425,))
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_424, value_427)
                        _stmt_stack[-1].append(value_428)
                        local_t2p_l279_6d31a1df08_428 = value_428
                        _roots.scopes[-1].append(local_t2p_l279_6d31a1df08_428)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_430 = local_t2p_l278_ed361bf816_421
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        value_432 = local_t2p_l279_6d31a1df08_428
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_431, value_433)
                        _stmt_stack[-1].append(value_434)
                        local_t2p_l280_ccb2842d97_434 = value_434
                        _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_434)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_436 = local_t2p_l280_ccb2842d97_434
                    value_437 = _Cell(value_436)
                    _stmt_stack[-1].append(value_437)
                    value_438 = local_t2p_l278_ed361bf816_421
                    value_439 = _Cell(value_438)
                    _stmt_stack[-1].append(value_439)
                    value_440 = local_t2p_l279_6d31a1df08_428
                    value_441 = _Cell(value_440)
                    _stmt_stack[-1].append(value_441)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_442 = "internal/config"
                            value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_442,))
                            _stmt_stack[-1].append(value_443)
                            value_444 = _Cell(value_443)
                            _stmt_stack[-1].append(value_444)
                            value_445 = _Cell("")
                            _stmt_stack[-1].append(value_445)
                            value_446 = _Cell(2.0)
                            _stmt_stack[-1].append(value_446)
                            value_447 = _Cell("")
                            _stmt_stack[-1].append(value_447)
                            value_448 = _Cell(False)
                            _stmt_stack[-1].append(value_448)
                            value_449 = _Cell(True)
                            _stmt_stack[-1].append(value_449)
                            value_450 = local_t2p_l234_99f8724dff_0.get()
                            _stmt_stack[-1].append(value_450)
                            value_451 = _Cell(value_450)
                            _stmt_stack[-1].append(value_451)
                            value_452 = local_t2p_l244_a1c0e986e2_26
                            value_453 = _Cell(value_452)
                            _stmt_stack[-1].append(value_453)
                            def value_454(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_455 = capture0.get()
                                    value_456 = _Cell(value_455)
                                    value_457 = capture1.get()
                                    value_458 = _Cell(value_457)
                                    return value_454(value_456, value_458)
                                return _Function(fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72), (state, capture0, capture1,))
                            value_459 = _roots.keep(value_454(value_451, value_453))
                            value_460 = _Cell(value_459)
                            _stmt_stack[-1].append(value_460)
                            value_461 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_445, value_446, value_447, value_448, value_449, value_460)
                            _stmt_stack[-1].append(value_461)
                            value_462 = _Cell(value_461)
                            _stmt_stack[-1].append(value_462)
                            value_463 = _roots.keep(_Vector([value_444, value_462], 2))
                            local_t2p_l281_864fd093f5_463 = _roots.bind(_Cell(value_463))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_465 = _roots.keep(local_t2p_l281_864fd093f5_463)
                        value_466 = value_465
                    value_467 = _Cell(value_466)
                    _stmt_stack[-1].append(value_467)
                    value_468 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_437, value_439, value_441, value_467)
                    _stmt_stack[-1].append(value_468)
                    value_469 = value_468
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_470 = local_t2p_l237_c486ecb3d7_3.get()
                        local_t2p_l282_eccd916f33_470 = value_470
                        _roots.scopes[-1].append(local_t2p_l282_eccd916f33_470)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_472 = local_t2p_l282_eccd916f33_470
                        value_473 = _Cell(value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = "on"
                        value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
                        _stmt_stack[-1].append(value_475)
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_473, value_476)
                        _stmt_stack[-1].append(value_477)
                        local_t2p_l283_a60f7df81f_477 = value_477
                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_477)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_479 = local_t2p_l282_eccd916f33_470
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = local_t2p_l283_a60f7df81f_477
                        value_482 = _Cell(value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_480, value_482)
                        _stmt_stack[-1].append(value_483)
                        local_t2p_l284_dfa7d30a39_483 = value_483
                        _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_483)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_485 = local_t2p_l284_dfa7d30a39_483
                    value_486 = _Cell(value_485)
                    _stmt_stack[-1].append(value_486)
                    value_487 = local_t2p_l282_eccd916f33_470
                    value_488 = _Cell(value_487)
                    _stmt_stack[-1].append(value_488)
                    value_489 = local_t2p_l283_a60f7df81f_477
                    value_490 = _Cell(value_489)
                    _stmt_stack[-1].append(value_490)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_491 = "internal/commit"
                            value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_491,))
                            _stmt_stack[-1].append(value_492)
                            value_493 = _Cell(value_492)
                            _stmt_stack[-1].append(value_493)
                            value_494 = _Cell("")
                            _stmt_stack[-1].append(value_494)
                            value_495 = _Cell(2.0)
                            _stmt_stack[-1].append(value_495)
                            value_496 = _Cell("")
                            _stmt_stack[-1].append(value_496)
                            value_497 = _Cell(False)
                            _stmt_stack[-1].append(value_497)
                            value_498 = _Cell(True)
                            _stmt_stack[-1].append(value_498)
                            value_499 = local_t2p_l234_99f8724dff_0.get()
                            _stmt_stack[-1].append(value_499)
                            value_500 = _Cell(value_499)
                            _stmt_stack[-1].append(value_500)
                            def value_501(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_502 = capture0.get()
                                    value_503 = _Cell(value_502)
                                    return value_501(value_503)
                                return _Function(fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0), (state, capture0,))
                            value_504 = _roots.keep(value_501(value_500))
                            value_505 = _Cell(value_504)
                            _stmt_stack[-1].append(value_505)
                            value_506 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_494, value_495, value_496, value_497, value_498, value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = _Cell(value_506)
                            _stmt_stack[-1].append(value_507)
                            value_508 = _roots.keep(_Vector([value_493, value_507], 2))
                            local_t2p_l285_2425caa580_508 = _roots.bind(_Cell(value_508))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_510 = _roots.keep(local_t2p_l285_2425caa580_508)
                        value_511 = value_510
                    value_512 = _Cell(value_511)
                    _stmt_stack[-1].append(value_512)
                    value_513 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_486, value_488, value_490, value_512)
                    _stmt_stack[-1].append(value_513)
                    value_514 = value_513
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_515 = local_t2p_l237_c486ecb3d7_3.get()
                        local_t2p_l286_8dc26dbca8_515 = value_515
                        _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_515)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_517 = local_t2p_l286_8dc26dbca8_515
                        value_518 = _Cell(value_517)
                        _stmt_stack[-1].append(value_518)
                        value_519 = "on"
                        value_520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_519,))
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_518, value_521)
                        _stmt_stack[-1].append(value_522)
                        local_t2p_l287_01dde00aec_522 = value_522
                        _roots.scopes[-1].append(local_t2p_l287_01dde00aec_522)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_524 = local_t2p_l286_8dc26dbca8_515
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = local_t2p_l287_01dde00aec_522
                        value_527 = _Cell(value_526)
                        _stmt_stack[-1].append(value_527)
                        value_528 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_525, value_527)
                        _stmt_stack[-1].append(value_528)
                        local_t2p_l288_8122bdc4d3_528 = value_528
                        _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_528)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_530 = local_t2p_l288_8122bdc4d3_528
                    value_531 = _Cell(value_530)
                    _stmt_stack[-1].append(value_531)
                    value_532 = local_t2p_l286_8dc26dbca8_515
                    value_533 = _Cell(value_532)
                    _stmt_stack[-1].append(value_533)
                    value_534 = local_t2p_l287_01dde00aec_522
                    value_535 = _Cell(value_534)
                    _stmt_stack[-1].append(value_535)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_536 = "internal/update"
                            value_537 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_536,))
                            _stmt_stack[-1].append(value_537)
                            value_538 = _Cell(value_537)
                            _stmt_stack[-1].append(value_538)
                            value_539 = _Cell("")
                            _stmt_stack[-1].append(value_539)
                            value_540 = _Cell(2.0)
                            _stmt_stack[-1].append(value_540)
                            value_541 = _Cell("")
                            _stmt_stack[-1].append(value_541)
                            value_542 = _Cell(True)
                            _stmt_stack[-1].append(value_542)
                            value_543 = _Cell(True)
                            _stmt_stack[-1].append(value_543)
                            value_544 = local_t2p_l234_99f8724dff_0.get()
                            _stmt_stack[-1].append(value_544)
                            value_545 = _Cell(value_544)
                            _stmt_stack[-1].append(value_545)
                            value_546 = local_t2p_l243_ca8ea9adc4_22
                            value_547 = _Cell(value_546)
                            _stmt_stack[-1].append(value_547)
                            def value_548(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_549 = capture0.get()
                                    value_550 = _Cell(value_549)
                                    value_551 = capture1.get()
                                    value_552 = _Cell(value_551)
                                    return value_548(value_550, value_552)
                                return _Function(fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e), (state, capture0, capture1,))
                            value_553 = _roots.keep(value_548(value_545, value_547))
                            value_554 = _Cell(value_553)
                            _stmt_stack[-1].append(value_554)
                            value_555 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_539, value_540, value_541, value_542, value_543, value_554)
                            _stmt_stack[-1].append(value_555)
                            value_556 = _Cell(value_555)
                            _stmt_stack[-1].append(value_556)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_557 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_557)
                                    local_t2p_l289_4cb4af9464_557 = value_557
                                    _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_557)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_559 = local_t2p_l289_4cb4af9464_557
                                    value_560 = _Cell(value_559)
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = _Cell("global")
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = True
                                    value_563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_562,))
                                    _stmt_stack[-1].append(value_563)
                                    value_564 = _Cell(value_563)
                                    _stmt_stack[-1].append(value_564)
                                    value_565 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_560, value_561, value_564)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_566 = local_t2p_l289_4cb4af9464_557
                                value_567 = value_566
                            value_568 = _Cell(value_567)
                            _stmt_stack[-1].append(value_568)
                            value_569 = _roots.keep(_Vector([value_538, value_556, value_568], 3))
                            local_t2p_l290_3751000242_569 = _roots.bind(_Cell(value_569))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_571 = _roots.keep(local_t2p_l290_3751000242_569)
                        value_572 = value_571
                    value_573 = _Cell(value_572)
                    _stmt_stack[-1].append(value_573)
                    value_574 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_531, value_533, value_535, value_573)
                    _stmt_stack[-1].append(value_574)
                    value_575 = value_574
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_576 = local_t2p_l237_c486ecb3d7_3.get()
                        local_t2p_l291_5809a249c8_576 = value_576
                        _roots.scopes[-1].append(local_t2p_l291_5809a249c8_576)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_578 = local_t2p_l291_5809a249c8_576
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        value_580 = "on"
                        value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_580,))
                        _stmt_stack[-1].append(value_581)
                        value_582 = _Cell(value_581)
                        _stmt_stack[-1].append(value_582)
                        value_583 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_579, value_582)
                        _stmt_stack[-1].append(value_583)
                        local_t2p_l292_88a9b18506_583 = value_583
                        _roots.scopes[-1].append(local_t2p_l292_88a9b18506_583)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_585 = local_t2p_l291_5809a249c8_576
                        value_586 = _Cell(value_585)
                        _stmt_stack[-1].append(value_586)
                        value_587 = local_t2p_l292_88a9b18506_583
                        value_588 = _Cell(value_587)
                        _stmt_stack[-1].append(value_588)
                        value_589 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_586, value_588)
                        _stmt_stack[-1].append(value_589)
                        local_t2p_l293_f687b2b006_589 = value_589
                        _roots.scopes[-1].append(local_t2p_l293_f687b2b006_589)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_591 = local_t2p_l293_f687b2b006_589
                    value_592 = _Cell(value_591)
                    _stmt_stack[-1].append(value_592)
                    value_593 = local_t2p_l291_5809a249c8_576
                    value_594 = _Cell(value_593)
                    _stmt_stack[-1].append(value_594)
                    value_595 = local_t2p_l292_88a9b18506_583
                    value_596 = _Cell(value_595)
                    _stmt_stack[-1].append(value_596)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_597 = "internal/plugin"
                            value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_597,))
                            _stmt_stack[-1].append(value_598)
                            value_599 = _Cell(value_598)
                            _stmt_stack[-1].append(value_599)
                            value_600 = _Cell("")
                            _stmt_stack[-1].append(value_600)
                            value_601 = _Cell(1.0)
                            _stmt_stack[-1].append(value_601)
                            value_602 = _Cell("")
                            _stmt_stack[-1].append(value_602)
                            value_603 = _Cell(False)
                            _stmt_stack[-1].append(value_603)
                            value_604 = _Cell(True)
                            _stmt_stack[-1].append(value_604)
                            value_605 = local_t2p_l234_99f8724dff_0.get()
                            _stmt_stack[-1].append(value_605)
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            value_607 = local_t2p_l235_26c22d455c_1.get()
                            _stmt_stack[-1].append(value_607)
                            value_608 = _Cell(value_607)
                            _stmt_stack[-1].append(value_608)
                            value_609 = local_t2p_l237_c486ecb3d7_3.get()
                            _stmt_stack[-1].append(value_609)
                            value_610 = _Cell(value_609)
                            _stmt_stack[-1].append(value_610)
                            def value_611(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_612 = capture0.get()
                                    value_613 = _Cell(value_612)
                                    value_614 = capture1.get()
                                    value_615 = _storage._copy_e18b50ad06c684(value_614, True)
                                    value_616 = _Cell(value_615)
                                    value_617 = capture2.get()
                                    value_618 = _storage._copy_e18b50ad06c684(value_617, True)
                                    value_619 = _Cell(value_618)
                                    return value_611(value_613, value_616, value_619)
                                return _Function(fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4), (state, capture0, capture1, capture2,))
                            value_620 = _roots.keep(value_611(value_606, value_608, value_610))
                            value_621 = _Cell(value_620)
                            _stmt_stack[-1].append(value_621)
                            value_622 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_600, value_601, value_602, value_603, value_604, value_621)
                            _stmt_stack[-1].append(value_622)
                            value_623 = _Cell(value_622)
                            _stmt_stack[-1].append(value_623)
                            value_624 = _roots.keep(_Vector([value_599, value_623], 2))
                            local_t2p_l294_45012bf809_624 = _roots.bind(_Cell(value_624))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_626 = _roots.keep(local_t2p_l294_45012bf809_624)
                        value_627 = value_626
                    value_628 = _Cell(value_627)
                    _stmt_stack[-1].append(value_628)
                    value_629 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_592, value_594, value_596, value_628)
                    _stmt_stack[-1].append(value_629)
                    value_630 = value_629
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_631 = local_t2p_l237_c486ecb3d7_3.get()
                        local_t2p_l295_2000fa4f39_631 = value_631
                        _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_631)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_633 = local_t2p_l295_2000fa4f39_631
                        value_634 = _Cell(value_633)
                        _stmt_stack[-1].append(value_634)
                        value_635 = "plugin"
                        value_636 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_635,))
                        _stmt_stack[-1].append(value_636)
                        value_637 = _Cell(value_636)
                        _stmt_stack[-1].append(value_637)
                        value_638 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_634, value_637)
                        _stmt_stack[-1].append(value_638)
                        local_t2p_l296_e9b6d1fa5b_638 = value_638
                        _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_638)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_640 = local_t2p_l295_2000fa4f39_631
                        value_641 = _Cell(value_640)
                        _stmt_stack[-1].append(value_641)
                        value_642 = local_t2p_l296_e9b6d1fa5b_638
                        value_643 = _Cell(value_642)
                        _stmt_stack[-1].append(value_643)
                        value_644 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_641, value_643)
                        _stmt_stack[-1].append(value_644)
                        local_t2p_l297_2848b409cc_644 = value_644
                        _roots.scopes[-1].append(local_t2p_l297_2848b409cc_644)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_646 = local_t2p_l297_2848b409cc_644
                    value_647 = _Cell(value_646)
                    _stmt_stack[-1].append(value_647)
                    value_648 = local_t2p_l295_2000fa4f39_631
                    value_649 = _Cell(value_648)
                    _stmt_stack[-1].append(value_649)
                    value_650 = local_t2p_l296_e9b6d1fa5b_638
                    value_651 = _Cell(value_650)
                    _stmt_stack[-1].append(value_651)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_652 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
                            _stmt_stack[-1].append(value_652)
                            value_653 = _Cell(value_652)
                            _stmt_stack[-1].append(value_653)
                            value_654 = _Cell("default")
                            _stmt_stack[-1].append(value_654)
                            value_655 = _Cell("isolate")
                            _stmt_stack[-1].append(value_655)
                            value_656 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_653, value_654, value_655)
                            _stmt_stack[-1].append(value_656)
                            value_657 = _Cell(value_656)
                            _stmt_stack[-1].append(value_657)
                            value_658 = _roots.keep(_Vector([value_657], 1))
                            local_t2p_l298_485020c907_658 = _roots.bind(_Cell(value_658))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_660 = _roots.keep(local_t2p_l298_485020c907_658)
                        value_661 = value_660
                    value_662 = _Cell(value_661)
                    _stmt_stack[-1].append(value_662)
                    value_663 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_647, value_649, value_651, value_662)
                    _stmt_stack[-1].append(value_663)
                    value_664 = value_663
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217 = False
def fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217(state, local_t2p_l299_75376850f1_0, local_t2p_l300_5837fcac6d_1, local_t2p_l301_ffbfeb1fe0_2, local_t2p_l302_10e8864d93_3, local_t2p_l303_3e82642130_4):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217"
    global _linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217 = True
    with state._heap.frame(state, (local_t2p_l299_75376850f1_0, local_t2p_l300_5837fcac6d_1, local_t2p_l301_ffbfeb1fe0_2, local_t2p_l302_10e8864d93_3, local_t2p_l303_3e82642130_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l299_75376850f1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l301_ffbfeb1fe0_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l300_5837fcac6d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l302_10e8864d93_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l302_10e8864d93_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l303_3e82642130_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73(state, value_7, value_9, value_11, value_16, value_21, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_loader_src_index_ts_t2p_module_re_07999ba453(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_07999ba453"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_index_ts_t2p_default_e_dda9349721.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f = False
def fn_vendor_loader_src_index_ts__initializati_86e4e4160f(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts__initializati_86e4e4160f"
    global _linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf), (state, ))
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
                value_10 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca), (state, ))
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
                value_19 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/loader/src/index.ts")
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

_linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f = False
def fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f(state):
    "Generated function: fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f"
    global _linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Loader")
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

_linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b = False
def fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b"
    global _linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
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

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f = False
def fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f = True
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

def fn_vendor_loader_src_index_ts__initializati_b1b1764ea5(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts__initializati_b1b1764ea5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_loader_src_index_ts__initializati_86e4e4160f(state)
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
