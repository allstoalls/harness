# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff = False
def fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff(state) -> None:
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff, unit_218395ffc2aa, unit_232313f05355, unit_276400ce220d, unit_360b8c955253, unit_3d0c4d3b503e, unit_442f0345e603, unit_4d89f1d7a209, unit_5277b7643e3c, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8072cb8ae5db, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cf188636877f, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e452c0ea81a7, unit_ebcdcb486816, unit_f2361ae0656e, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_f50538ca2d77, unit_f5cfba8240aa, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_a as unit_442f0345e603
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_e as unit_5277b7643e3c
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_d as unit_e452c0ea81a7
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_2 as unit_ebcdcb486816
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_6 as unit_f2361ae0656e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_0 as unit_f50538ca2d77
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_1 as unit_f5cfba8240aa
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l10_bfb1783f2d_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_3)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l10_bfb1783f2d_3
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("s")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("s")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(1.0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("")
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        def value_13():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_13()
                            return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_8, value_9, value_10, value_11, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_6, value_7, value_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l10_bfb1783f2d_3
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("d")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("d")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(1.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        def value_27():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_27()
                            return _Function(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3, invoke, clone, state._function_code(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3), (state, ))
                        value_28 = _roots.keep(value_27())
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_22, value_23, value_24, value_25, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_20, value_21, value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l10_bfb1783f2d_3
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("i")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("i")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(1.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        def value_41():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_41()
                            return _Function(unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47, invoke, clone, state._function_code(unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47), (state, ))
                        value_42 = _roots.keep(value_41())
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_36, value_37, value_38, value_39, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l10_bfb1783f2d_3
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("f")
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("f")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(1.0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(True)
                        _stmt_stack[-1].append(value_54)
                        def value_55():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e452c0ea81a7.fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_55()
                            return _Function(unit_e452c0ea81a7.fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845, invoke, clone, state._function_code(unit_e452c0ea81a7.fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845), (state, ))
                        value_56 = _roots.keep(value_55())
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_50, value_51, value_52, value_53, value_54, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_48, value_49, value_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l10_bfb1783f2d_3
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("o")
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("o")
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(1.0)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(False)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(True)
                        _stmt_stack[-1].append(value_68)
                        def value_69():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_69()
                            return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b), (state, ))
                        value_70 = _roots.keep(value_69())
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_64, value_65, value_66, value_67, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l10_bfb1783f2d_3
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("O")
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("O")
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(1.0)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("")
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(False)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(True)
                        _stmt_stack[-1].append(value_82)
                        def value_83():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f50538ca2d77.fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_83()
                            return _Function(unit_f50538ca2d77.fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b, invoke, clone, state._function_code(unit_f50538ca2d77.fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b), (state, ))
                        value_84 = _roots.keep(value_83())
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_78, value_79, value_80, value_81, value_82, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_76, value_77, value_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l10_bfb1783f2d_3
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("c")
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("c")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(0.0)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("")
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(True)
                        _stmt_stack[-1].append(value_96)
                        def value_97():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_97()
                            return _Function(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916, invoke, clone, state._function_code(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916), (state, ))
                        value_98 = _roots.keep(value_97())
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_92, value_93, value_94, value_95, value_96, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l10_bfb1783f2d_3
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("C")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("C")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(3.0)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(False)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(True)
                        _stmt_stack[-1].append(value_110)
                        def value_111():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_111()
                            return _Function(unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697, invoke, clone, state._function_code(unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697), (state, ))
                        value_112 = _roots.keep(value_111())
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_106, value_107, value_108, value_109, value_110, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_104, value_105, value_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = local_t2p_l10_bfb1783f2d_3
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_119)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_121 = state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_123 = _Cell("Logger")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(False)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_123, value_124)
                        _stmt_stack[-1].append(value_125)
                        local_t2p_l11_3de17e38ad_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_125)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l12_ce5cecb714_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_127)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_129 = _Cell("Logger")
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l11_3de17e38ad_125
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        def value_132(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_133 = capture0.get()
                                value_134 = _Cell(value_133)
                                return value_132(value_134)
                            return _Function(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea, invoke, clone, state._function_code(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea), (state, capture0,))
                        value_135 = _roots.keep(value_132(value_131))
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l12_ce5cecb714_127
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_129, value_136, value_138)
                        _stmt_stack[-1].append(value_139)
                        local_t2p_l13_7c5e0b83ce_139 = value_139
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_139)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_141 = local_t2p_l13_7c5e0b83ce_139
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell("prototype")
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_142, value_143)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l14_1e0578a88a_144 = value_144
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_144)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l13_7c5e0b83ce_139
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("color")
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("color")
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(3.0)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l11_3de17e38ad_125
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        def value_153(capture0):
                            def invoke(argument1, argument2):
                                return unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_154 = capture0.get()
                                value_155 = _Cell(value_154)
                                return value_153(value_155)
                            return _Function(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d, invoke, clone, state._function_code(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d), (state, capture0,))
                        value_156 = _roots.keep(value_153(value_152))
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_149, value_150, value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_147, value_148, value_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l13_7c5e0b83ce_139
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell("code")
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell("code")
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(2.0)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l11_3de17e38ad_125
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        def value_168(capture0):
                            def invoke(argument1, argument2):
                                return unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_169 = capture0.get()
                                value_170 = _Cell(value_169)
                                return value_168(value_170)
                            return _Function(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b, invoke, clone, state._function_code(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b), (state, capture0,))
                        value_171 = _roots.keep(value_168(value_167))
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_164, value_165, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_162, value_163, value_174)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l13_7c5e0b83ce_139
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("format")
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("format")
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(2.0)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l11_3de17e38ad_125
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        def value_183(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_184 = capture0.get()
                                value_185 = _Cell(value_184)
                                return value_183(value_185)
                            return _Function(fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d, invoke, clone, state._function_code(fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d), (state, capture0,))
                        value_186 = _roots.keep(value_183(value_182))
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_179, value_180, value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_177, value_178, value_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_191 = local_t2p_l14_1e0578a88a_144
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell("_method")
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell("_method")
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(2.0)
                        _stmt_stack[-1].append(value_195)
                        value_196 = local_t2p_l11_3de17e38ad_125
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        def value_198(capture0):
                            def invoke(argument1, argument2):
                                return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_199 = capture0.get()
                                value_200 = _Cell(value_199)
                                return value_198(value_200)
                            return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a), (state, capture0,))
                        value_201 = _roots.keep(value_198(value_197))
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_194, value_195, value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_192, value_193, value_204)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_206 = local_t2p_l11_3de17e38ad_125
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = local_t2p_l13_7c5e0b83ce_139
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_207, value_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_211 = local_t2p_l13_7c5e0b83ce_139
                    value_212 = value_211
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_213)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_215 = state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34.get()
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                with _roots.heap.scope_context:
                    try:
                        value_217 = 6.0
                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_217,))
                        value_219 = _Cell(value_218)
                        value_220 = 2.0
                        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_220,))
                        value_222 = _Cell(value_221)
                        value_223 = 3.0
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_223,))
                        value_225 = _Cell(value_224)
                        value_226 = 4.0
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_226,))
                        value_228 = _Cell(value_227)
                        value_229 = 5.0
                        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_229,))
                        value_231 = _Cell(value_230)
                        value_232 = 1.0
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_232,))
                        value_234 = _Cell(value_233)
                        value_235 = _Vector([value_219, value_222, value_225, value_228, value_231, value_234], 6)
                        local_t2p_l15_c11a0aeb31_235 = _roots.bind(_Cell(value_235))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_237 = _roots.keep(local_t2p_l15_c11a0aeb31_235)
                    value_238 = value_237
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_216, value_241)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_243 = state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7.get()
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                with _roots.heap.scope_context:
                    try:
                        value_245 = 20.0
                        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_245,))
                        value_247 = _Cell(value_246)
                        value_248 = 21.0
                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_248,))
                        value_250 = _Cell(value_249)
                        value_251 = 26.0
                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_251,))
                        value_253 = _Cell(value_252)
                        value_254 = 27.0
                        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_254,))
                        value_256 = _Cell(value_255)
                        value_257 = 32.0
                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_257,))
                        value_259 = _Cell(value_258)
                        value_260 = 33.0
                        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_260,))
                        value_262 = _Cell(value_261)
                        value_263 = 38.0
                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_263,))
                        value_265 = _Cell(value_264)
                        value_266 = 39.0
                        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_266,))
                        value_268 = _Cell(value_267)
                        value_269 = 40.0
                        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_269,))
                        value_271 = _Cell(value_270)
                        value_272 = 41.0
                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_272,))
                        value_274 = _Cell(value_273)
                        value_275 = 42.0
                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_275,))
                        value_277 = _Cell(value_276)
                        value_278 = 43.0
                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_278,))
                        value_280 = _Cell(value_279)
                        value_281 = 44.0
                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_281,))
                        value_283 = _Cell(value_282)
                        value_284 = 45.0
                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_284,))
                        value_286 = _Cell(value_285)
                        value_287 = 56.0
                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_287,))
                        value_289 = _Cell(value_288)
                        value_290 = 57.0
                        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_290,))
                        value_292 = _Cell(value_291)
                        value_293 = 62.0
                        value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_293,))
                        value_295 = _Cell(value_294)
                        value_296 = 63.0
                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_296,))
                        value_298 = _Cell(value_297)
                        value_299 = 68.0
                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_299,))
                        value_301 = _Cell(value_300)
                        value_302 = 69.0
                        value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_302,))
                        value_304 = _Cell(value_303)
                        value_305 = 74.0
                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_305,))
                        value_307 = _Cell(value_306)
                        value_308 = 75.0
                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_308,))
                        value_310 = _Cell(value_309)
                        value_311 = 76.0
                        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_311,))
                        value_313 = _Cell(value_312)
                        value_314 = 77.0
                        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_314,))
                        value_316 = _Cell(value_315)
                        value_317 = 78.0
                        value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_317,))
                        value_319 = _Cell(value_318)
                        value_320 = 79.0
                        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_320,))
                        value_322 = _Cell(value_321)
                        value_323 = 80.0
                        value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_323,))
                        value_325 = _Cell(value_324)
                        value_326 = 81.0
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_326,))
                        value_328 = _Cell(value_327)
                        value_329 = 92.0
                        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_329,))
                        value_331 = _Cell(value_330)
                        value_332 = 93.0
                        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_332,))
                        value_334 = _Cell(value_333)
                        value_335 = 98.0
                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_335,))
                        value_337 = _Cell(value_336)
                        value_338 = 99.0
                        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_338,))
                        value_340 = _Cell(value_339)
                        value_341 = 112.0
                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_341,))
                        value_343 = _Cell(value_342)
                        value_344 = 113.0
                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_344,))
                        value_346 = _Cell(value_345)
                        value_347 = 129.0
                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_347,))
                        value_349 = _Cell(value_348)
                        value_350 = 134.0
                        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_350,))
                        value_352 = _Cell(value_351)
                        value_353 = 135.0
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_353,))
                        value_355 = _Cell(value_354)
                        value_356 = 148.0
                        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_356,))
                        value_358 = _Cell(value_357)
                        value_359 = 149.0
                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_359,))
                        value_361 = _Cell(value_360)
                        value_362 = 160.0
                        value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_362,))
                        value_364 = _Cell(value_363)
                        value_365 = 161.0
                        value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_365,))
                        value_367 = _Cell(value_366)
                        value_368 = 162.0
                        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_368,))
                        value_370 = _Cell(value_369)
                        value_371 = 163.0
                        value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_371,))
                        value_373 = _Cell(value_372)
                        value_374 = 164.0
                        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_374,))
                        value_376 = _Cell(value_375)
                        value_377 = 165.0
                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_377,))
                        value_379 = _Cell(value_378)
                        value_380 = 166.0
                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_380,))
                        value_382 = _Cell(value_381)
                        value_383 = 167.0
                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_383,))
                        value_385 = _Cell(value_384)
                        value_386 = 168.0
                        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_386,))
                        value_388 = _Cell(value_387)
                        value_389 = 169.0
                        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_389,))
                        value_391 = _Cell(value_390)
                        value_392 = 170.0
                        value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_392,))
                        value_394 = _Cell(value_393)
                        value_395 = 171.0
                        value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_395,))
                        value_397 = _Cell(value_396)
                        value_398 = 172.0
                        value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_398,))
                        value_400 = _Cell(value_399)
                        value_401 = 173.0
                        value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_401,))
                        value_403 = _Cell(value_402)
                        value_404 = 178.0
                        value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_404,))
                        value_406 = _Cell(value_405)
                        value_407 = 179.0
                        value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_407,))
                        value_409 = _Cell(value_408)
                        value_410 = 184.0
                        value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_410,))
                        value_412 = _Cell(value_411)
                        value_413 = 185.0
                        value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_413,))
                        value_415 = _Cell(value_414)
                        value_416 = 196.0
                        value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_416,))
                        value_418 = _Cell(value_417)
                        value_419 = 197.0
                        value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_419,))
                        value_421 = _Cell(value_420)
                        value_422 = 198.0
                        value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_422,))
                        value_424 = _Cell(value_423)
                        value_425 = 199.0
                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_425,))
                        value_427 = _Cell(value_426)
                        value_428 = 200.0
                        value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_428,))
                        value_430 = _Cell(value_429)
                        value_431 = 201.0
                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_431,))
                        value_433 = _Cell(value_432)
                        value_434 = 202.0
                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_434,))
                        value_436 = _Cell(value_435)
                        value_437 = 203.0
                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_437,))
                        value_439 = _Cell(value_438)
                        value_440 = 204.0
                        value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_440,))
                        value_442 = _Cell(value_441)
                        value_443 = 205.0
                        value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_443,))
                        value_445 = _Cell(value_444)
                        value_446 = 206.0
                        value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_446,))
                        value_448 = _Cell(value_447)
                        value_449 = 207.0
                        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_449,))
                        value_451 = _Cell(value_450)
                        value_452 = 208.0
                        value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_452,))
                        value_454 = _Cell(value_453)
                        value_455 = 209.0
                        value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_455,))
                        value_457 = _Cell(value_456)
                        value_458 = 214.0
                        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_458,))
                        value_460 = _Cell(value_459)
                        value_461 = 215.0
                        value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_461,))
                        value_463 = _Cell(value_462)
                        value_464 = 220.0
                        value_465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_464,))
                        value_466 = _Cell(value_465)
                        value_467 = 221.0
                        value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_467,))
                        value_469 = _Cell(value_468)
                        value_470 = _Vector([value_247, value_250, value_253, value_256, value_259, value_262, value_265, value_268, value_271, value_274, value_277, value_280, value_283, value_286, value_289, value_292, value_295, value_298, value_301, value_304, value_307, value_310, value_313, value_316, value_319, value_322, value_325, value_328, value_331, value_334, value_337, value_340, value_343, value_346, value_349, value_352, value_355, value_358, value_361, value_364, value_367, value_370, value_373, value_376, value_379, value_382, value_385, value_388, value_391, value_394, value_397, value_400, value_403, value_406, value_409, value_412, value_415, value_418, value_421, value_424, value_427, value_430, value_433, value_436, value_439, value_442, value_445, value_448, value_451, value_454, value_457, value_460, value_463, value_466, value_469], 75)
                        local_t2p_l16_0ee134e0ea_470 = _roots.bind(_Cell(value_470))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_472 = _roots.keep(local_t2p_l16_0ee134e0ea_470)
                    value_473 = value_472
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = _Cell(value_475)
                _stmt_stack[-1].append(value_476)
                value_477 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_244, value_476)
            except (_Return, _Thrown) as _stmt_error:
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
                value_478 = state.global_vendor_cordis_src_logger_ts_LoggerServic_271afdca43.get()
                _stmt_stack[-1].append(value_478)
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_480 = _Cell("LoggerService")
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(False)
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_480, value_481)
                        _stmt_stack[-1].append(value_482)
                        local_t2p_l17_abcbcd630c_482 = _roots.bind(_Cell(value_482))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l18_8601e4b9fd_484 = value_484
                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_484)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_486 = _Cell("LoggerService")
                        _stmt_stack[-1].append(value_486)
                        value_487 = local_t2p_l17_abcbcd630c_482.get()
                        _stmt_stack[-1].append(value_487)
                        value_488 = _Cell(value_487)
                        _stmt_stack[-1].append(value_488)
                        def value_489(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_490 = capture0.get()
                                value_491 = _Cell(value_490)
                                return value_489(value_491)
                            return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716), (state, capture0,))
                        value_492 = _roots.keep(value_489(value_488))
                        value_493 = _Cell(value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = local_t2p_l18_8601e4b9fd_484
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_486, value_493, value_495)
                        _stmt_stack[-1].append(value_496)
                        local_t2p_l19_4c1a73dcb3_496 = value_496
                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_496)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_498 = local_t2p_l19_4c1a73dcb3_496
                        value_499 = _Cell(value_498)
                        _stmt_stack[-1].append(value_499)
                        value_500 = _Cell("prototype")
                        _stmt_stack[-1].append(value_500)
                        value_501 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_499, value_500)
                        _stmt_stack[-1].append(value_501)
                        local_t2p_l20_414de710bd_501 = value_501
                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_501)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_503 = local_t2p_l20_414de710bd_501
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        value_505 = _Cell("exporter")
                        _stmt_stack[-1].append(value_505)
                        value_506 = _Cell("exporter")
                        _stmt_stack[-1].append(value_506)
                        value_507 = _Cell(1.0)
                        _stmt_stack[-1].append(value_507)
                        value_508 = local_t2p_l17_abcbcd630c_482.get()
                        _stmt_stack[-1].append(value_508)
                        value_509 = _Cell(value_508)
                        _stmt_stack[-1].append(value_509)
                        def value_510(capture0):
                            def invoke(argument1, argument2):
                                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_511 = capture0.get()
                                value_512 = _Cell(value_511)
                                return value_510(value_512)
                            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5), (state, capture0,))
                        value_513 = _roots.keep(value_510(value_509))
                        value_514 = _Cell(value_513)
                        _stmt_stack[-1].append(value_514)
                        value_515 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_506, value_507, value_514)
                        _stmt_stack[-1].append(value_515)
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_504, value_505, value_516)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_518 = local_t2p_l20_414de710bd_501
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        value_520 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = _Cell("symbols")
                        _stmt_stack[-1].append(value_522)
                        value_523 = _Cell("symbols")
                        _stmt_stack[-1].append(value_523)
                        value_524 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_521, value_522, value_523)
                        _stmt_stack[-1].append(value_524)
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = _Cell("invoke")
                        _stmt_stack[-1].append(value_526)
                        value_527 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_525, value_526)
                        _stmt_stack[-1].append(value_527)
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_528)
                        _stmt_stack[-1].append(value_529)
                        value_530 = _Cell(value_529)
                        _stmt_stack[-1].append(value_530)
                        value_531 = _Cell("")
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell(1.0)
                        _stmt_stack[-1].append(value_532)
                        value_533 = local_t2p_l17_abcbcd630c_482.get()
                        _stmt_stack[-1].append(value_533)
                        value_534 = _Cell(value_533)
                        _stmt_stack[-1].append(value_534)
                        def value_535(capture0):
                            def invoke(argument1, argument2):
                                return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_536 = capture0.get()
                                value_537 = _Cell(value_536)
                                return value_535(value_537)
                            return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994), (state, capture0,))
                        value_538 = _roots.keep(value_535(value_534))
                        value_539 = _Cell(value_538)
                        _stmt_stack[-1].append(value_539)
                        value_540 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_531, value_532, value_539)
                        _stmt_stack[-1].append(value_540)
                        value_541 = _Cell(value_540)
                        _stmt_stack[-1].append(value_541)
                        value_542 = _Cell("method")
                        _stmt_stack[-1].append(value_542)
                        value_543 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_519, value_530, value_541, value_542)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_544 = local_t2p_l17_abcbcd630c_482.get()
                        _stmt_stack[-1].append(value_544)
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = local_t2p_l19_4c1a73dcb3_496
                        value_547 = _Cell(value_546)
                        _stmt_stack[-1].append(value_547)
                        value_548 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_545, value_547)
                    except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_549 = local_t2p_l19_4c1a73dcb3_496
                                local_t2p_l21_5df930dc86_549 = value_549
                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_549)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_551():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_552 = "error"
                                                    value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
                                                    value_554 = _Cell(value_553)
                                                    value_555 = "info"
                                                    value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_555,))
                                                    value_557 = _Cell(value_556)
                                                    value_558 = "warn"
                                                    value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_558,))
                                                    value_560 = _Cell(value_559)
                                                    value_561 = "debug"
                                                    value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_561,))
                                                    value_563 = _Cell(value_562)
                                                    value_564 = _Vector([value_554, value_557, value_560, value_563], 4)
                                                    local_t2p_l22_ac72df1520_564 = _roots.bind(_Cell(value_564))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_566 = _roots.keep(local_t2p_l22_ac72df1520_564)
                                                value_567 = value_566
                                            return value_567
                                        value_568 = _roots.keep(value_551())
                                        value_569 = _Cell(value_568)
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_569)
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = _Cell(value_570)
                                        _stmt_stack[-1].append(value_571)
                                        value_572 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_571)
                                        _stmt_stack[-1].append(value_572)
                                        local_t2p_l23_70c7383ef8_572 = _roots.bind(_Cell(value_572))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_574 = local_t2p_l23_70c7383ef8_572.get()
                                        _stmt_stack[-1].append(value_574)
                                        value_575 = _Cell(value_574)
                                        _stmt_stack[-1].append(value_575)
                                        value_576 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_576)
                                        value_577 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_575, value_576)
                                        local_t2p_l24_80c640f929_577 = value_577
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_579 = None
                                        try:
                                            try:
                                                def value_581():
                                                    nonlocal local_t2p_l24_80c640f929_577
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_582 = local_t2p_l24_80c640f929_577
                                                                value_583 = value_582 >= 0.0
                                                                value_584 = value_583
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_584:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_585 = local_t2p_l23_70c7383ef8_572.get()
                                                                    _stmt_stack[-1].append(value_585)
                                                                    value_586 = _Cell(value_585)
                                                                    _stmt_stack[-1].append(value_586)
                                                                    value_587 = local_t2p_l24_80c640f929_577
                                                                    value_588 = _Cell(value_587)
                                                                    _stmt_stack[-1].append(value_588)
                                                                    value_589 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_586, value_588)
                                                                    _stmt_stack[-1].append(value_589)
                                                                    value_590 = _Cell(value_589)
                                                                    _stmt_stack[-1].append(value_590)
                                                                    value_591 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_590)
                                                                    local_t2p_l25_e68f9c066f_591 = value_591
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_593 = local_t2p_l17_abcbcd630c_482.get()
                                                                            _stmt_stack[-1].append(value_593)
                                                                            value_594 = _Cell(value_593)
                                                                            _stmt_stack[-1].append(value_594)
                                                                            value_595 = _Cell("LoggerService")
                                                                            _stmt_stack[-1].append(value_595)
                                                                            value_596 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_594, value_595)
                                                                            _stmt_stack[-1].append(value_596)
                                                                            value_597 = _Cell(value_596)
                                                                            _stmt_stack[-1].append(value_597)
                                                                            value_598 = _Cell("prototype")
                                                                            _stmt_stack[-1].append(value_598)
                                                                            value_599 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_597, value_598)
                                                                            _stmt_stack[-1].append(value_599)
                                                                            local_t2p_l26_3953cfda15_599 = value_599
                                                                            _roots.scopes[-1].append(local_t2p_l26_3953cfda15_599)
                                                                        try:
                                                                            value_601 = local_t2p_l25_e68f9c066f_591
                                                                            value_602 = value_601
                                                                            value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_602,))
                                                                            local_t2p_l27_bbe1d21ecf_603 = value_603
                                                                            _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_603)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_605 = _Cell("")
                                                                                _stmt_stack[-1].append(value_605)
                                                                                value_606 = _Cell(0.0)
                                                                                _stmt_stack[-1].append(value_606)
                                                                                value_607 = _Cell("")
                                                                                _stmt_stack[-1].append(value_607)
                                                                                value_608 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_608)
                                                                                value_609 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_609)
                                                                                value_610 = local_t2p_l17_abcbcd630c_482.get()
                                                                                _stmt_stack[-1].append(value_610)
                                                                                value_611 = _Cell(value_610)
                                                                                _stmt_stack[-1].append(value_611)
                                                                                value_612 = local_t2p_l25_e68f9c066f_591
                                                                                value_613 = _Cell(value_612)
                                                                                _stmt_stack[-1].append(value_613)
                                                                                def value_614(capture0, capture1):
                                                                                    def invoke(argument2, argument3, argument4, argument5):
                                                                                        return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                    def clone():
                                                                                        value_615 = capture0.get()
                                                                                        value_616 = _Cell(value_615)
                                                                                        value_617 = capture1.get()
                                                                                        value_618 = _Cell(value_617)
                                                                                        return value_614(value_616, value_618)
                                                                                    return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc), (state, capture0, capture1,))
                                                                                value_619 = _roots.keep(value_614(value_611, value_613))
                                                                                value_620 = _Cell(value_619)
                                                                                _stmt_stack[-1].append(value_620)
                                                                                value_621 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_605, value_606, value_607, value_608, value_609, value_620)
                                                                                _stmt_stack[-1].append(value_621)
                                                                                local_t2p_l28_fa5f01525c_621 = value_621
                                                                                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_621)
                                                                            with _roots.heap.statement_context:
                                                                                value_623 = local_t2p_l26_3953cfda15_599
                                                                                value_624 = _Cell(value_623)
                                                                                _stmt_stack[-1].append(value_624)
                                                                                value_625 = local_t2p_l27_bbe1d21ecf_603
                                                                                value_626 = _Cell(value_625)
                                                                                _stmt_stack[-1].append(value_626)
                                                                                value_627 = local_t2p_l28_fa5f01525c_621
                                                                                value_628 = _Cell(value_627)
                                                                                _stmt_stack[-1].append(value_628)
                                                                                value_629 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_629)
                                                                                value_630 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_624, value_626, value_628, value_629)
                                                                            value_631 = local_t2p_l28_fa5f01525c_621
                                                                            value_632 = value_631
                                                                        value_633 = _roots.keep(value_632)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_634 = local_t2p_l23_70c7383ef8_572.get()
                                                                    _stmt_stack[-1].append(value_634)
                                                                    value_635 = _Cell(value_634)
                                                                    _stmt_stack[-1].append(value_635)
                                                                    value_636 = local_t2p_l24_80c640f929_577
                                                                    value_637 = value_636 + 1.0
                                                                    value_638 = _Cell(value_637)
                                                                    _stmt_stack[-1].append(value_638)
                                                                    value_639 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_635, value_638)
                                                                    local_t2p_l24_80c640f929_577 = value_639
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_581()
                                            except _Thrown as value_580:
                                                if value_580.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l29_4c5d1997b2_639 = _roots.bind(_Cell(value_580.value))
                                                        with _roots.heap.statement_context:
                                                            value_641 = None
                                                            try:
                                                                try:
                                                                    def value_643():
                                                                        nonlocal local_t2p_l24_80c640f929_577
                                                                        with _roots.heap.statement_context:
                                                                            value_644 = local_t2p_l23_70c7383ef8_572.get()
                                                                            _stmt_stack[-1].append(value_644)
                                                                            value_645 = _Cell(value_644)
                                                                            _stmt_stack[-1].append(value_645)
                                                                            value_646 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_645)
                                                                    value_643()
                                                                except _Thrown as value_642:
                                                                    if value_642.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l30_f4b3324412_646 = _roots.bind(_Cell(value_642.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_642:
                                                                value_641 = value_642
                                                            if not isinstance(value_641, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_641):
                                                                        pass
                                                                except BaseException as value_642:
                                                                    value_641 = value_642
                                                            if value_641 is not None:
                                                                raise value_641
                                                        with _roots.heap.statement_context:
                                                            value_648 = local_t2p_l29_4c5d1997b2_639.get()
                                                            _stmt_stack[-1].append(value_648)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_648, True)
                                                else:
                                                    raise
                                        except BaseException as value_580:
                                            value_579 = value_580
                                        if not isinstance(value_579, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_579):
                                                    def value_649():
                                                        nonlocal local_t2p_l24_80c640f929_577
                                                        with _roots.heap.statement_context:
                                                            value_650 = local_t2p_l23_70c7383ef8_572.get()
                                                            _stmt_stack[-1].append(value_650)
                                                            value_651 = _Cell(value_650)
                                                            _stmt_stack[-1].append(value_651)
                                                            value_652 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_651)
                                                    value_649()
                                            except BaseException as value_580:
                                                value_579 = value_580
                                        if value_579 is not None:
                                            raise value_579
                    value_653 = local_t2p_l19_4c1a73dcb3_496
                    value_654 = value_653
                value_655 = _Cell(value_654)
                _stmt_stack[-1].append(value_655)
                value_656 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_479, value_655)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d = False
def fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d, unit_5277b7643e3c, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_e as unit_5277b7643e3c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d = True
    with state._heap.frame(state, (local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l263_8a9df07565_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l264_f5e4a8caf5_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l265_b22032509d_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l265_b22032509d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l292_88a9b18506_4, local_t2p_l293_f687b2b006_5, local_t2p_l294_45012bf809_6, local_t2p_l295_2000fa4f39_7):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8072cb8ae5db, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c54183645c97, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1 = True
    with state._heap.frame(state, (local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l292_88a9b18506_4, local_t2p_l293_f687b2b006_5, local_t2p_l294_45012bf809_6, local_t2p_l295_2000fa4f39_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("sn")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l296_e9b6d1fa5b_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("ts")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l297_2848b409cc_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l295_2000fa4f39_7.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("length")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = 1.0
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_21, value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l298_485020c907_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l298_485020c907_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l298_485020c907_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                    if value_31:
                        value_33 = local_t2p_l295_2000fa4f39_7.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = 0.0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("Error")
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(True)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_39, value_43)
                        value_45 = value_44
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_32 = value_46
                    else:
                        value_47 = local_t2p_l298_485020c907_27
                        value_32 = value_47
                    value_48 = _roots.keep(value_32)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l295_2000fa4f39_7.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = 0.0
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("cause")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                        if value_61:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_62 = local_t2p_l289_4cb4af9464_1.get()
                                        local_t2p_l299_75376850f1_62 = value_62
                                        _roots.scopes[-1].append(local_t2p_l299_75376850f1_62)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l299_75376850f1_62
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l290_3751000242_2.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_67)
                                        _stmt_stack[-1].append(value_68)
                                        local_t2p_l300_5837fcac6d_68 = value_68
                                        _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_68)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_70 = local_t2p_l299_75376850f1_62
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = local_t2p_l300_5837fcac6d_68
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                                        _stmt_stack[-1].append(value_74)
                                        local_t2p_l301_ffbfeb1fe0_74 = value_74
                                        _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_74)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_76 = local_t2p_l301_ffbfeb1fe0_74
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l299_75376850f1_62
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l300_5837fcac6d_68
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_82 = local_t2p_l295_2000fa4f39_7.get()
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = 0.0
                                            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_83, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell("cause")
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _roots.keep(_Vector([value_91], 1))
                                            local_t2p_l302_10e8864d93_92 = _roots.bind(_Cell(value_92))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_94 = _roots.keep(local_t2p_l302_10e8864d93_92)
                                        value_95 = value_94
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = value_97
                            except (_Return, _Thrown) as _stmt_error:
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
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = _Cell("vendor_cordis_src_logger_ts:2335")
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell("isAggregateError")
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell("")
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell(True)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(True)
                                        _stmt_stack[-1].append(value_104)
                                        def value_105():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_105()
                                            return _Function(unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d, invoke, clone, state._function_code(unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d), (state, ))
                                        value_106 = _roots.keep(value_105())
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_99, value_100, value_101, value_102, value_103, value_104, value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        def value_112():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_113 = local_t2p_l295_2000fa4f39_7.get()
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell(value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = 0.0
                                                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_115,))
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_114, value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _roots.keep(_Vector([value_119], 1))
                                                    local_t2p_l303_3e82642130_120 = _roots.bind(_Cell(value_120))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_122 = _roots.keep(local_t2p_l303_3e82642130_120)
                                                value_123 = value_122
                                            return value_123
                                        value_124 = _roots.keep(value_112())
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = _Cell("isAggregateError")
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell(True)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_109, value_111, value_125, value_126, value_127)
                                        _stmt_stack[-1].append(value_128)
                                        local_t2p_l304_f7bf752b09_128 = value_128
                                        _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_128)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_130 = local_t2p_l304_f7bf752b09_128
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_131)
                                    if value_132:
                                        value_134 = local_t2p_l295_2000fa4f39_7.get()
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = 0.0
                                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_136,))
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_135, value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _Cell("errors")
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = _Cell(value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell("length")
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_133 = value_145
                                    else:
                                        value_146 = local_t2p_l304_f7bf752b09_128
                                        value_133 = value_146
                                    value_147 = _roots.keep(value_133)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_148)
                                if value_149:
                                    with _roots.heap.statement_context:
                                        def value_150():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_151 = local_t2p_l295_2000fa4f39_7.get()
                                                    _stmt_stack[-1].append(value_151)
                                                    value_152 = _Cell(value_151)
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = 0.0
                                                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_153,))
                                                    _stmt_stack[-1].append(value_154)
                                                    value_155 = _Cell(value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_152, value_155)
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = _Cell(value_156)
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = _Cell("errors")
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_157, value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    local_t2p_l305_b60955803d_159 = value_159
                                                    _roots.scopes[-1].append(local_t2p_l305_b60955803d_159)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_161 = local_t2p_l305_b60955803d_159
                                                    value_162 = _Cell(value_161)
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = "forEach"
                                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _Cell(value_164)
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_162, value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    local_t2p_l306_e215249c92_166 = value_166
                                                    _roots.scopes[-1].append(local_t2p_l306_e215249c92_166)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_168 = local_t2p_l305_b60955803d_159
                                                    value_169 = _Cell(value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = local_t2p_l306_e215249c92_166
                                                    value_171 = _Cell(value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_169, value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    local_t2p_l307_165bfd6498_172 = value_172
                                                    _roots.scopes[-1].append(local_t2p_l307_165bfd6498_172)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_174 = local_t2p_l307_165bfd6498_172
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = local_t2p_l305_b60955803d_159
                                                value_177 = _Cell(value_176)
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = local_t2p_l306_e215249c92_166
                                                value_179 = _Cell(value_178)
                                                _stmt_stack[-1].append(value_179)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_180 = _Cell("")
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _Cell("")
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell(False)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell(True)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = local_t2p_l288_8122bdc4d3_0.get()
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = local_t2p_l289_4cb4af9464_1.get()
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = _Cell(value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = local_t2p_l290_3751000242_2.get()
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        def value_191(capture0, capture1, capture2):
                                                            def invoke(argument3, argument4, argument5, argument6):
                                                                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                            def clone():
                                                                value_192 = capture0.get()
                                                                value_193 = _Cell(value_192)
                                                                value_194 = capture1.get()
                                                                value_195 = _storage._copy_e18b50ad06c684(value_194, True)
                                                                value_196 = _Cell(value_195)
                                                                value_197 = capture2.get()
                                                                value_198 = _storage._copy_e18b50ad06c684(value_197, True)
                                                                value_199 = _Cell(value_198)
                                                                return value_191(value_193, value_196, value_199)
                                                            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f), (state, capture0, capture1, capture2,))
                                                        value_200 = _roots.keep(value_191(value_186, value_188, value_190))
                                                        value_201 = _Cell(value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_180, value_181, value_182, value_183, value_184, value_201)
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = _Cell(value_202)
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = _roots.keep(_Vector([value_203], 1))
                                                        local_t2p_l308_3e54626ab3_204 = _roots.bind(_Cell(value_204))
                                                    value_206 = _roots.keep(local_t2p_l308_3e54626ab3_204)
                                                    value_207 = value_206
                                                value_208 = _Cell(value_207)
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_175, value_177, value_179, value_208)
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = value_209
                                            return value_210
                                        value_211 = _roots.keep(value_150())
                                    _stmt_stack.append([])
                                    try:
                                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_212)
                                        raise _Return(value_212)
                                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_213 = local_t2p_l296_e9b6d1fa5b_11.get()
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l289_4cb4af9464_1.get()
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell("service")
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                        _stmt_stack[-1].append(value_218)
                        local_t2p_l309_1a90556cb8_218 = value_218
                        _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_218)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_220 = "_snMessage"
                        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                        local_t2p_l310_3975a271aa_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l310_3975a271aa_221)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_223 = local_t2p_l309_1a90556cb8_218
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l310_3975a271aa_221
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_224, value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_228)
                        _stmt_stack[-1].append(value_229)
                        local_t2p_l311_53ad2dc0e0_229 = value_229
                        _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_229)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_231 = local_t2p_l311_53ad2dc0e0_229
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(1.0)
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_232, value_233)
                        _stmt_stack[-1].append(value_234)
                        local_t2p_l312_ab6f8b126c_234 = value_234
                        _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_234)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_236 = local_t2p_l309_1a90556cb8_218
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = local_t2p_l310_3975a271aa_221
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = local_t2p_l312_ab6f8b126c_234
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(True)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_237, value_239, value_241, value_242)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_244 = local_t2p_l312_ab6f8b126c_234
                    value_245 = value_244
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_214, value_246)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_248 = local_t2p_l297_2848b409cc_15.get()
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_250 = _Cell("Date")
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(True)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_250, value_251)
                        _stmt_stack[-1].append(value_252)
                        local_t2p_l313_f74b5ddcdd_252 = value_252
                        _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_252)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_254 = local_t2p_l313_f74b5ddcdd_252
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = "now"
                        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_255, value_258)
                        _stmt_stack[-1].append(value_259)
                        local_t2p_l314_1c638b37ab_259 = value_259
                        _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_261 = local_t2p_l313_f74b5ddcdd_252
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = local_t2p_l314_1c638b37ab_259
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_262, value_264)
                        _stmt_stack[-1].append(value_265)
                        local_t2p_l315_124c45f2b1_265 = value_265
                        _roots.scopes[-1].append(local_t2p_l315_124c45f2b1_265)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_267 = local_t2p_l315_124c45f2b1_265
                    value_268 = _Cell(value_267)
                    _stmt_stack[-1].append(value_268)
                    value_269 = local_t2p_l313_f74b5ddcdd_252
                    value_270 = _Cell(value_269)
                    _stmt_stack[-1].append(value_270)
                    value_271 = local_t2p_l314_1c638b37ab_259
                    value_272 = _Cell(value_271)
                    _stmt_stack[-1].append(value_272)
                    with _roots.heap.scope_context:
                        try:
                            value_273 = _Vector([], 0)
                            local_t2p_l316_152145f1e3_273 = _roots.bind(_Cell(value_273))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_275 = _roots.keep(local_t2p_l316_152145f1e3_273)
                        value_276 = value_275
                    value_277 = _Cell(value_276)
                    _stmt_stack[-1].append(value_277)
                    value_278 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_268, value_270, value_272, value_277)
                    _stmt_stack[-1].append(value_278)
                    value_279 = value_278
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_249, value_280)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_282 = local_t2p_l289_4cb4af9464_1.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = _Cell("service")
                                _stmt_stack[-1].append(value_284)
                                value_285 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_283, value_284)
                                _stmt_stack[-1].append(value_285)
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell("exporters")
                                _stmt_stack[-1].append(value_287)
                                value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_286, value_287)
                                _stmt_stack[-1].append(value_288)
                                local_t2p_l317_421895d534_288 = value_288
                                _roots.scopes[-1].append(local_t2p_l317_421895d534_288)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_290 = local_t2p_l317_421895d534_288
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = "values"
                                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                _stmt_stack[-1].append(value_293)
                                value_294 = _Cell(value_293)
                                _stmt_stack[-1].append(value_294)
                                value_295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_291, value_294)
                                _stmt_stack[-1].append(value_295)
                                local_t2p_l318_9016ab678c_295 = value_295
                                _roots.scopes[-1].append(local_t2p_l318_9016ab678c_295)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_297 = local_t2p_l317_421895d534_288
                                value_298 = _Cell(value_297)
                                _stmt_stack[-1].append(value_298)
                                value_299 = local_t2p_l318_9016ab678c_295
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_298, value_300)
                                _stmt_stack[-1].append(value_301)
                                local_t2p_l319_55f9447d0a_301 = value_301
                                _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_301)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_303 = local_t2p_l319_55f9447d0a_301
                            value_304 = _Cell(value_303)
                            _stmt_stack[-1].append(value_304)
                            value_305 = local_t2p_l317_421895d534_288
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = local_t2p_l318_9016ab678c_295
                            value_308 = _Cell(value_307)
                            _stmt_stack[-1].append(value_308)
                            with _roots.heap.scope_context:
                                try:
                                    value_309 = _Vector([], 0)
                                    local_t2p_l320_011cf9de93_309 = _roots.bind(_Cell(value_309))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_311 = _roots.keep(local_t2p_l320_011cf9de93_309)
                                value_312 = value_311
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_304, value_306, value_308, value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = value_314
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_316)
                        _stmt_stack[-1].append(value_317)
                        local_t2p_l321_fbd27d887b_317 = _roots.bind(_Cell(value_317))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l321_fbd27d887b_317.get()
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(0.0)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_320, value_321)
                        local_t2p_l322_de35ee4485_322 = value_322
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_324 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_326 = local_t2p_l322_de35ee4485_322
                                            value_327 = value_326 >= 0.0
                                            value_328 = value_327
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_328:
                                            break
                                        try:
                                            def value_329():
                                                nonlocal local_t2p_l322_de35ee4485_322
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_330 = local_t2p_l321_fbd27d887b_317.get()
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = _Cell(value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = local_t2p_l322_de35ee4485_322
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_331, value_333)
                                                        _stmt_stack[-1].append(value_334)
                                                        local_t2p_l323_ed570822ba_334 = value_334
                                                        _roots.scopes[-1].append(local_t2p_l323_ed570822ba_334)
                                                    with _roots.heap.statement_context:
                                                        value_336 = _Cell("targetLevel")
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = _Cell(False)
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_336, value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        local_t2p_l324_b4cf9a5979_338 = value_338
                                                        _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_338)
                                                    with _roots.heap.statement_context:
                                                        value_340 = _Cell("message")
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = _Cell(False)
                                                        _stmt_stack[-1].append(value_341)
                                                        value_342 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_340, value_341)
                                                        _stmt_stack[-1].append(value_342)
                                                        local_t2p_l325_70cef00322_342 = value_342
                                                        _roots.scopes[-1].append(local_t2p_l325_70cef00322_342)
                                                    with _roots.heap.statement_context:
                                                        value_344 = local_t2p_l324_b4cf9a5979_338
                                                        value_345 = _Cell(value_344)
                                                        _stmt_stack[-1].append(value_345)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_346 = local_t2p_l323_ed570822ba_334
                                                                        value_347 = _Cell(value_346)
                                                                        _stmt_stack[-1].append(value_347)
                                                                        value_348 = _Cell("levels")
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_347, value_348)
                                                                        _stmt_stack[-1].append(value_349)
                                                                        local_t2p_l326_c078a6d1d4_349 = value_349
                                                                        _roots.scopes[-1].append(local_t2p_l326_c078a6d1d4_349)
                                                                    value_351 = local_t2p_l326_c078a6d1d4_349
                                                                    value_352 = value_351.tag
                                                                    value_353 = value_352 == 0
                                                                    value_354 = value_353
                                                                    if not value_353:
                                                                        value_355 = local_t2p_l326_c078a6d1d4_349
                                                                        value_356 = value_355.tag
                                                                        value_357 = value_356 == 1
                                                                        value_354 = value_357
                                                                    if value_354:
                                                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_359)
                                                                        value_358 = value_359
                                                                    else:
                                                                        value_360 = local_t2p_l326_c078a6d1d4_349
                                                                        value_361 = _Cell(value_360)
                                                                        _stmt_stack[-1].append(value_361)
                                                                        value_362 = local_t2p_l289_4cb4af9464_1.get()
                                                                        _stmt_stack[-1].append(value_362)
                                                                        value_363 = _Cell(value_362)
                                                                        _stmt_stack[-1].append(value_363)
                                                                        value_364 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_364)
                                                                        value_365 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_363, value_364)
                                                                        _stmt_stack[-1].append(value_365)
                                                                        value_366 = _Cell(value_365)
                                                                        _stmt_stack[-1].append(value_366)
                                                                        value_367 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_361, value_366)
                                                                        _stmt_stack[-1].append(value_367)
                                                                        value_358 = value_367
                                                                    value_368 = _roots.keep(value_358)
                                                                local_t2p_l327_e6eb69a503_368 = _roots.bind(_Cell(value_368))
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_370 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_370:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_371 = local_t2p_l327_e6eb69a503_368.get()
                                                                            _stmt_stack[-1].append(value_371)
                                                                            value_372 = value_371.tag
                                                                            value_373 = value_372 == 0
                                                                            value_374 = value_373
                                                                            if not value_373:
                                                                                value_375 = local_t2p_l327_e6eb69a503_368.get()
                                                                                _stmt_stack[-1].append(value_375)
                                                                                value_376 = value_375.tag
                                                                                value_377 = value_376 == 1
                                                                                value_374 = value_377
                                                                            if value_374:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_378 = local_t2p_l323_ed570822ba_334
                                                                                            value_379 = _Cell(value_378)
                                                                                            _stmt_stack[-1].append(value_379)
                                                                                            value_380 = _Cell("levels")
                                                                                            _stmt_stack[-1].append(value_380)
                                                                                            value_381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_379, value_380)
                                                                                            _stmt_stack[-1].append(value_381)
                                                                                            local_t2p_l328_670452ffce_381 = value_381
                                                                                            _roots.scopes[-1].append(local_t2p_l328_670452ffce_381)
                                                                                        value_383 = local_t2p_l328_670452ffce_381
                                                                                        value_384 = value_383.tag
                                                                                        value_385 = value_384 == 0
                                                                                        value_386 = value_385
                                                                                        if not value_385:
                                                                                            value_387 = local_t2p_l328_670452ffce_381
                                                                                            value_388 = value_387.tag
                                                                                            value_389 = value_388 == 1
                                                                                            value_386 = value_389
                                                                                        if value_386:
                                                                                            value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_391)
                                                                                            value_390 = value_391
                                                                                        else:
                                                                                            value_392 = local_t2p_l328_670452ffce_381
                                                                                            value_393 = _Cell(value_392)
                                                                                            _stmt_stack[-1].append(value_393)
                                                                                            value_394 = _Cell("default")
                                                                                            _stmt_stack[-1].append(value_394)
                                                                                            value_395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_393, value_394)
                                                                                            _stmt_stack[-1].append(value_395)
                                                                                            value_390 = value_395
                                                                                        value_396 = _roots.keep(value_390)
                                                                                    local_t2p_l327_e6eb69a503_368.value = value_396
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_397 = local_t2p_l327_e6eb69a503_368.get()
                                                                            _stmt_stack[-1].append(value_397)
                                                                            value_398 = value_397.tag
                                                                            value_399 = value_398 == 0
                                                                            value_400 = value_399
                                                                            if not value_399:
                                                                                value_401 = local_t2p_l327_e6eb69a503_368.get()
                                                                                _stmt_stack[-1].append(value_401)
                                                                                value_402 = value_401.tag
                                                                                value_403 = value_402 == 1
                                                                                value_400 = value_403
                                                                            if value_400:
                                                                                with _roots.heap.statement_context:
                                                                                    value_404 = local_t2p_l289_4cb4af9464_1.get()
                                                                                    _stmt_stack[-1].append(value_404)
                                                                                    value_405 = _Cell(value_404)
                                                                                    _stmt_stack[-1].append(value_405)
                                                                                    value_406 = _Cell("level")
                                                                                    _stmt_stack[-1].append(value_406)
                                                                                    value_407 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_405, value_406)
                                                                                    _stmt_stack[-1].append(value_407)
                                                                                    local_t2p_l327_e6eb69a503_368.value = value_407
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_408 = local_t2p_l327_e6eb69a503_368.get()
                                                                            _stmt_stack[-1].append(value_408)
                                                                            value_409 = value_408.tag
                                                                            value_410 = value_409 == 0
                                                                            value_411 = value_410
                                                                            if not value_410:
                                                                                value_412 = local_t2p_l327_e6eb69a503_368.get()
                                                                                _stmt_stack[-1].append(value_412)
                                                                                value_413 = value_412.tag
                                                                                value_414 = value_413 == 1
                                                                                value_411 = value_414
                                                                            if value_411:
                                                                                try:
                                                                                    value_415 = 2.0
                                                                                    value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_415,))
                                                                                    local_t2p_l327_e6eb69a503_368.value = value_416
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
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
                                                            value_417 = local_t2p_l327_e6eb69a503_368.get()
                                                            _stmt_stack[-1].append(value_417)
                                                            value_418 = value_417
                                                        value_419 = _Cell(value_418)
                                                        _stmt_stack[-1].append(value_419)
                                                        value_420 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_345, value_419)
                                                    with _roots.heap.statement_context:
                                                        value_421 = local_t2p_l324_b4cf9a5979_338
                                                        value_422 = _Cell(value_421)
                                                        _stmt_stack[-1].append(value_422)
                                                        value_423 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_422)
                                                        _stmt_stack[-1].append(value_423)
                                                        value_424 = _Cell(value_423)
                                                        _stmt_stack[-1].append(value_424)
                                                        value_425 = local_t2p_l291_5809a249c8_3.get()
                                                        _stmt_stack[-1].append(value_425)
                                                        value_426 = _Cell(value_425)
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell("Lt")
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_424, value_426, value_427)
                                                        value_429 = value_428
                                                        value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_429,))
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell(value_430)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_431)
                                                        if value_432:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_433 = local_t2p_l325_70cef00322_342
                                                        value_434 = _Cell(value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_435 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_435)
                                                                local_t2p_l329_66e44cccec_435 = value_435
                                                                _roots.scopes[-1].append(local_t2p_l329_66e44cccec_435)
                                                            with _roots.heap.statement_context:
                                                                value_437 = local_t2p_l329_66e44cccec_435
                                                                value_438 = _Cell(value_437)
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = _Cell("sn")
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = local_t2p_l296_e9b6d1fa5b_11.get()
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = _Cell(value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = _Cell(value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_438, value_439, value_443)
                                                            with _roots.heap.statement_context:
                                                                value_445 = local_t2p_l329_66e44cccec_435
                                                                value_446 = _Cell(value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                value_447 = _Cell("ts")
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = local_t2p_l297_2848b409cc_15.get()
                                                                _stmt_stack[-1].append(value_448)
                                                                value_449 = _Cell(value_448)
                                                                _stmt_stack[-1].append(value_449)
                                                                value_450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_449)
                                                                _stmt_stack[-1].append(value_450)
                                                                value_451 = _Cell(value_450)
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_446, value_447, value_451)
                                                            with _roots.heap.statement_context:
                                                                value_453 = local_t2p_l329_66e44cccec_435
                                                                value_454 = _Cell(value_453)
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = _Cell("type")
                                                                _stmt_stack[-1].append(value_455)
                                                                value_456 = local_t2p_l290_3751000242_2.get()
                                                                _stmt_stack[-1].append(value_456)
                                                                value_457 = _Cell(value_456)
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_454, value_455, value_457)
                                                            with _roots.heap.statement_context:
                                                                value_459 = local_t2p_l329_66e44cccec_435
                                                                value_460 = _Cell(value_459)
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = _Cell("level")
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = local_t2p_l291_5809a249c8_3.get()
                                                                _stmt_stack[-1].append(value_462)
                                                                value_463 = _Cell(value_462)
                                                                _stmt_stack[-1].append(value_463)
                                                                value_464 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_460, value_461, value_463)
                                                            with _roots.heap.statement_context:
                                                                value_465 = local_t2p_l329_66e44cccec_435
                                                                value_466 = _Cell(value_465)
                                                                _stmt_stack[-1].append(value_466)
                                                                value_467 = _Cell("name")
                                                                _stmt_stack[-1].append(value_467)
                                                                value_468 = local_t2p_l289_4cb4af9464_1.get()
                                                                _stmt_stack[-1].append(value_468)
                                                                value_469 = _Cell(value_468)
                                                                _stmt_stack[-1].append(value_469)
                                                                value_470 = _Cell("name")
                                                                _stmt_stack[-1].append(value_470)
                                                                value_471 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_469, value_470)
                                                                _stmt_stack[-1].append(value_471)
                                                                value_472 = _Cell(value_471)
                                                                _stmt_stack[-1].append(value_472)
                                                                value_473 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_466, value_467, value_472)
                                                            with _roots.heap.statement_context:
                                                                value_474 = local_t2p_l329_66e44cccec_435
                                                                value_475 = _Cell(value_474)
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = local_t2p_l289_4cb4af9464_1.get()
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = _Cell(value_476)
                                                                _stmt_stack[-1].append(value_477)
                                                                value_478 = _Cell("meta")
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_477, value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                value_480 = _Cell(value_479)
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_475, value_480)
                                                            with _roots.heap.statement_context:
                                                                value_482 = local_t2p_l329_66e44cccec_435
                                                                value_483 = _Cell(value_482)
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = _Cell("args")
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = local_t2p_l295_2000fa4f39_7.get()
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = _Cell(value_485)
                                                                _stmt_stack[-1].append(value_486)
                                                                value_487 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_483, value_484, value_486)
                                                            value_488 = local_t2p_l329_66e44cccec_435
                                                            value_489 = value_488
                                                        value_490 = _Cell(value_489)
                                                        _stmt_stack[-1].append(value_490)
                                                        value_491 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_434, value_490)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_492 = local_t2p_l323_ed570822ba_334
                                                                local_t2p_l330_a7a556d2e6_492 = value_492
                                                                _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_492)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_494 = local_t2p_l330_a7a556d2e6_492
                                                                value_495 = _Cell(value_494)
                                                                _stmt_stack[-1].append(value_495)
                                                                value_496 = "export"
                                                                value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_496,))
                                                                _stmt_stack[-1].append(value_497)
                                                                value_498 = _Cell(value_497)
                                                                _stmt_stack[-1].append(value_498)
                                                                value_499 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_495, value_498)
                                                                _stmt_stack[-1].append(value_499)
                                                                local_t2p_l331_04a0b96ad3_499 = value_499
                                                                _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_499)
                                                            with _roots.heap.statement_context:
                                                                value_501 = local_t2p_l330_a7a556d2e6_492
                                                                value_502 = _Cell(value_501)
                                                                _stmt_stack[-1].append(value_502)
                                                                value_503 = local_t2p_l331_04a0b96ad3_499
                                                                value_504 = _Cell(value_503)
                                                                _stmt_stack[-1].append(value_504)
                                                                value_505 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_502, value_504)
                                                                _stmt_stack[-1].append(value_505)
                                                                local_t2p_l332_2e8e5cea2c_505 = value_505
                                                                _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_505)
                                                            value_507 = local_t2p_l332_2e8e5cea2c_505
                                                            value_508 = _Cell(value_507)
                                                            _stmt_stack[-1].append(value_508)
                                                            value_509 = local_t2p_l330_a7a556d2e6_492
                                                            value_510 = _Cell(value_509)
                                                            _stmt_stack[-1].append(value_510)
                                                            value_511 = local_t2p_l331_04a0b96ad3_499
                                                            value_512 = _Cell(value_511)
                                                            _stmt_stack[-1].append(value_512)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_513 = local_t2p_l325_70cef00322_342
                                                                    value_514 = _Cell(value_513)
                                                                    _stmt_stack[-1].append(value_514)
                                                                    value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_514)
                                                                    _stmt_stack[-1].append(value_515)
                                                                    value_516 = _Cell(value_515)
                                                                    _stmt_stack[-1].append(value_516)
                                                                    value_517 = _roots.keep(_Vector([value_516], 1))
                                                                    local_t2p_l333_c4a0bbdee7_517 = _roots.bind(_Cell(value_517))
                                                                value_519 = _roots.keep(local_t2p_l333_c4a0bbdee7_517)
                                                                value_520 = value_519
                                                            value_521 = _Cell(value_520)
                                                            _stmt_stack[-1].append(value_521)
                                                            value_522 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_508, value_510, value_512, value_521)
                                                            _stmt_stack[-1].append(value_522)
                                                            value_523 = value_522
                                            value_329()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_524():
                                                nonlocal local_t2p_l322_de35ee4485_322
                                                _stmt_stack.append([])
                                                try:
                                                    value_525 = local_t2p_l321_fbd27d887b_317.get()
                                                    _stmt_stack[-1].append(value_525)
                                                    value_526 = _Cell(value_525)
                                                    _stmt_stack[-1].append(value_526)
                                                    value_527 = local_t2p_l322_de35ee4485_322
                                                    value_528 = value_527 + 1.0
                                                    value_529 = _Cell(value_528)
                                                    _stmt_stack[-1].append(value_529)
                                                    value_530 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_526, value_529)
                                                    local_t2p_l322_de35ee4485_322 = value_530
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_524()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_325:
                                if value_325.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l334_b526001ead_530 = _roots.bind(_Cell(value_325.value))
                                        with _roots.heap.statement_context:
                                            value_532 = None
                                            try:
                                                try:
                                                    def value_534():
                                                        nonlocal local_t2p_l322_de35ee4485_322
                                                        with _roots.heap.statement_context:
                                                            value_535 = local_t2p_l321_fbd27d887b_317.get()
                                                            _stmt_stack[-1].append(value_535)
                                                            value_536 = _Cell(value_535)
                                                            _stmt_stack[-1].append(value_536)
                                                            value_537 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_536)
                                                    value_534()
                                                except _Thrown as value_533:
                                                    if value_533.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l335_a902c26e78_537 = _roots.bind(_Cell(value_533.value))
                                                    else:
                                                        raise
                                            except BaseException as value_533:
                                                value_532 = value_533
                                            if not isinstance(value_532, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_532):
                                                        pass
                                                except BaseException as value_533:
                                                    value_532 = value_533
                                            if value_532 is not None:
                                                raise value_532
                                        _stmt_stack.append([])
                                        try:
                                            value_539 = local_t2p_l334_b526001ead_530.get()
                                            _stmt_stack[-1].append(value_539)
                                            raise _Thrown("_exception_e18b50ad06c684", value_539, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_325:
                            value_324 = value_325
                        if not isinstance(value_324, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_324):
                                    _stmt_stack.append([])
                                    try:
                                        value_540 = local_t2p_l321_fbd27d887b_317.get()
                                        _stmt_stack[-1].append(value_540)
                                        value_541 = _Cell(value_540)
                                        _stmt_stack[-1].append(value_541)
                                        value_542 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_541)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_325:
                                value_324 = value_325
                        if value_324 is not None:
                            raise value_324
            _stmt_stack.append([])
            try:
                value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_543)
                raise _Return(value_543)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea = False
def fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea(state, local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2, local_t2p_l504_6040cb87d3_3, local_t2p_l505_c54c4e8bce_4, local_t2p_l506_edb8dfdf9f_5):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea, unit_c54183645c97, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea = True
    with state._heap.frame(state, (local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2, local_t2p_l504_6040cb87d3_3, local_t2p_l505_c54c4e8bce_4, local_t2p_l506_edb8dfdf9f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l501_1fb8749e80_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l502_99e128b1e4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l506_edb8dfdf9f_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l503_ed16e6bea3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l504_6040cb87d3_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l506_edb8dfdf9f_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b(state, value_8, value_10, value_12, value_14, value_16, value_21)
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
