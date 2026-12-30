# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_bfbc2b50ba7f, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_a as unit_bfbc2b50ba7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef = True
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("segs")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l98_fb80d8a83a_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("path")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l99_92f082e013_11 = value_11
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l98_fb80d8a83a_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l100_b145b592de_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l100_b145b592de_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l99_92f082e013_11
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l97_710aa6b62f_3.get()
                        local_t2p_l101_11840e347f_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l101_11840e347f_25
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "map"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l102_cfdbf1cea5_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l101_11840e347f_25
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l102_cfdbf1cea5_32
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l103_c6600a5705_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l103_c6600a5705_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l101_11840e347f_25
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l102_cfdbf1cea5_32
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = _Cell("")
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(1.0)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("(seg) => (typeof seg === \"object\" ? seg.key : seg)")
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            def value_51():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_51()
                                return _Function(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4, invoke, clone, state._function_code(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4), (state, ))
                            value_52 = _roots.keep(value_51())
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_46, value_47, value_48, value_49, value_50, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_55], 1))
                            local_t2p_l104_7e36effbcb_56 = _roots.bind(_Cell(value_56))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l104_7e36effbcb_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_65 = local_t2p_l99_92f082e013_11
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l105_94afa48e74_69 = _roots.bind(_Cell(value_69))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l105_94afa48e74_69.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(0.0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_72, value_73)
                        local_t2p_l106_ce297db04e_74 = value_74
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_76 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_78 = local_t2p_l106_ce297db04e_74
                                            value_79 = value_78 >= 0.0
                                            value_80 = value_79
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_80:
                                            break
                                        try:
                                            def value_81():
                                                nonlocal local_t2p_l106_ce297db04e_74
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_82 = local_t2p_l105_94afa48e74_69.get()
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = _Cell(value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = local_t2p_l106_ce297db04e_74
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_83, value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        local_t2p_l107_4e12ac27c8_86 = _roots.bind(_Cell(value_86))
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l108_d9cd7b3475_87 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_89 = local_t2p_l108_d9cd7b3475_87
                                                            if value_89:
                                                                with _roots.heap.statement_context:
                                                                    value_90 = local_t2p_l107_4e12ac27c8_86.get()
                                                                    _stmt_stack[-1].append(value_90)
                                                                    value_91 = _Cell(value_90)
                                                                    _stmt_stack[-1].append(value_91)
                                                                    value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_91)
                                                                    value_93 = value_92
                                                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                                    _stmt_stack[-1].append(value_94)
                                                                    value_95 = _Cell(value_94)
                                                                    _stmt_stack[-1].append(value_95)
                                                                    value_96 = "number"
                                                                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                                                    _stmt_stack[-1].append(value_97)
                                                                    value_98 = _Cell(value_97)
                                                                    _stmt_stack[-1].append(value_98)
                                                                    value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_95, value_98)
                                                                    value_100 = value_99
                                                                    value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
                                                                    _stmt_stack[-1].append(value_101)
                                                                    value_102 = _Cell(value_101)
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                                                                    if value_103:
                                                                        try:
                                                                            local_t2p_l108_d9cd7b3475_87 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_104 = local_t2p_l98_fb80d8a83a_7.get()
                                                                                    _stmt_stack[-1].append(value_104)
                                                                                    value_105 = _Cell(value_104)
                                                                                    _stmt_stack[-1].append(value_105)
                                                                                    value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                                                                    _stmt_stack[-1].append(value_106)
                                                                                    local_t2p_l109_9cb708f1bd_106 = value_106
                                                                                    _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_106)
                                                                                with _roots.heap.statement_context:
                                                                                    value_108 = local_t2p_l109_9cb708f1bd_106
                                                                                    value_109 = _Cell(value_108)
                                                                                    _stmt_stack[-1].append(value_109)
                                                                                    value_110 = "push"
                                                                                    value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                                                                                    _stmt_stack[-1].append(value_111)
                                                                                    value_112 = _Cell(value_111)
                                                                                    _stmt_stack[-1].append(value_112)
                                                                                    value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_109, value_112)
                                                                                    _stmt_stack[-1].append(value_113)
                                                                                    local_t2p_l110_ea352cdc7a_113 = value_113
                                                                                    _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_113)
                                                                                with _roots.heap.statement_context:
                                                                                    value_115 = local_t2p_l109_9cb708f1bd_106
                                                                                    value_116 = _Cell(value_115)
                                                                                    _stmt_stack[-1].append(value_116)
                                                                                    value_117 = local_t2p_l110_ea352cdc7a_113
                                                                                    value_118 = _Cell(value_117)
                                                                                    _stmt_stack[-1].append(value_118)
                                                                                    value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_116, value_118)
                                                                                    _stmt_stack[-1].append(value_119)
                                                                                    local_t2p_l111_90fcc95819_119 = value_119
                                                                                    _roots.scopes[-1].append(local_t2p_l111_90fcc95819_119)
                                                                                value_121 = local_t2p_l111_90fcc95819_119
                                                                                value_122 = _Cell(value_121)
                                                                                _stmt_stack[-1].append(value_122)
                                                                                value_123 = local_t2p_l109_9cb708f1bd_106
                                                                                value_124 = _Cell(value_123)
                                                                                _stmt_stack[-1].append(value_124)
                                                                                value_125 = local_t2p_l110_ea352cdc7a_113
                                                                                value_126 = _Cell(value_125)
                                                                                _stmt_stack[-1].append(value_126)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_127 = "["
                                                                                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                                                                        _stmt_stack[-1].append(value_128)
                                                                                        value_129 = _Cell(value_128)
                                                                                        _stmt_stack[-1].append(value_129)
                                                                                        value_130 = local_t2p_l107_4e12ac27c8_86.get()
                                                                                        _stmt_stack[-1].append(value_130)
                                                                                        value_131 = _Cell(value_130)
                                                                                        _stmt_stack[-1].append(value_131)
                                                                                        value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_131)
                                                                                        _stmt_stack[-1].append(value_132)
                                                                                        value_133 = _Cell(value_132)
                                                                                        _stmt_stack[-1].append(value_133)
                                                                                        value_134 = "]"
                                                                                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                                                                        _stmt_stack[-1].append(value_135)
                                                                                        value_136 = _Cell(value_135)
                                                                                        _stmt_stack[-1].append(value_136)
                                                                                        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_133, value_136)
                                                                                        _stmt_stack[-1].append(value_137)
                                                                                        value_138 = _Cell(value_137)
                                                                                        _stmt_stack[-1].append(value_138)
                                                                                        value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_129, value_138)
                                                                                        _stmt_stack[-1].append(value_139)
                                                                                        value_140 = _Cell(value_139)
                                                                                        _stmt_stack[-1].append(value_140)
                                                                                        value_141 = _roots.keep(_Vector([value_140], 1))
                                                                                        local_t2p_l112_d2555c70f0_141 = _roots.bind(_Cell(value_141))
                                                                                    value_143 = _roots.keep(local_t2p_l112_d2555c70f0_141)
                                                                                    value_144 = value_143
                                                                                value_145 = _Cell(value_144)
                                                                                _stmt_stack[-1].append(value_145)
                                                                                value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_122, value_124, value_126, value_145)
                                                                                _stmt_stack[-1].append(value_146)
                                                                                value_147 = value_146
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_148 = local_t2p_l108_d9cd7b3475_87
                                                            if value_148:
                                                                with _roots.heap.statement_context:
                                                                    value_149 = local_t2p_l107_4e12ac27c8_86.get()
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = _Cell(value_149)
                                                                    _stmt_stack[-1].append(value_150)
                                                                    value_151 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_150)
                                                                    value_152 = value_151
                                                                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = _Cell(value_153)
                                                                    _stmt_stack[-1].append(value_154)
                                                                    value_155 = "symbol"
                                                                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = _Cell(value_156)
                                                                    _stmt_stack[-1].append(value_157)
                                                                    value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_154, value_157)
                                                                    value_159 = value_158
                                                                    value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                                                                    _stmt_stack[-1].append(value_160)
                                                                    value_161 = _Cell(value_160)
                                                                    _stmt_stack[-1].append(value_161)
                                                                    value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_161)
                                                                    if value_162:
                                                                        try:
                                                                            local_t2p_l108_d9cd7b3475_87 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_163 = local_t2p_l98_fb80d8a83a_7.get()
                                                                                    _stmt_stack[-1].append(value_163)
                                                                                    value_164 = _Cell(value_163)
                                                                                    _stmt_stack[-1].append(value_164)
                                                                                    value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                                                                                    _stmt_stack[-1].append(value_165)
                                                                                    local_t2p_l113_2af19f2002_165 = value_165
                                                                                    _roots.scopes[-1].append(local_t2p_l113_2af19f2002_165)
                                                                                with _roots.heap.statement_context:
                                                                                    value_167 = local_t2p_l113_2af19f2002_165
                                                                                    value_168 = _Cell(value_167)
                                                                                    _stmt_stack[-1].append(value_168)
                                                                                    value_169 = "push"
                                                                                    value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                                                                                    _stmt_stack[-1].append(value_170)
                                                                                    value_171 = _Cell(value_170)
                                                                                    _stmt_stack[-1].append(value_171)
                                                                                    value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_168, value_171)
                                                                                    _stmt_stack[-1].append(value_172)
                                                                                    local_t2p_l114_c1b047f1d0_172 = value_172
                                                                                    _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_172)
                                                                                with _roots.heap.statement_context:
                                                                                    value_174 = local_t2p_l113_2af19f2002_165
                                                                                    value_175 = _Cell(value_174)
                                                                                    _stmt_stack[-1].append(value_175)
                                                                                    value_176 = local_t2p_l114_c1b047f1d0_172
                                                                                    value_177 = _Cell(value_176)
                                                                                    _stmt_stack[-1].append(value_177)
                                                                                    value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_175, value_177)
                                                                                    _stmt_stack[-1].append(value_178)
                                                                                    local_t2p_l115_7d3eede67d_178 = value_178
                                                                                    _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_178)
                                                                                value_180 = local_t2p_l115_7d3eede67d_178
                                                                                value_181 = _Cell(value_180)
                                                                                _stmt_stack[-1].append(value_181)
                                                                                value_182 = local_t2p_l113_2af19f2002_165
                                                                                value_183 = _Cell(value_182)
                                                                                _stmt_stack[-1].append(value_183)
                                                                                value_184 = local_t2p_l114_c1b047f1d0_172
                                                                                value_185 = _Cell(value_184)
                                                                                _stmt_stack[-1].append(value_185)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_186 = "["
                                                                                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                                                                        _stmt_stack[-1].append(value_187)
                                                                                        value_188 = _Cell(value_187)
                                                                                        _stmt_stack[-1].append(value_188)
                                                                                        def value_189():
                                                                                            nonlocal local_t2p_l106_ce297db04e_74, local_t2p_l108_d9cd7b3475_87
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_190 = _Cell("JSON")
                                                                                                    _stmt_stack[-1].append(value_190)
                                                                                                    value_191 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_191)
                                                                                                    value_192 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_190, value_191)
                                                                                                    _stmt_stack[-1].append(value_192)
                                                                                                    local_t2p_l116_1b5eaeac14_192 = value_192
                                                                                                    _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_192)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_194 = local_t2p_l116_1b5eaeac14_192
                                                                                                    value_195 = _Cell(value_194)
                                                                                                    _stmt_stack[-1].append(value_195)
                                                                                                    value_196 = "stringify"
                                                                                                    value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                                                                                    _stmt_stack[-1].append(value_197)
                                                                                                    value_198 = _Cell(value_197)
                                                                                                    _stmt_stack[-1].append(value_198)
                                                                                                    value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_195, value_198)
                                                                                                    _stmt_stack[-1].append(value_199)
                                                                                                    local_t2p_l117_eddef7ff3e_199 = value_199
                                                                                                    _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_199)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_201 = local_t2p_l116_1b5eaeac14_192
                                                                                                    value_202 = _Cell(value_201)
                                                                                                    _stmt_stack[-1].append(value_202)
                                                                                                    value_203 = local_t2p_l117_eddef7ff3e_199
                                                                                                    value_204 = _Cell(value_203)
                                                                                                    _stmt_stack[-1].append(value_204)
                                                                                                    value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_202, value_204)
                                                                                                    _stmt_stack[-1].append(value_205)
                                                                                                    local_t2p_l118_0f6ac37989_205 = value_205
                                                                                                    _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_205)
                                                                                                value_207 = local_t2p_l118_0f6ac37989_205
                                                                                                value_208 = _Cell(value_207)
                                                                                                _stmt_stack[-1].append(value_208)
                                                                                                value_209 = local_t2p_l116_1b5eaeac14_192
                                                                                                value_210 = _Cell(value_209)
                                                                                                _stmt_stack[-1].append(value_210)
                                                                                                value_211 = local_t2p_l117_eddef7ff3e_199
                                                                                                value_212 = _Cell(value_211)
                                                                                                _stmt_stack[-1].append(value_212)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_213 = _Cell("String")
                                                                                                        _stmt_stack[-1].append(value_213)
                                                                                                        value_214 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_214)
                                                                                                        value_215 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_213, value_214)
                                                                                                        _stmt_stack[-1].append(value_215)
                                                                                                        value_216 = _Cell(value_215)
                                                                                                        _stmt_stack[-1].append(value_216)
                                                                                                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_217)
                                                                                                        value_218 = _Cell(value_217)
                                                                                                        _stmt_stack[-1].append(value_218)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            try:
                                                                                                                value_219 = local_t2p_l107_4e12ac27c8_86.get()
                                                                                                                value_220 = _Cell(value_219)
                                                                                                                value_221 = _Vector([value_220], 1)
                                                                                                                local_t2p_l119_ee62bc8e3f_221 = _roots.bind(_Cell(value_221))
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            value_223 = _roots.keep(local_t2p_l119_ee62bc8e3f_221)
                                                                                                            value_224 = value_223
                                                                                                        value_225 = _Cell(value_224)
                                                                                                        _stmt_stack[-1].append(value_225)
                                                                                                        value_226 = _Cell("String")
                                                                                                        _stmt_stack[-1].append(value_226)
                                                                                                        value_227 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_227)
                                                                                                        value_228 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_216, value_218, value_225, value_226, value_227)
                                                                                                        _stmt_stack[-1].append(value_228)
                                                                                                        value_229 = _Cell(value_228)
                                                                                                        _stmt_stack[-1].append(value_229)
                                                                                                        value_230 = _roots.keep(_Vector([value_229], 1))
                                                                                                        local_t2p_l120_83e9545801_230 = _roots.bind(_Cell(value_230))
                                                                                                    value_232 = _roots.keep(local_t2p_l120_83e9545801_230)
                                                                                                    value_233 = value_232
                                                                                                value_234 = _Cell(value_233)
                                                                                                _stmt_stack[-1].append(value_234)
                                                                                                value_235 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_208, value_210, value_212, value_234)
                                                                                                _stmt_stack[-1].append(value_235)
                                                                                                value_236 = value_235
                                                                                            return value_236
                                                                                        value_237 = _roots.keep(value_189())
                                                                                        value_238 = _Cell(value_237)
                                                                                        _stmt_stack[-1].append(value_238)
                                                                                        value_239 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_238)
                                                                                        _stmt_stack[-1].append(value_239)
                                                                                        value_240 = _Cell(value_239)
                                                                                        _stmt_stack[-1].append(value_240)
                                                                                        value_241 = "]"
                                                                                        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                                                                                        _stmt_stack[-1].append(value_242)
                                                                                        value_243 = _Cell(value_242)
                                                                                        _stmt_stack[-1].append(value_243)
                                                                                        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_240, value_243)
                                                                                        _stmt_stack[-1].append(value_244)
                                                                                        value_245 = _Cell(value_244)
                                                                                        _stmt_stack[-1].append(value_245)
                                                                                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_188, value_245)
                                                                                        _stmt_stack[-1].append(value_246)
                                                                                        value_247 = _Cell(value_246)
                                                                                        _stmt_stack[-1].append(value_247)
                                                                                        value_248 = _roots.keep(_Vector([value_247], 1))
                                                                                        local_t2p_l121_e79894b9e9_248 = _roots.bind(_Cell(value_248))
                                                                                    value_250 = _roots.keep(local_t2p_l121_e79894b9e9_248)
                                                                                    value_251 = value_250
                                                                                value_252 = _Cell(value_251)
                                                                                _stmt_stack[-1].append(value_252)
                                                                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_181, value_183, value_185, value_252)
                                                                                _stmt_stack[-1].append(value_253)
                                                                                value_254 = value_253
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_255 = local_t2p_l108_d9cd7b3475_87
                                                            if value_255:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_256 = _Cell("/[^\\w$]/")
                                                                            _stmt_stack[-1].append(value_256)
                                                                            value_257 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_256)
                                                                            _stmt_stack[-1].append(value_257)
                                                                            local_t2p_l122_6062ad4e09_257 = value_257
                                                                            _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_257)
                                                                        with _roots.heap.statement_context:
                                                                            value_259 = local_t2p_l122_6062ad4e09_257
                                                                            value_260 = _Cell(value_259)
                                                                            _stmt_stack[-1].append(value_260)
                                                                            value_261 = "test"
                                                                            value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                                                            _stmt_stack[-1].append(value_262)
                                                                            value_263 = _Cell(value_262)
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_260, value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            local_t2p_l123_b768544202_264 = value_264
                                                                            _roots.scopes[-1].append(local_t2p_l123_b768544202_264)
                                                                        with _roots.heap.statement_context:
                                                                            value_266 = local_t2p_l122_6062ad4e09_257
                                                                            value_267 = _Cell(value_266)
                                                                            _stmt_stack[-1].append(value_267)
                                                                            value_268 = local_t2p_l123_b768544202_264
                                                                            value_269 = _Cell(value_268)
                                                                            _stmt_stack[-1].append(value_269)
                                                                            value_270 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_267, value_269)
                                                                            _stmt_stack[-1].append(value_270)
                                                                            local_t2p_l124_90f030d837_270 = value_270
                                                                            _roots.scopes[-1].append(local_t2p_l124_90f030d837_270)
                                                                        value_272 = local_t2p_l124_90f030d837_270
                                                                        value_273 = _Cell(value_272)
                                                                        _stmt_stack[-1].append(value_273)
                                                                        value_274 = local_t2p_l122_6062ad4e09_257
                                                                        value_275 = _Cell(value_274)
                                                                        _stmt_stack[-1].append(value_275)
                                                                        value_276 = local_t2p_l123_b768544202_264
                                                                        value_277 = _Cell(value_276)
                                                                        _stmt_stack[-1].append(value_277)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_278 = local_t2p_l107_4e12ac27c8_86.get()
                                                                                value_279 = _Cell(value_278)
                                                                                value_280 = _Vector([value_279], 1)
                                                                                local_t2p_l125_dfc203f750_280 = _roots.bind(_Cell(value_280))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_282 = _roots.keep(local_t2p_l125_dfc203f750_280)
                                                                            value_283 = value_282
                                                                        value_284 = _Cell(value_283)
                                                                        _stmt_stack[-1].append(value_284)
                                                                        value_285 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_273, value_275, value_277, value_284)
                                                                        _stmt_stack[-1].append(value_285)
                                                                        value_286 = value_285
                                                                    value_287 = _Cell(value_286)
                                                                    _stmt_stack[-1].append(value_287)
                                                                    value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_287)
                                                                    if value_288:
                                                                        try:
                                                                            local_t2p_l108_d9cd7b3475_87 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_289 = local_t2p_l98_fb80d8a83a_7.get()
                                                                                    _stmt_stack[-1].append(value_289)
                                                                                    value_290 = _Cell(value_289)
                                                                                    _stmt_stack[-1].append(value_290)
                                                                                    value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                                                                                    _stmt_stack[-1].append(value_291)
                                                                                    local_t2p_l126_a538c967b7_291 = value_291
                                                                                    _roots.scopes[-1].append(local_t2p_l126_a538c967b7_291)
                                                                                with _roots.heap.statement_context:
                                                                                    value_293 = local_t2p_l126_a538c967b7_291
                                                                                    value_294 = _Cell(value_293)
                                                                                    _stmt_stack[-1].append(value_294)
                                                                                    value_295 = "push"
                                                                                    value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                                                                    _stmt_stack[-1].append(value_296)
                                                                                    value_297 = _Cell(value_296)
                                                                                    _stmt_stack[-1].append(value_297)
                                                                                    value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_294, value_297)
                                                                                    _stmt_stack[-1].append(value_298)
                                                                                    local_t2p_l127_ca7e0756c7_298 = value_298
                                                                                    _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_298)
                                                                                with _roots.heap.statement_context:
                                                                                    value_300 = local_t2p_l126_a538c967b7_291
                                                                                    value_301 = _Cell(value_300)
                                                                                    _stmt_stack[-1].append(value_301)
                                                                                    value_302 = local_t2p_l127_ca7e0756c7_298
                                                                                    value_303 = _Cell(value_302)
                                                                                    _stmt_stack[-1].append(value_303)
                                                                                    value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_301, value_303)
                                                                                    _stmt_stack[-1].append(value_304)
                                                                                    local_t2p_l128_3a025aedb1_304 = value_304
                                                                                    _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_304)
                                                                                value_306 = local_t2p_l128_3a025aedb1_304
                                                                                value_307 = _Cell(value_306)
                                                                                _stmt_stack[-1].append(value_307)
                                                                                value_308 = local_t2p_l126_a538c967b7_291
                                                                                value_309 = _Cell(value_308)
                                                                                _stmt_stack[-1].append(value_309)
                                                                                value_310 = local_t2p_l127_ca7e0756c7_298
                                                                                value_311 = _Cell(value_310)
                                                                                _stmt_stack[-1].append(value_311)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_312 = "["
                                                                                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                                                                        _stmt_stack[-1].append(value_313)
                                                                                        value_314 = _Cell(value_313)
                                                                                        _stmt_stack[-1].append(value_314)
                                                                                        def value_315():
                                                                                            nonlocal local_t2p_l106_ce297db04e_74, local_t2p_l108_d9cd7b3475_87
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_316 = _Cell("JSON")
                                                                                                    _stmt_stack[-1].append(value_316)
                                                                                                    value_317 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_317)
                                                                                                    value_318 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_316, value_317)
                                                                                                    _stmt_stack[-1].append(value_318)
                                                                                                    local_t2p_l129_56603719a4_318 = value_318
                                                                                                    _roots.scopes[-1].append(local_t2p_l129_56603719a4_318)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_320 = local_t2p_l129_56603719a4_318
                                                                                                    value_321 = _Cell(value_320)
                                                                                                    _stmt_stack[-1].append(value_321)
                                                                                                    value_322 = "stringify"
                                                                                                    value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                                                                                                    _stmt_stack[-1].append(value_323)
                                                                                                    value_324 = _Cell(value_323)
                                                                                                    _stmt_stack[-1].append(value_324)
                                                                                                    value_325 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_321, value_324)
                                                                                                    _stmt_stack[-1].append(value_325)
                                                                                                    local_t2p_l130_57da4bd172_325 = value_325
                                                                                                    _roots.scopes[-1].append(local_t2p_l130_57da4bd172_325)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_327 = local_t2p_l129_56603719a4_318
                                                                                                    value_328 = _Cell(value_327)
                                                                                                    _stmt_stack[-1].append(value_328)
                                                                                                    value_329 = local_t2p_l130_57da4bd172_325
                                                                                                    value_330 = _Cell(value_329)
                                                                                                    _stmt_stack[-1].append(value_330)
                                                                                                    value_331 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_328, value_330)
                                                                                                    _stmt_stack[-1].append(value_331)
                                                                                                    local_t2p_l131_8161343142_331 = value_331
                                                                                                    _roots.scopes[-1].append(local_t2p_l131_8161343142_331)
                                                                                                value_333 = local_t2p_l131_8161343142_331
                                                                                                value_334 = _Cell(value_333)
                                                                                                _stmt_stack[-1].append(value_334)
                                                                                                value_335 = local_t2p_l129_56603719a4_318
                                                                                                value_336 = _Cell(value_335)
                                                                                                _stmt_stack[-1].append(value_336)
                                                                                                value_337 = local_t2p_l130_57da4bd172_325
                                                                                                value_338 = _Cell(value_337)
                                                                                                _stmt_stack[-1].append(value_338)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_339 = local_t2p_l107_4e12ac27c8_86.get()
                                                                                                        value_340 = _Cell(value_339)
                                                                                                        value_341 = _Vector([value_340], 1)
                                                                                                        local_t2p_l132_5f21fb8a24_341 = _roots.bind(_Cell(value_341))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_343 = _roots.keep(local_t2p_l132_5f21fb8a24_341)
                                                                                                    value_344 = value_343
                                                                                                value_345 = _Cell(value_344)
                                                                                                _stmt_stack[-1].append(value_345)
                                                                                                value_346 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_334, value_336, value_338, value_345)
                                                                                                _stmt_stack[-1].append(value_346)
                                                                                                value_347 = value_346
                                                                                            return value_347
                                                                                        value_348 = _roots.keep(value_315())
                                                                                        value_349 = _Cell(value_348)
                                                                                        _stmt_stack[-1].append(value_349)
                                                                                        value_350 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_349)
                                                                                        _stmt_stack[-1].append(value_350)
                                                                                        value_351 = _Cell(value_350)
                                                                                        _stmt_stack[-1].append(value_351)
                                                                                        value_352 = "]"
                                                                                        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_352,))
                                                                                        _stmt_stack[-1].append(value_353)
                                                                                        value_354 = _Cell(value_353)
                                                                                        _stmt_stack[-1].append(value_354)
                                                                                        value_355 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_351, value_354)
                                                                                        _stmt_stack[-1].append(value_355)
                                                                                        value_356 = _Cell(value_355)
                                                                                        _stmt_stack[-1].append(value_356)
                                                                                        value_357 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_314, value_356)
                                                                                        _stmt_stack[-1].append(value_357)
                                                                                        value_358 = _Cell(value_357)
                                                                                        _stmt_stack[-1].append(value_358)
                                                                                        value_359 = _roots.keep(_Vector([value_358], 1))
                                                                                        local_t2p_l133_93c8fd8dd5_359 = _roots.bind(_Cell(value_359))
                                                                                    value_361 = _roots.keep(local_t2p_l133_93c8fd8dd5_359)
                                                                                    value_362 = value_361
                                                                                value_363 = _Cell(value_362)
                                                                                _stmt_stack[-1].append(value_363)
                                                                                value_364 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_307, value_309, value_311, value_363)
                                                                                _stmt_stack[-1].append(value_364)
                                                                                value_365 = value_364
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_366 = local_t2p_l108_d9cd7b3475_87
                                                            if value_366:
                                                                with _roots.heap.statement_context:
                                                                    value_367 = local_t2p_l98_fb80d8a83a_7.get()
                                                                    _stmt_stack[-1].append(value_367)
                                                                    value_368 = _Cell(value_367)
                                                                    _stmt_stack[-1].append(value_368)
                                                                    value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                                                                    _stmt_stack[-1].append(value_369)
                                                                    value_370 = _Cell(value_369)
                                                                    _stmt_stack[-1].append(value_370)
                                                                    value_371 = _Cell("length")
                                                                    _stmt_stack[-1].append(value_371)
                                                                    value_372 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_370, value_371)
                                                                    _stmt_stack[-1].append(value_372)
                                                                    value_373 = _Cell(value_372)
                                                                    _stmt_stack[-1].append(value_373)
                                                                    value_374 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_373)
                                                                    if value_374:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_375 = local_t2p_l98_fb80d8a83a_7.get()
                                                                                    _stmt_stack[-1].append(value_375)
                                                                                    value_376 = _Cell(value_375)
                                                                                    _stmt_stack[-1].append(value_376)
                                                                                    value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_376)
                                                                                    _stmt_stack[-1].append(value_377)
                                                                                    local_t2p_l134_a802cd0be7_377 = value_377
                                                                                    _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_377)
                                                                                with _roots.heap.statement_context:
                                                                                    value_379 = local_t2p_l134_a802cd0be7_377
                                                                                    value_380 = _Cell(value_379)
                                                                                    _stmt_stack[-1].append(value_380)
                                                                                    value_381 = "push"
                                                                                    value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                                                                    _stmt_stack[-1].append(value_382)
                                                                                    value_383 = _Cell(value_382)
                                                                                    _stmt_stack[-1].append(value_383)
                                                                                    value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_380, value_383)
                                                                                    _stmt_stack[-1].append(value_384)
                                                                                    local_t2p_l135_096085a258_384 = value_384
                                                                                    _roots.scopes[-1].append(local_t2p_l135_096085a258_384)
                                                                                with _roots.heap.statement_context:
                                                                                    value_386 = local_t2p_l134_a802cd0be7_377
                                                                                    value_387 = _Cell(value_386)
                                                                                    _stmt_stack[-1].append(value_387)
                                                                                    value_388 = local_t2p_l135_096085a258_384
                                                                                    value_389 = _Cell(value_388)
                                                                                    _stmt_stack[-1].append(value_389)
                                                                                    value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_387, value_389)
                                                                                    _stmt_stack[-1].append(value_390)
                                                                                    local_t2p_l136_ae846fa7aa_390 = value_390
                                                                                    _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_390)
                                                                                value_392 = local_t2p_l136_ae846fa7aa_390
                                                                                value_393 = _Cell(value_392)
                                                                                _stmt_stack[-1].append(value_393)
                                                                                value_394 = local_t2p_l134_a802cd0be7_377
                                                                                value_395 = _Cell(value_394)
                                                                                _stmt_stack[-1].append(value_395)
                                                                                value_396 = local_t2p_l135_096085a258_384
                                                                                value_397 = _Cell(value_396)
                                                                                _stmt_stack[-1].append(value_397)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_398 = "."
                                                                                        value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_398,))
                                                                                        value_400 = _Cell(value_399)
                                                                                        value_401 = _Vector([value_400], 1)
                                                                                        local_t2p_l137_81d478ef98_401 = _roots.bind(_Cell(value_401))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_403 = _roots.keep(local_t2p_l137_81d478ef98_401)
                                                                                    value_404 = value_403
                                                                                value_405 = _Cell(value_404)
                                                                                _stmt_stack[-1].append(value_405)
                                                                                value_406 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_393, value_395, value_397, value_405)
                                                                                _stmt_stack[-1].append(value_406)
                                                                                value_407 = value_406
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_408 = local_t2p_l98_fb80d8a83a_7.get()
                                                                            _stmt_stack[-1].append(value_408)
                                                                            value_409 = _Cell(value_408)
                                                                            _stmt_stack[-1].append(value_409)
                                                                            value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409)
                                                                            _stmt_stack[-1].append(value_410)
                                                                            local_t2p_l138_ca7e7b6362_410 = value_410
                                                                            _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_410)
                                                                        with _roots.heap.statement_context:
                                                                            value_412 = local_t2p_l138_ca7e7b6362_410
                                                                            value_413 = _Cell(value_412)
                                                                            _stmt_stack[-1].append(value_413)
                                                                            value_414 = "push"
                                                                            value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_414,))
                                                                            _stmt_stack[-1].append(value_415)
                                                                            value_416 = _Cell(value_415)
                                                                            _stmt_stack[-1].append(value_416)
                                                                            value_417 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_413, value_416)
                                                                            _stmt_stack[-1].append(value_417)
                                                                            local_t2p_l139_5521bc3a57_417 = value_417
                                                                            _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_417)
                                                                        with _roots.heap.statement_context:
                                                                            value_419 = local_t2p_l138_ca7e7b6362_410
                                                                            value_420 = _Cell(value_419)
                                                                            _stmt_stack[-1].append(value_420)
                                                                            value_421 = local_t2p_l139_5521bc3a57_417
                                                                            value_422 = _Cell(value_421)
                                                                            _stmt_stack[-1].append(value_422)
                                                                            value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_420, value_422)
                                                                            _stmt_stack[-1].append(value_423)
                                                                            local_t2p_l140_e536a2cffc_423 = value_423
                                                                            _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_423)
                                                                        value_425 = local_t2p_l140_e536a2cffc_423
                                                                        value_426 = _Cell(value_425)
                                                                        _stmt_stack[-1].append(value_426)
                                                                        value_427 = local_t2p_l138_ca7e7b6362_410
                                                                        value_428 = _Cell(value_427)
                                                                        _stmt_stack[-1].append(value_428)
                                                                        value_429 = local_t2p_l139_5521bc3a57_417
                                                                        value_430 = _Cell(value_429)
                                                                        _stmt_stack[-1].append(value_430)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_431 = local_t2p_l107_4e12ac27c8_86.get()
                                                                                value_432 = _Cell(value_431)
                                                                                value_433 = _Vector([value_432], 1)
                                                                                local_t2p_l141_870182163f_433 = _roots.bind(_Cell(value_433))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_435 = _roots.keep(local_t2p_l141_870182163f_433)
                                                                            value_436 = value_435
                                                                        value_437 = _Cell(value_436)
                                                                        _stmt_stack[-1].append(value_437)
                                                                        value_438 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_426, value_428, value_430, value_437)
                                                                        _stmt_stack[-1].append(value_438)
                                                                        value_439 = value_438
                                                            else:
                                                                pass
                                            value_81()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_440():
                                                nonlocal local_t2p_l106_ce297db04e_74
                                                _stmt_stack.append([])
                                                try:
                                                    value_441 = local_t2p_l105_94afa48e74_69.get()
                                                    _stmt_stack[-1].append(value_441)
                                                    value_442 = _Cell(value_441)
                                                    _stmt_stack[-1].append(value_442)
                                                    value_443 = local_t2p_l106_ce297db04e_74
                                                    value_444 = value_443 + 1.0
                                                    value_445 = _Cell(value_444)
                                                    _stmt_stack[-1].append(value_445)
                                                    value_446 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_442, value_445)
                                                    local_t2p_l106_ce297db04e_74 = value_446
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_440()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_77:
                                if value_77.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l142_7614050236_446 = _roots.bind(_Cell(value_77.value))
                                        with _roots.heap.statement_context:
                                            value_448 = None
                                            try:
                                                try:
                                                    def value_450():
                                                        nonlocal local_t2p_l106_ce297db04e_74
                                                        with _roots.heap.statement_context:
                                                            value_451 = local_t2p_l105_94afa48e74_69.get()
                                                            _stmt_stack[-1].append(value_451)
                                                            value_452 = _Cell(value_451)
                                                            _stmt_stack[-1].append(value_452)
                                                            value_453 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_452)
                                                    value_450()
                                                except _Thrown as value_449:
                                                    if value_449.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l143_6d81c35155_453 = _roots.bind(_Cell(value_449.value))
                                                    else:
                                                        raise
                                            except BaseException as value_449:
                                                value_448 = value_449
                                            if not isinstance(value_448, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_448):
                                                        pass
                                                except BaseException as value_449:
                                                    value_448 = value_449
                                            if value_448 is not None:
                                                raise value_448
                                        _stmt_stack.append([])
                                        try:
                                            value_455 = local_t2p_l142_7614050236_446.get()
                                            _stmt_stack[-1].append(value_455)
                                            raise _Thrown("_exception_e18b50ad06c684", value_455, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_77:
                            value_76 = value_77
                        if not isinstance(value_76, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_76):
                                    _stmt_stack.append([])
                                    try:
                                        value_456 = local_t2p_l105_94afa48e74_69.get()
                                        _stmt_stack[-1].append(value_456)
                                        value_457 = _Cell(value_456)
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_457)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_77:
                                value_76 = value_77
                        if value_76 is not None:
                            raise value_76
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_459 = local_t2p_l98_fb80d8a83a_7.get()
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_460)
                        _stmt_stack[-1].append(value_461)
                        local_t2p_l144_afba9a0f90_461 = value_461
                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_461)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_463 = local_t2p_l144_afba9a0f90_461
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = "join"
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_464, value_467)
                        _stmt_stack[-1].append(value_468)
                        local_t2p_l145_0cd52f4c23_468 = value_468
                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_468)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_470 = local_t2p_l144_afba9a0f90_461
                        value_471 = _Cell(value_470)
                        _stmt_stack[-1].append(value_471)
                        value_472 = local_t2p_l145_0cd52f4c23_468
                        value_473 = _Cell(value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_471, value_473)
                        _stmt_stack[-1].append(value_474)
                        local_t2p_l146_e0c98ecf34_474 = value_474
                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_474)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_476 = local_t2p_l146_e0c98ecf34_474
                    value_477 = _Cell(value_476)
                    _stmt_stack[-1].append(value_477)
                    value_478 = local_t2p_l144_afba9a0f90_461
                    value_479 = _Cell(value_478)
                    _stmt_stack[-1].append(value_479)
                    value_480 = local_t2p_l145_0cd52f4c23_468
                    value_481 = _Cell(value_480)
                    _stmt_stack[-1].append(value_481)
                    with _roots.heap.scope_context:
                        try:
                            value_482 = ""
                            value_483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_482,))
                            value_484 = _Cell(value_483)
                            value_485 = _Vector([value_484], 1)
                            local_t2p_l147_f90dc91665_485 = _roots.bind(_Cell(value_485))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_487 = _roots.keep(local_t2p_l147_f90dc91665_485)
                        value_488 = value_487
                    value_489 = _Cell(value_488)
                    _stmt_stack[-1].append(value_489)
                    value_490 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_477, value_479, value_481, value_489)
                    _stmt_stack[-1].append(value_490)
                    value_491 = value_490
                raise _Return(value_491)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_492)
                raise _Return(value_492)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0(state, local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l326_c078a6d1d4_3, local_t2p_l327_e6eb69a503_4, local_t2p_l328_670452ffce_5, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0, unit_12834f974dd7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_6 as unit_12834f974dd7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0 = True
    with state._heap.frame(state, (local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l326_c078a6d1d4_3, local_t2p_l327_e6eb69a503_4, local_t2p_l328_670452ffce_5, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l330_a7a556d2e6_7.get()
                        local_t2p_l331_04a0b96ad3_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l331_04a0b96ad3_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        with _roots.heap.scope_context:
                            try:
                                value_15 = _Vector([], 0)
                                local_t2p_l332_2e8e5cea2c_15 = _roots.bind(_Cell(value_15))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l332_2e8e5cea2c_15)
                            value_18 = value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_14 = value_20
                    else:
                        value_21 = local_t2p_l331_04a0b96ad3_9
                        value_14 = value_21
                    value_22 = _roots.keep(value_14)
                local_t2p_l333_c4a0bbdee7_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l329_66e44cccec_6.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("issues")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l334_b526001ead_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l334_b526001ead_29.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(0.0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_32, value_33)
                        local_t2p_l335_a902c26e78_34 = value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_38 = local_t2p_l335_a902c26e78_34
                                            value_39 = value_38 >= 0.0
                                            value_40 = value_39
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_40:
                                            break
                                        try:
                                            def value_41():
                                                nonlocal local_t2p_l335_a902c26e78_34
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_42 = local_t2p_l334_b526001ead_29.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = local_t2p_l335_a902c26e78_34
                                                        value_45 = _Cell(value_44)
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_43, value_45)
                                                        _stmt_stack[-1].append(value_46)
                                                        local_t2p_l336_38fbb941ca_46 = _roots.bind(_Cell(value_46))
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l337_e2a8cb9c5b_47 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_49 = local_t2p_l337_e2a8cb9c5b_47
                                                            if value_49:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_50 = local_t2p_l336_38fbb941ca_46.get()
                                                                            _stmt_stack[-1].append(value_50)
                                                                            value_51 = _Cell(value_50)
                                                                            _stmt_stack[-1].append(value_51)
                                                                            value_52 = _Cell("code")
                                                                            _stmt_stack[-1].append(value_52)
                                                                            value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                                                            _stmt_stack[-1].append(value_53)
                                                                            value_54 = _Cell(value_53)
                                                                            _stmt_stack[-1].append(value_54)
                                                                            value_55 = "invalid_union"
                                                                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                                                                            _stmt_stack[-1].append(value_56)
                                                                            value_57 = _Cell(value_56)
                                                                            _stmt_stack[-1].append(value_57)
                                                                            value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_54, value_57)
                                                                            value_59 = value_58
                                                                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                                                                            _stmt_stack[-1].append(value_60)
                                                                            local_t2p_l338_73e917c1d2_60 = value_60
                                                                            _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_60)
                                                                        value_62 = local_t2p_l338_73e917c1d2_60
                                                                        value_63 = _Cell(value_62)
                                                                        _stmt_stack[-1].append(value_63)
                                                                        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                                                                        if value_64:
                                                                            value_66 = local_t2p_l336_38fbb941ca_46.get()
                                                                            _stmt_stack[-1].append(value_66)
                                                                            value_67 = _Cell(value_66)
                                                                            _stmt_stack[-1].append(value_67)
                                                                            value_68 = _Cell("errors")
                                                                            _stmt_stack[-1].append(value_68)
                                                                            value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                                                                            _stmt_stack[-1].append(value_69)
                                                                            value_70 = _Cell(value_69)
                                                                            _stmt_stack[-1].append(value_70)
                                                                            value_71 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_71)
                                                                            value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                                                                            _stmt_stack[-1].append(value_72)
                                                                            value_65 = value_72
                                                                        else:
                                                                            value_73 = local_t2p_l338_73e917c1d2_60
                                                                            value_65 = value_73
                                                                        value_74 = _roots.keep(value_65)
                                                                    value_75 = _Cell(value_74)
                                                                    _stmt_stack[-1].append(value_75)
                                                                    value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_75)
                                                                    if value_76:
                                                                        try:
                                                                            local_t2p_l337_e2a8cb9c5b_47 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_77 = local_t2p_l336_38fbb941ca_46.get()
                                                                                    _stmt_stack[-1].append(value_77)
                                                                                    value_78 = _Cell(value_77)
                                                                                    _stmt_stack[-1].append(value_78)
                                                                                    value_79 = _Cell("errors")
                                                                                    _stmt_stack[-1].append(value_79)
                                                                                    value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                                                                                    _stmt_stack[-1].append(value_80)
                                                                                    local_t2p_l339_697156627f_80 = value_80
                                                                                    _roots.scopes[-1].append(local_t2p_l339_697156627f_80)
                                                                                with _roots.heap.statement_context:
                                                                                    value_82 = local_t2p_l339_697156627f_80
                                                                                    value_83 = _Cell(value_82)
                                                                                    _stmt_stack[-1].append(value_83)
                                                                                    value_84 = "map"
                                                                                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                                                                    _stmt_stack[-1].append(value_85)
                                                                                    value_86 = _Cell(value_85)
                                                                                    _stmt_stack[-1].append(value_86)
                                                                                    value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_83, value_86)
                                                                                    _stmt_stack[-1].append(value_87)
                                                                                    local_t2p_l340_8671252379_87 = value_87
                                                                                    _roots.scopes[-1].append(local_t2p_l340_8671252379_87)
                                                                                with _roots.heap.statement_context:
                                                                                    value_89 = local_t2p_l339_697156627f_80
                                                                                    value_90 = _Cell(value_89)
                                                                                    _stmt_stack[-1].append(value_90)
                                                                                    value_91 = local_t2p_l340_8671252379_87
                                                                                    value_92 = _Cell(value_91)
                                                                                    _stmt_stack[-1].append(value_92)
                                                                                    value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_90, value_92)
                                                                                    _stmt_stack[-1].append(value_93)
                                                                                    local_t2p_l341_e05c5baa67_93 = value_93
                                                                                    _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_93)
                                                                                value_95 = local_t2p_l341_e05c5baa67_93
                                                                                value_96 = _Cell(value_95)
                                                                                _stmt_stack[-1].append(value_96)
                                                                                value_97 = local_t2p_l339_697156627f_80
                                                                                value_98 = _Cell(value_97)
                                                                                _stmt_stack[-1].append(value_98)
                                                                                value_99 = local_t2p_l340_8671252379_87
                                                                                value_100 = _Cell(value_99)
                                                                                _stmt_stack[-1].append(value_100)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_101 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_101)
                                                                                        value_102 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_102)
                                                                                        value_103 = _Cell("(issues) => processError({ issues }, [...path, ...issue.path])")
                                                                                        _stmt_stack[-1].append(value_103)
                                                                                        value_104 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_104)
                                                                                        value_105 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_105)
                                                                                        value_106 = local_t2p_l325_70cef00322_2.get()
                                                                                        _stmt_stack[-1].append(value_106)
                                                                                        value_107 = _Cell(value_106)
                                                                                        _stmt_stack[-1].append(value_107)
                                                                                        value_108 = local_t2p_l333_c4a0bbdee7_22.get()
                                                                                        _stmt_stack[-1].append(value_108)
                                                                                        value_109 = _Cell(value_108)
                                                                                        _stmt_stack[-1].append(value_109)
                                                                                        value_110 = local_t2p_l336_38fbb941ca_46.get()
                                                                                        _stmt_stack[-1].append(value_110)
                                                                                        value_111 = _Cell(value_110)
                                                                                        _stmt_stack[-1].append(value_111)
                                                                                        def value_112(capture0, capture1, capture2):
                                                                                            def invoke(argument3, argument4, argument5, argument6):
                                                                                                return unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                                            def clone():
                                                                                                value_113 = capture0.get()
                                                                                                value_114 = _Cell(value_113)
                                                                                                value_115 = capture1.get()
                                                                                                value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                                                                                value_117 = _Cell(value_116)
                                                                                                value_118 = capture2.get()
                                                                                                value_119 = _storage._copy_e18b50ad06c684(value_118, True)
                                                                                                value_120 = _Cell(value_119)
                                                                                                return value_112(value_114, value_117, value_120)
                                                                                            return _Function(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da, invoke, clone, state._function_code(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da), (state, capture0, capture1, capture2,))
                                                                                        value_121 = _roots.keep(value_112(value_107, value_109, value_111))
                                                                                        value_122 = _Cell(value_121)
                                                                                        _stmt_stack[-1].append(value_122)
                                                                                        value_123 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_101, value_102, value_103, value_104, value_105, value_122)
                                                                                        _stmt_stack[-1].append(value_123)
                                                                                        value_124 = _Cell(value_123)
                                                                                        _stmt_stack[-1].append(value_124)
                                                                                        value_125 = _roots.keep(_Vector([value_124], 1))
                                                                                        local_t2p_l342_b343c6b969_125 = _roots.bind(_Cell(value_125))
                                                                                    value_127 = _roots.keep(local_t2p_l342_b343c6b969_125)
                                                                                    value_128 = value_127
                                                                                value_129 = _Cell(value_128)
                                                                                _stmt_stack[-1].append(value_129)
                                                                                value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_96, value_98, value_100, value_129)
                                                                                _stmt_stack[-1].append(value_130)
                                                                                value_131 = value_130
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_132 = local_t2p_l337_e2a8cb9c5b_47
                                                            if value_132:
                                                                with _roots.heap.statement_context:
                                                                    value_133 = local_t2p_l336_38fbb941ca_46.get()
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = _Cell(value_133)
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = _Cell("code")
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_134, value_135)
                                                                    _stmt_stack[-1].append(value_136)
                                                                    value_137 = _Cell(value_136)
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = "invalid_key"
                                                                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = _Cell(value_139)
                                                                    _stmt_stack[-1].append(value_140)
                                                                    value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_137, value_140)
                                                                    value_142 = value_141
                                                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = _Cell(value_143)
                                                                    _stmt_stack[-1].append(value_144)
                                                                    value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_144)
                                                                    if value_145:
                                                                        try:
                                                                            local_t2p_l337_e2a8cb9c5b_47 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_146 = local_t2p_l325_70cef00322_2.get()
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = _Cell(value_146)
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = _Cell(value_148)
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = _Cell(value_150)
                                                                            _stmt_stack[-1].append(value_151)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                            _stmt_stack[-1].append(value_152)
                                                                                            local_t2p_l343_a5205c3b57_152 = value_152
                                                                                            _roots.scopes[-1].append(local_t2p_l343_a5205c3b57_152)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_154 = local_t2p_l343_a5205c3b57_152
                                                                                            value_155 = _Cell(value_154)
                                                                                            _stmt_stack[-1].append(value_155)
                                                                                            value_156 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_156)
                                                                                            value_157 = local_t2p_l336_38fbb941ca_46.get()
                                                                                            _stmt_stack[-1].append(value_157)
                                                                                            value_158 = _Cell(value_157)
                                                                                            _stmt_stack[-1].append(value_158)
                                                                                            value_159 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_159)
                                                                                            value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                                                                                            _stmt_stack[-1].append(value_160)
                                                                                            value_161 = _Cell(value_160)
                                                                                            _stmt_stack[-1].append(value_161)
                                                                                            value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_155, value_156, value_161)
                                                                                        value_163 = local_t2p_l343_a5205c3b57_152
                                                                                        value_164 = value_163
                                                                                    value_165 = _Cell(value_164)
                                                                                    _stmt_stack[-1].append(value_165)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_166 = _Vector([], 0)
                                                                                            local_t2p_l344_14dfc5db96_166 = _roots.bind(_Cell(value_166))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_168 = _roots.keep(local_t2p_l344_14dfc5db96_166)
                                                                                            value_169 = _Cell(value_168)
                                                                                            _stmt_stack[-1].append(value_169)
                                                                                            value_170 = local_t2p_l333_c4a0bbdee7_22.get()
                                                                                            _stmt_stack[-1].append(value_170)
                                                                                            value_171 = _Cell(value_170)
                                                                                            _stmt_stack[-1].append(value_171)
                                                                                            value_172 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_169, value_171)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_173 = _roots.keep(local_t2p_l344_14dfc5db96_166)
                                                                                            value_174 = _Cell(value_173)
                                                                                            _stmt_stack[-1].append(value_174)
                                                                                            value_175 = local_t2p_l336_38fbb941ca_46.get()
                                                                                            _stmt_stack[-1].append(value_175)
                                                                                            value_176 = _Cell(value_175)
                                                                                            _stmt_stack[-1].append(value_176)
                                                                                            value_177 = _Cell("path")
                                                                                            _stmt_stack[-1].append(value_177)
                                                                                            value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_176, value_177)
                                                                                            _stmt_stack[-1].append(value_178)
                                                                                            value_179 = _Cell(value_178)
                                                                                            _stmt_stack[-1].append(value_179)
                                                                                            value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_174, value_179)
                                                                                        value_181 = _roots.keep(local_t2p_l344_14dfc5db96_166)
                                                                                        value_182 = value_181
                                                                                    value_183 = _Cell(value_182)
                                                                                    _stmt_stack[-1].append(value_183)
                                                                                    value_184 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_183)
                                                                                    _stmt_stack[-1].append(value_184)
                                                                                    value_185 = _Cell(value_184)
                                                                                    _stmt_stack[-1].append(value_185)
                                                                                    value_186 = _roots.keep(_Vector([value_165, value_185], 2))
                                                                                    local_t2p_l345_3f7dd99a61_186 = _roots.bind(_Cell(value_186))
                                                                                value_188 = _roots.keep(local_t2p_l345_3f7dd99a61_186)
                                                                                value_189 = value_188
                                                                            value_190 = _Cell(value_189)
                                                                            _stmt_stack[-1].append(value_190)
                                                                            value_191 = _Cell("processError")
                                                                            _stmt_stack[-1].append(value_191)
                                                                            value_192 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_192)
                                                                            value_193 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_149, value_151, value_190, value_191, value_192)
                                                                            _stmt_stack[-1].append(value_193)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_194 = local_t2p_l337_e2a8cb9c5b_47
                                                            if value_194:
                                                                with _roots.heap.statement_context:
                                                                    value_195 = local_t2p_l336_38fbb941ca_46.get()
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = _Cell(value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = _Cell("code")
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_196, value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = _Cell(value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = "invalid_element"
                                                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = _Cell(value_201)
                                                                    _stmt_stack[-1].append(value_202)
                                                                    value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_199, value_202)
                                                                    value_204 = value_203
                                                                    value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = _Cell(value_205)
                                                                    _stmt_stack[-1].append(value_206)
                                                                    value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_206)
                                                                    if value_207:
                                                                        try:
                                                                            local_t2p_l337_e2a8cb9c5b_47 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_208 = local_t2p_l325_70cef00322_2.get()
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = _Cell(value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = _Cell(value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_214 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                            _stmt_stack[-1].append(value_214)
                                                                                            local_t2p_l346_6915abd1f2_214 = value_214
                                                                                            _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_214)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_216 = local_t2p_l346_6915abd1f2_214
                                                                                            value_217 = _Cell(value_216)
                                                                                            _stmt_stack[-1].append(value_217)
                                                                                            value_218 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_218)
                                                                                            value_219 = local_t2p_l336_38fbb941ca_46.get()
                                                                                            _stmt_stack[-1].append(value_219)
                                                                                            value_220 = _Cell(value_219)
                                                                                            _stmt_stack[-1].append(value_220)
                                                                                            value_221 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_221)
                                                                                            value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                                                                                            _stmt_stack[-1].append(value_222)
                                                                                            value_223 = _Cell(value_222)
                                                                                            _stmt_stack[-1].append(value_223)
                                                                                            value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_217, value_218, value_223)
                                                                                        value_225 = local_t2p_l346_6915abd1f2_214
                                                                                        value_226 = value_225
                                                                                    value_227 = _Cell(value_226)
                                                                                    _stmt_stack[-1].append(value_227)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_228 = _Vector([], 0)
                                                                                            local_t2p_l347_8684e3be51_228 = _roots.bind(_Cell(value_228))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_230 = _roots.keep(local_t2p_l347_8684e3be51_228)
                                                                                            value_231 = _Cell(value_230)
                                                                                            _stmt_stack[-1].append(value_231)
                                                                                            value_232 = local_t2p_l333_c4a0bbdee7_22.get()
                                                                                            _stmt_stack[-1].append(value_232)
                                                                                            value_233 = _Cell(value_232)
                                                                                            _stmt_stack[-1].append(value_233)
                                                                                            value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_231, value_233)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_235 = _roots.keep(local_t2p_l347_8684e3be51_228)
                                                                                            value_236 = _Cell(value_235)
                                                                                            _stmt_stack[-1].append(value_236)
                                                                                            value_237 = local_t2p_l336_38fbb941ca_46.get()
                                                                                            _stmt_stack[-1].append(value_237)
                                                                                            value_238 = _Cell(value_237)
                                                                                            _stmt_stack[-1].append(value_238)
                                                                                            value_239 = _Cell("path")
                                                                                            _stmt_stack[-1].append(value_239)
                                                                                            value_240 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_238, value_239)
                                                                                            _stmt_stack[-1].append(value_240)
                                                                                            value_241 = _Cell(value_240)
                                                                                            _stmt_stack[-1].append(value_241)
                                                                                            value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_236, value_241)
                                                                                        value_243 = _roots.keep(local_t2p_l347_8684e3be51_228)
                                                                                        value_244 = value_243
                                                                                    value_245 = _Cell(value_244)
                                                                                    _stmt_stack[-1].append(value_245)
                                                                                    value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_245)
                                                                                    _stmt_stack[-1].append(value_246)
                                                                                    value_247 = _Cell(value_246)
                                                                                    _stmt_stack[-1].append(value_247)
                                                                                    value_248 = _roots.keep(_Vector([value_227, value_247], 2))
                                                                                    local_t2p_l348_5ae7dcd2e8_248 = _roots.bind(_Cell(value_248))
                                                                                value_250 = _roots.keep(local_t2p_l348_5ae7dcd2e8_248)
                                                                                value_251 = value_250
                                                                            value_252 = _Cell(value_251)
                                                                            _stmt_stack[-1].append(value_252)
                                                                            value_253 = _Cell("processError")
                                                                            _stmt_stack[-1].append(value_253)
                                                                            value_254 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_254)
                                                                            value_255 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_211, value_213, value_252, value_253, value_254)
                                                                            _stmt_stack[-1].append(value_255)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_256 = local_t2p_l337_e2a8cb9c5b_47
                                                            if value_256:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_257 = _Cell("fullpath")
                                                                        _stmt_stack[-1].append(value_257)
                                                                        value_258 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_258)
                                                                        value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_257, value_258)
                                                                        _stmt_stack[-1].append(value_259)
                                                                        local_t2p_l349_5e2d6d5316_259 = _roots.bind(_Cell(value_259))
                                                                    with _roots.heap.statement_context:
                                                                        value_261 = local_t2p_l349_5e2d6d5316_259.get()
                                                                        _stmt_stack[-1].append(value_261)
                                                                        value_262 = _Cell(value_261)
                                                                        _stmt_stack[-1].append(value_262)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_263 = _Vector([], 0)
                                                                                local_t2p_l350_8dda48208b_263 = _roots.bind(_Cell(value_263))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_265 = _roots.keep(local_t2p_l350_8dda48208b_263)
                                                                                value_266 = _Cell(value_265)
                                                                                _stmt_stack[-1].append(value_266)
                                                                                value_267 = local_t2p_l333_c4a0bbdee7_22.get()
                                                                                _stmt_stack[-1].append(value_267)
                                                                                value_268 = _Cell(value_267)
                                                                                _stmt_stack[-1].append(value_268)
                                                                                value_269 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_266, value_268)
                                                                            with _roots.heap.statement_context:
                                                                                value_270 = _roots.keep(local_t2p_l350_8dda48208b_263)
                                                                                value_271 = _Cell(value_270)
                                                                                _stmt_stack[-1].append(value_271)
                                                                                value_272 = local_t2p_l336_38fbb941ca_46.get()
                                                                                _stmt_stack[-1].append(value_272)
                                                                                value_273 = _Cell(value_272)
                                                                                _stmt_stack[-1].append(value_273)
                                                                                value_274 = _Cell("path")
                                                                                _stmt_stack[-1].append(value_274)
                                                                                value_275 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_273, value_274)
                                                                                _stmt_stack[-1].append(value_275)
                                                                                value_276 = _Cell(value_275)
                                                                                _stmt_stack[-1].append(value_276)
                                                                                value_277 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_271, value_276)
                                                                            value_278 = _roots.keep(local_t2p_l350_8dda48208b_263)
                                                                            value_279 = value_278
                                                                        value_280 = _Cell(value_279)
                                                                        _stmt_stack[-1].append(value_280)
                                                                        value_281 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_280)
                                                                        _stmt_stack[-1].append(value_281)
                                                                        value_282 = _Cell(value_281)
                                                                        _stmt_stack[-1].append(value_282)
                                                                        value_283 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_262, value_282)
                                                                    with _roots.heap.statement_context:
                                                                        value_284 = local_t2p_l349_5e2d6d5316_259.get()
                                                                        _stmt_stack[-1].append(value_284)
                                                                        value_285 = _Cell(value_284)
                                                                        _stmt_stack[-1].append(value_285)
                                                                        value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                                                        _stmt_stack[-1].append(value_286)
                                                                        value_287 = _Cell(value_286)
                                                                        _stmt_stack[-1].append(value_287)
                                                                        value_288 = _Cell("length")
                                                                        _stmt_stack[-1].append(value_288)
                                                                        value_289 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_287, value_288)
                                                                        _stmt_stack[-1].append(value_289)
                                                                        value_290 = _Cell(value_289)
                                                                        _stmt_stack[-1].append(value_290)
                                                                        value_291 = 0.0
                                                                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_291,))
                                                                        _stmt_stack[-1].append(value_292)
                                                                        value_293 = _Cell(value_292)
                                                                        _stmt_stack[-1].append(value_293)
                                                                        value_294 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_290, value_293)
                                                                        value_295 = value_294
                                                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_295,))
                                                                        _stmt_stack[-1].append(value_296)
                                                                        value_297 = _Cell(value_296)
                                                                        _stmt_stack[-1].append(value_297)
                                                                        value_298 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_297)
                                                                        if value_298:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_299 = local_t2p_l324_b4cf9a5979_1.get()
                                                                                        _stmt_stack[-1].append(value_299)
                                                                                        value_300 = _Cell(value_299)
                                                                                        _stmt_stack[-1].append(value_300)
                                                                                        value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300)
                                                                                        _stmt_stack[-1].append(value_301)
                                                                                        value_302 = _Cell(value_301)
                                                                                        _stmt_stack[-1].append(value_302)
                                                                                        value_303 = _Cell("_errors")
                                                                                        _stmt_stack[-1].append(value_303)
                                                                                        value_304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_302, value_303)
                                                                                        _stmt_stack[-1].append(value_304)
                                                                                        local_t2p_l351_b2d5fd1391_304 = value_304
                                                                                        _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_304)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_306 = local_t2p_l351_b2d5fd1391_304
                                                                                        value_307 = _Cell(value_306)
                                                                                        _stmt_stack[-1].append(value_307)
                                                                                        value_308 = "push"
                                                                                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                                                                                        _stmt_stack[-1].append(value_309)
                                                                                        value_310 = _Cell(value_309)
                                                                                        _stmt_stack[-1].append(value_310)
                                                                                        value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_307, value_310)
                                                                                        _stmt_stack[-1].append(value_311)
                                                                                        local_t2p_l352_a99d0414e6_311 = value_311
                                                                                        _roots.scopes[-1].append(local_t2p_l352_a99d0414e6_311)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_313 = local_t2p_l351_b2d5fd1391_304
                                                                                        value_314 = _Cell(value_313)
                                                                                        _stmt_stack[-1].append(value_314)
                                                                                        value_315 = local_t2p_l352_a99d0414e6_311
                                                                                        value_316 = _Cell(value_315)
                                                                                        _stmt_stack[-1].append(value_316)
                                                                                        value_317 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_314, value_316)
                                                                                        _stmt_stack[-1].append(value_317)
                                                                                        local_t2p_l353_e7ab0aad91_317 = value_317
                                                                                        _roots.scopes[-1].append(local_t2p_l353_e7ab0aad91_317)
                                                                                    value_319 = local_t2p_l353_e7ab0aad91_317
                                                                                    value_320 = _Cell(value_319)
                                                                                    _stmt_stack[-1].append(value_320)
                                                                                    value_321 = local_t2p_l351_b2d5fd1391_304
                                                                                    value_322 = _Cell(value_321)
                                                                                    _stmt_stack[-1].append(value_322)
                                                                                    value_323 = local_t2p_l352_a99d0414e6_311
                                                                                    value_324 = _Cell(value_323)
                                                                                    _stmt_stack[-1].append(value_324)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_325 = local_t2p_l323_ed570822ba_0.get()
                                                                                            _stmt_stack[-1].append(value_325)
                                                                                            value_326 = _Cell(value_325)
                                                                                            _stmt_stack[-1].append(value_326)
                                                                                            value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_327)
                                                                                            value_328 = _Cell(value_327)
                                                                                            _stmt_stack[-1].append(value_328)
                                                                                            def value_329():
                                                                                                nonlocal local_t2p_l335_a902c26e78_34, local_t2p_l337_e2a8cb9c5b_47
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_330 = local_t2p_l336_38fbb941ca_46.get()
                                                                                                        value_331 = _Cell(value_330)
                                                                                                        value_332 = _Vector([value_331], 1)
                                                                                                        local_t2p_l354_3cc7795cc5_332 = _roots.bind(_Cell(value_332))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_334 = _roots.keep(local_t2p_l354_3cc7795cc5_332)
                                                                                                    value_335 = value_334
                                                                                                return value_335
                                                                                            value_336 = _roots.keep(value_329())
                                                                                            value_337 = _Cell(value_336)
                                                                                            _stmt_stack[-1].append(value_337)
                                                                                            value_338 = _Cell("mapper")
                                                                                            _stmt_stack[-1].append(value_338)
                                                                                            value_339 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_339)
                                                                                            value_340 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_326, value_328, value_337, value_338, value_339)
                                                                                            _stmt_stack[-1].append(value_340)
                                                                                            value_341 = _Cell(value_340)
                                                                                            _stmt_stack[-1].append(value_341)
                                                                                            value_342 = _roots.keep(_Vector([value_341], 1))
                                                                                            local_t2p_l355_f589554cb5_342 = _roots.bind(_Cell(value_342))
                                                                                        value_344 = _roots.keep(local_t2p_l355_f589554cb5_342)
                                                                                        value_345 = value_344
                                                                                    value_346 = _Cell(value_345)
                                                                                    _stmt_stack[-1].append(value_346)
                                                                                    value_347 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_320, value_322, value_324, value_346)
                                                                                    _stmt_stack[-1].append(value_347)
                                                                                    value_348 = value_347
                                                                        else:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_349 = _Cell("curr")
                                                                                    _stmt_stack[-1].append(value_349)
                                                                                    value_350 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_350)
                                                                                    value_351 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_349, value_350)
                                                                                    _stmt_stack[-1].append(value_351)
                                                                                    local_t2p_l356_bd67c8ae33_351 = _roots.bind(_Cell(value_351))
                                                                                with _roots.heap.statement_context:
                                                                                    value_353 = _Cell("i")
                                                                                    _stmt_stack[-1].append(value_353)
                                                                                    value_354 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_354)
                                                                                    value_355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_353, value_354)
                                                                                    _stmt_stack[-1].append(value_355)
                                                                                    local_t2p_l357_942e417ea2_355 = _roots.bind(_Cell(value_355))
                                                                                with _roots.heap.statement_context:
                                                                                    value_357 = local_t2p_l356_bd67c8ae33_351.get()
                                                                                    _stmt_stack[-1].append(value_357)
                                                                                    value_358 = _Cell(value_357)
                                                                                    _stmt_stack[-1].append(value_358)
                                                                                    value_359 = local_t2p_l324_b4cf9a5979_1.get()
                                                                                    _stmt_stack[-1].append(value_359)
                                                                                    value_360 = _Cell(value_359)
                                                                                    _stmt_stack[-1].append(value_360)
                                                                                    value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_360)
                                                                                    _stmt_stack[-1].append(value_361)
                                                                                    value_362 = _Cell(value_361)
                                                                                    _stmt_stack[-1].append(value_362)
                                                                                    value_363 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_358, value_362)
                                                                                with _roots.heap.statement_context:
                                                                                    value_364 = local_t2p_l357_942e417ea2_355.get()
                                                                                    _stmt_stack[-1].append(value_364)
                                                                                    value_365 = _Cell(value_364)
                                                                                    _stmt_stack[-1].append(value_365)
                                                                                    value_366 = 0.0
                                                                                    value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_366,))
                                                                                    _stmt_stack[-1].append(value_367)
                                                                                    value_368 = _Cell(value_367)
                                                                                    _stmt_stack[-1].append(value_368)
                                                                                    value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_365, value_368)
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_370 = local_t2p_l357_942e417ea2_355.get()
                                                                                            _stmt_stack[-1].append(value_370)
                                                                                            value_371 = _Cell(value_370)
                                                                                            _stmt_stack[-1].append(value_371)
                                                                                            value_372 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_371)
                                                                                            _stmt_stack[-1].append(value_372)
                                                                                            value_373 = _Cell(value_372)
                                                                                            _stmt_stack[-1].append(value_373)
                                                                                            value_374 = local_t2p_l349_5e2d6d5316_259.get()
                                                                                            _stmt_stack[-1].append(value_374)
                                                                                            value_375 = _Cell(value_374)
                                                                                            _stmt_stack[-1].append(value_375)
                                                                                            value_376 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_375)
                                                                                            _stmt_stack[-1].append(value_376)
                                                                                            value_377 = _Cell(value_376)
                                                                                            _stmt_stack[-1].append(value_377)
                                                                                            value_378 = _Cell("length")
                                                                                            _stmt_stack[-1].append(value_378)
                                                                                            value_379 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_377, value_378)
                                                                                            _stmt_stack[-1].append(value_379)
                                                                                            value_380 = _Cell(value_379)
                                                                                            _stmt_stack[-1].append(value_380)
                                                                                            value_381 = _Cell("Lt")
                                                                                            _stmt_stack[-1].append(value_381)
                                                                                            value_382 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_373, value_380, value_381)
                                                                                            value_383 = value_382
                                                                                            value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_383,))
                                                                                            _stmt_stack[-1].append(value_384)
                                                                                            value_385 = _Cell(value_384)
                                                                                            _stmt_stack[-1].append(value_385)
                                                                                            value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_385)
                                                                                            value_387 = value_386
                                                                                        if not value_387:
                                                                                            break
                                                                                        try:
                                                                                            def value_388():
                                                                                                nonlocal local_t2p_l335_a902c26e78_34, local_t2p_l337_e2a8cb9c5b_47
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_389 = _Cell("el")
                                                                                                        _stmt_stack[-1].append(value_389)
                                                                                                        value_390 = _Cell(False)
                                                                                                        _stmt_stack[-1].append(value_390)
                                                                                                        value_391 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_389, value_390)
                                                                                                        _stmt_stack[-1].append(value_391)
                                                                                                        local_t2p_l358_0a0b7adb78_391 = value_391
                                                                                                        _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_391)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_393 = _Cell("terminal")
                                                                                                        _stmt_stack[-1].append(value_393)
                                                                                                        value_394 = _Cell(False)
                                                                                                        _stmt_stack[-1].append(value_394)
                                                                                                        value_395 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_393, value_394)
                                                                                                        _stmt_stack[-1].append(value_395)
                                                                                                        local_t2p_l359_4d42653e51_395 = value_395
                                                                                                        _roots.scopes[-1].append(local_t2p_l359_4d42653e51_395)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_397 = _Cell("node")
                                                                                                        _stmt_stack[-1].append(value_397)
                                                                                                        value_398 = _Cell(False)
                                                                                                        _stmt_stack[-1].append(value_398)
                                                                                                        value_399 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_397, value_398)
                                                                                                        _stmt_stack[-1].append(value_399)
                                                                                                        local_t2p_l360_0fb3d2e78f_399 = value_399
                                                                                                        _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_399)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_401 = local_t2p_l358_0a0b7adb78_391
                                                                                                        value_402 = _Cell(value_401)
                                                                                                        _stmt_stack[-1].append(value_402)
                                                                                                        value_403 = local_t2p_l349_5e2d6d5316_259.get()
                                                                                                        _stmt_stack[-1].append(value_403)
                                                                                                        value_404 = _Cell(value_403)
                                                                                                        _stmt_stack[-1].append(value_404)
                                                                                                        value_405 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_404)
                                                                                                        _stmt_stack[-1].append(value_405)
                                                                                                        value_406 = _Cell(value_405)
                                                                                                        _stmt_stack[-1].append(value_406)
                                                                                                        value_407 = local_t2p_l357_942e417ea2_355.get()
                                                                                                        _stmt_stack[-1].append(value_407)
                                                                                                        value_408 = _Cell(value_407)
                                                                                                        _stmt_stack[-1].append(value_408)
                                                                                                        value_409 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_408)
                                                                                                        _stmt_stack[-1].append(value_409)
                                                                                                        value_410 = _Cell(value_409)
                                                                                                        _stmt_stack[-1].append(value_410)
                                                                                                        value_411 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_406, value_410)
                                                                                                        _stmt_stack[-1].append(value_411)
                                                                                                        value_412 = _Cell(value_411)
                                                                                                        _stmt_stack[-1].append(value_412)
                                                                                                        value_413 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_402, value_412)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_414 = local_t2p_l359_4d42653e51_395
                                                                                                        value_415 = _Cell(value_414)
                                                                                                        _stmt_stack[-1].append(value_415)
                                                                                                        value_416 = local_t2p_l357_942e417ea2_355.get()
                                                                                                        _stmt_stack[-1].append(value_416)
                                                                                                        value_417 = _Cell(value_416)
                                                                                                        _stmt_stack[-1].append(value_417)
                                                                                                        value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                                                                                        _stmt_stack[-1].append(value_418)
                                                                                                        value_419 = _Cell(value_418)
                                                                                                        _stmt_stack[-1].append(value_419)
                                                                                                        value_420 = local_t2p_l349_5e2d6d5316_259.get()
                                                                                                        _stmt_stack[-1].append(value_420)
                                                                                                        value_421 = _Cell(value_420)
                                                                                                        _stmt_stack[-1].append(value_421)
                                                                                                        value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421)
                                                                                                        _stmt_stack[-1].append(value_422)
                                                                                                        value_423 = _Cell(value_422)
                                                                                                        _stmt_stack[-1].append(value_423)
                                                                                                        value_424 = _Cell("length")
                                                                                                        _stmt_stack[-1].append(value_424)
                                                                                                        value_425 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_423, value_424)
                                                                                                        _stmt_stack[-1].append(value_425)
                                                                                                        value_426 = _Cell(value_425)
                                                                                                        _stmt_stack[-1].append(value_426)
                                                                                                        value_427 = 1.0
                                                                                                        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_427,))
                                                                                                        _stmt_stack[-1].append(value_428)
                                                                                                        value_429 = _Cell(value_428)
                                                                                                        _stmt_stack[-1].append(value_429)
                                                                                                        value_430 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_426, value_429)
                                                                                                        _stmt_stack[-1].append(value_430)
                                                                                                        value_431 = _Cell(value_430)
                                                                                                        _stmt_stack[-1].append(value_431)
                                                                                                        value_432 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_419, value_431)
                                                                                                        value_433 = value_432
                                                                                                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_433,))
                                                                                                        _stmt_stack[-1].append(value_434)
                                                                                                        value_435 = _Cell(value_434)
                                                                                                        _stmt_stack[-1].append(value_435)
                                                                                                        value_436 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_415, value_435)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_437 = local_t2p_l358_0a0b7adb78_391
                                                                                                        value_438 = _Cell(value_437)
                                                                                                        _stmt_stack[-1].append(value_438)
                                                                                                        value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                                                                                                        _stmt_stack[-1].append(value_439)
                                                                                                        value_440 = _Cell(value_439)
                                                                                                        _stmt_stack[-1].append(value_440)
                                                                                                        value_441 = "_errors"
                                                                                                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                                                                                                        _stmt_stack[-1].append(value_442)
                                                                                                        value_443 = _Cell(value_442)
                                                                                                        _stmt_stack[-1].append(value_443)
                                                                                                        value_444 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_440, value_443)
                                                                                                        value_445 = value_444
                                                                                                        value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_445,))
                                                                                                        _stmt_stack[-1].append(value_446)
                                                                                                        value_447 = _Cell(value_446)
                                                                                                        _stmt_stack[-1].append(value_447)
                                                                                                        value_448 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_447)
                                                                                                        if value_448:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_449 = local_t2p_l359_4d42653e51_395
                                                                                                                value_450 = _Cell(value_449)
                                                                                                                _stmt_stack[-1].append(value_450)
                                                                                                                value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450)
                                                                                                                _stmt_stack[-1].append(value_451)
                                                                                                                value_452 = _Cell(value_451)
                                                                                                                _stmt_stack[-1].append(value_452)
                                                                                                                value_453 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_452)
                                                                                                                if value_453:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_454 = local_t2p_l356_bd67c8ae33_351.get()
                                                                                                                                _stmt_stack[-1].append(value_454)
                                                                                                                                value_455 = _Cell(value_454)
                                                                                                                                _stmt_stack[-1].append(value_455)
                                                                                                                                value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                                                                                                                _stmt_stack[-1].append(value_456)
                                                                                                                                value_457 = _Cell(value_456)
                                                                                                                                _stmt_stack[-1].append(value_457)
                                                                                                                                value_458 = _Cell("_errors")
                                                                                                                                _stmt_stack[-1].append(value_458)
                                                                                                                                value_459 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_457, value_458)
                                                                                                                                _stmt_stack[-1].append(value_459)
                                                                                                                                local_t2p_l361_5f6d7b4964_459 = value_459
                                                                                                                                _roots.scopes[-1].append(local_t2p_l361_5f6d7b4964_459)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_461 = local_t2p_l361_5f6d7b4964_459
                                                                                                                                value_462 = _Cell(value_461)
                                                                                                                                _stmt_stack[-1].append(value_462)
                                                                                                                                value_463 = "push"
                                                                                                                                value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
                                                                                                                                _stmt_stack[-1].append(value_464)
                                                                                                                                value_465 = _Cell(value_464)
                                                                                                                                _stmt_stack[-1].append(value_465)
                                                                                                                                value_466 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_462, value_465)
                                                                                                                                _stmt_stack[-1].append(value_466)
                                                                                                                                local_t2p_l362_879b73cb89_466 = value_466
                                                                                                                                _roots.scopes[-1].append(local_t2p_l362_879b73cb89_466)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_468 = local_t2p_l361_5f6d7b4964_459
                                                                                                                                value_469 = _Cell(value_468)
                                                                                                                                _stmt_stack[-1].append(value_469)
                                                                                                                                value_470 = local_t2p_l362_879b73cb89_466
                                                                                                                                value_471 = _Cell(value_470)
                                                                                                                                _stmt_stack[-1].append(value_471)
                                                                                                                                value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_469, value_471)
                                                                                                                                _stmt_stack[-1].append(value_472)
                                                                                                                                local_t2p_l363_609a962c3d_472 = value_472
                                                                                                                                _roots.scopes[-1].append(local_t2p_l363_609a962c3d_472)
                                                                                                                            value_474 = local_t2p_l363_609a962c3d_472
                                                                                                                            value_475 = _Cell(value_474)
                                                                                                                            _stmt_stack[-1].append(value_475)
                                                                                                                            value_476 = local_t2p_l361_5f6d7b4964_459
                                                                                                                            value_477 = _Cell(value_476)
                                                                                                                            _stmt_stack[-1].append(value_477)
                                                                                                                            value_478 = local_t2p_l362_879b73cb89_466
                                                                                                                            value_479 = _Cell(value_478)
                                                                                                                            _stmt_stack[-1].append(value_479)
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_480 = local_t2p_l323_ed570822ba_0.get()
                                                                                                                                    _stmt_stack[-1].append(value_480)
                                                                                                                                    value_481 = _Cell(value_480)
                                                                                                                                    _stmt_stack[-1].append(value_481)
                                                                                                                                    value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                                    _stmt_stack[-1].append(value_482)
                                                                                                                                    value_483 = _Cell(value_482)
                                                                                                                                    _stmt_stack[-1].append(value_483)
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        try:
                                                                                                                                            value_484 = local_t2p_l336_38fbb941ca_46.get()
                                                                                                                                            value_485 = _Cell(value_484)
                                                                                                                                            value_486 = _Vector([value_485], 1)
                                                                                                                                            local_t2p_l364_986e6144f4_486 = _roots.bind(_Cell(value_486))
                                                                                                                                        finally:
                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                        value_488 = _roots.keep(local_t2p_l364_986e6144f4_486)
                                                                                                                                        value_489 = value_488
                                                                                                                                    value_490 = _Cell(value_489)
                                                                                                                                    _stmt_stack[-1].append(value_490)
                                                                                                                                    value_491 = _Cell("mapper")
                                                                                                                                    _stmt_stack[-1].append(value_491)
                                                                                                                                    value_492 = _Cell(True)
                                                                                                                                    _stmt_stack[-1].append(value_492)
                                                                                                                                    value_493 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_481, value_483, value_490, value_491, value_492)
                                                                                                                                    _stmt_stack[-1].append(value_493)
                                                                                                                                    value_494 = _Cell(value_493)
                                                                                                                                    _stmt_stack[-1].append(value_494)
                                                                                                                                    value_495 = _roots.keep(_Vector([value_494], 1))
                                                                                                                                    local_t2p_l365_dc11485d25_495 = _roots.bind(_Cell(value_495))
                                                                                                                                value_497 = _roots.keep(local_t2p_l365_dc11485d25_495)
                                                                                                                                value_498 = value_497
                                                                                                                            value_499 = _Cell(value_498)
                                                                                                                            _stmt_stack[-1].append(value_499)
                                                                                                                            value_500 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_475, value_477, value_479, value_499)
                                                                                                                            _stmt_stack[-1].append(value_500)
                                                                                                                            value_501 = value_500
                                                                                                                else:
                                                                                                                    pass
                                                                                                            with _roots.heap.statement_context:
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_502 = local_t2p_l357_942e417ea2_355.get()
                                                                                                                        _stmt_stack[-1].append(value_502)
                                                                                                                        value_503 = _Cell(value_502)
                                                                                                                        _stmt_stack[-1].append(value_503)
                                                                                                                        value_504 = _Cell("i")
                                                                                                                        _stmt_stack[-1].append(value_504)
                                                                                                                        value_505 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_503, value_504)
                                                                                                                        _stmt_stack[-1].append(value_505)
                                                                                                                        value_506 = _Cell(value_505)
                                                                                                                        _stmt_stack[-1].append(value_506)
                                                                                                                        value_507 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_506)
                                                                                                                        _stmt_stack[-1].append(value_507)
                                                                                                                        local_t2p_l366_a68c10f84e_507 = value_507
                                                                                                                        _roots.scopes[-1].append(local_t2p_l366_a68c10f84e_507)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_509 = local_t2p_l366_a68c10f84e_507
                                                                                                                        value_510 = _Cell(value_509)
                                                                                                                        _stmt_stack[-1].append(value_510)
                                                                                                                        value_511 = _Cell(1.0)
                                                                                                                        _stmt_stack[-1].append(value_511)
                                                                                                                        value_512 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_510, value_511)
                                                                                                                        _stmt_stack[-1].append(value_512)
                                                                                                                        local_t2p_l367_14d9630820_512 = value_512
                                                                                                                        _roots.scopes[-1].append(local_t2p_l367_14d9630820_512)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_514 = local_t2p_l357_942e417ea2_355.get()
                                                                                                                        _stmt_stack[-1].append(value_514)
                                                                                                                        value_515 = _Cell(value_514)
                                                                                                                        _stmt_stack[-1].append(value_515)
                                                                                                                        value_516 = local_t2p_l367_14d9630820_512
                                                                                                                        value_517 = _Cell(value_516)
                                                                                                                        _stmt_stack[-1].append(value_517)
                                                                                                                        value_518 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_515, value_517)
                                                                                                                    value_519 = local_t2p_l366_a68c10f84e_507
                                                                                                                    value_520 = value_519
                                                                                                            with _roots.heap.statement_context:
                                                                                                                raise _Continue()
                                                                                                        else:
                                                                                                            pass
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_521 = _Cell("Object")
                                                                                                                _stmt_stack[-1].append(value_521)
                                                                                                                value_522 = _Cell(True)
                                                                                                                _stmt_stack[-1].append(value_522)
                                                                                                                value_523 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_521, value_522)
                                                                                                                _stmt_stack[-1].append(value_523)
                                                                                                                value_524 = _Cell(value_523)
                                                                                                                _stmt_stack[-1].append(value_524)
                                                                                                                value_525 = _Cell("prototype")
                                                                                                                _stmt_stack[-1].append(value_525)
                                                                                                                value_526 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_524, value_525)
                                                                                                                _stmt_stack[-1].append(value_526)
                                                                                                                value_527 = _Cell(value_526)
                                                                                                                _stmt_stack[-1].append(value_527)
                                                                                                                value_528 = _Cell("hasOwnProperty")
                                                                                                                _stmt_stack[-1].append(value_528)
                                                                                                                value_529 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_527, value_528)
                                                                                                                _stmt_stack[-1].append(value_529)
                                                                                                                local_t2p_l368_362cc58a57_529 = value_529
                                                                                                                _roots.scopes[-1].append(local_t2p_l368_362cc58a57_529)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_531 = local_t2p_l368_362cc58a57_529
                                                                                                                value_532 = _Cell(value_531)
                                                                                                                _stmt_stack[-1].append(value_532)
                                                                                                                value_533 = "call"
                                                                                                                value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_533,))
                                                                                                                _stmt_stack[-1].append(value_534)
                                                                                                                value_535 = _Cell(value_534)
                                                                                                                _stmt_stack[-1].append(value_535)
                                                                                                                value_536 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_532, value_535)
                                                                                                                _stmt_stack[-1].append(value_536)
                                                                                                                local_t2p_l369_94f30f14f9_536 = value_536
                                                                                                                _roots.scopes[-1].append(local_t2p_l369_94f30f14f9_536)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_538 = local_t2p_l368_362cc58a57_529
                                                                                                                value_539 = _Cell(value_538)
                                                                                                                _stmt_stack[-1].append(value_539)
                                                                                                                value_540 = local_t2p_l369_94f30f14f9_536
                                                                                                                value_541 = _Cell(value_540)
                                                                                                                _stmt_stack[-1].append(value_541)
                                                                                                                value_542 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_539, value_541)
                                                                                                                _stmt_stack[-1].append(value_542)
                                                                                                                local_t2p_l370_2b87c65c33_542 = value_542
                                                                                                                _roots.scopes[-1].append(local_t2p_l370_2b87c65c33_542)
                                                                                                            value_544 = local_t2p_l370_2b87c65c33_542
                                                                                                            value_545 = _Cell(value_544)
                                                                                                            _stmt_stack[-1].append(value_545)
                                                                                                            value_546 = local_t2p_l368_362cc58a57_529
                                                                                                            value_547 = _Cell(value_546)
                                                                                                            _stmt_stack[-1].append(value_547)
                                                                                                            value_548 = local_t2p_l369_94f30f14f9_536
                                                                                                            value_549 = _Cell(value_548)
                                                                                                            _stmt_stack[-1].append(value_549)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_550 = local_t2p_l356_bd67c8ae33_351.get()
                                                                                                                    _stmt_stack[-1].append(value_550)
                                                                                                                    value_551 = _Cell(value_550)
                                                                                                                    _stmt_stack[-1].append(value_551)
                                                                                                                    value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551)
                                                                                                                    _stmt_stack[-1].append(value_552)
                                                                                                                    value_553 = _Cell(value_552)
                                                                                                                    _stmt_stack[-1].append(value_553)
                                                                                                                    value_554 = local_t2p_l358_0a0b7adb78_391
                                                                                                                    value_555 = _Cell(value_554)
                                                                                                                    _stmt_stack[-1].append(value_555)
                                                                                                                    value_556 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_555)
                                                                                                                    _stmt_stack[-1].append(value_556)
                                                                                                                    value_557 = _Cell(value_556)
                                                                                                                    _stmt_stack[-1].append(value_557)
                                                                                                                    value_558 = _roots.keep(_Vector([value_553, value_557], 2))
                                                                                                                    local_t2p_l371_6ecd3c440e_558 = _roots.bind(_Cell(value_558))
                                                                                                                value_560 = _roots.keep(local_t2p_l371_6ecd3c440e_558)
                                                                                                                value_561 = value_560
                                                                                                            value_562 = _Cell(value_561)
                                                                                                            _stmt_stack[-1].append(value_562)
                                                                                                            value_563 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_545, value_547, value_549, value_562)
                                                                                                            _stmt_stack[-1].append(value_563)
                                                                                                            value_564 = value_563
                                                                                                        value_565 = _Cell(value_564)
                                                                                                        _stmt_stack[-1].append(value_565)
                                                                                                        value_566 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_565)
                                                                                                        value_567 = not (value_566)
                                                                                                        value_568 = value_567
                                                                                                        value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_568,))
                                                                                                        _stmt_stack[-1].append(value_569)
                                                                                                        value_570 = _Cell(value_569)
                                                                                                        _stmt_stack[-1].append(value_570)
                                                                                                        value_571 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_570)
                                                                                                        if value_571:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_572 = _Cell("Object")
                                                                                                                        _stmt_stack[-1].append(value_572)
                                                                                                                        value_573 = _Cell(True)
                                                                                                                        _stmt_stack[-1].append(value_573)
                                                                                                                        value_574 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_572, value_573)
                                                                                                                        _stmt_stack[-1].append(value_574)
                                                                                                                        local_t2p_l372_e9c71ca793_574 = value_574
                                                                                                                        _roots.scopes[-1].append(local_t2p_l372_e9c71ca793_574)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_576 = local_t2p_l372_e9c71ca793_574
                                                                                                                        value_577 = _Cell(value_576)
                                                                                                                        _stmt_stack[-1].append(value_577)
                                                                                                                        value_578 = "defineProperty"
                                                                                                                        value_579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_578,))
                                                                                                                        _stmt_stack[-1].append(value_579)
                                                                                                                        value_580 = _Cell(value_579)
                                                                                                                        _stmt_stack[-1].append(value_580)
                                                                                                                        value_581 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_577, value_580)
                                                                                                                        _stmt_stack[-1].append(value_581)
                                                                                                                        local_t2p_l373_fd1ef3ff75_581 = value_581
                                                                                                                        _roots.scopes[-1].append(local_t2p_l373_fd1ef3ff75_581)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_583 = local_t2p_l372_e9c71ca793_574
                                                                                                                        value_584 = _Cell(value_583)
                                                                                                                        _stmt_stack[-1].append(value_584)
                                                                                                                        value_585 = local_t2p_l373_fd1ef3ff75_581
                                                                                                                        value_586 = _Cell(value_585)
                                                                                                                        _stmt_stack[-1].append(value_586)
                                                                                                                        value_587 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_584, value_586)
                                                                                                                        _stmt_stack[-1].append(value_587)
                                                                                                                        local_t2p_l374_9ec5c4477e_587 = value_587
                                                                                                                        _roots.scopes[-1].append(local_t2p_l374_9ec5c4477e_587)
                                                                                                                    value_589 = local_t2p_l374_9ec5c4477e_587
                                                                                                                    value_590 = _Cell(value_589)
                                                                                                                    _stmt_stack[-1].append(value_590)
                                                                                                                    value_591 = local_t2p_l372_e9c71ca793_574
                                                                                                                    value_592 = _Cell(value_591)
                                                                                                                    _stmt_stack[-1].append(value_592)
                                                                                                                    value_593 = local_t2p_l373_fd1ef3ff75_581
                                                                                                                    value_594 = _Cell(value_593)
                                                                                                                    _stmt_stack[-1].append(value_594)
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_595 = local_t2p_l356_bd67c8ae33_351.get()
                                                                                                                            _stmt_stack[-1].append(value_595)
                                                                                                                            value_596 = _Cell(value_595)
                                                                                                                            _stmt_stack[-1].append(value_596)
                                                                                                                            value_597 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_596)
                                                                                                                            _stmt_stack[-1].append(value_597)
                                                                                                                            value_598 = _Cell(value_597)
                                                                                                                            _stmt_stack[-1].append(value_598)
                                                                                                                            value_599 = local_t2p_l358_0a0b7adb78_391
                                                                                                                            value_600 = _Cell(value_599)
                                                                                                                            _stmt_stack[-1].append(value_600)
                                                                                                                            value_601 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_600)
                                                                                                                            _stmt_stack[-1].append(value_601)
                                                                                                                            value_602 = _Cell(value_601)
                                                                                                                            _stmt_stack[-1].append(value_602)
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_603 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                                                    _stmt_stack[-1].append(value_603)
                                                                                                                                    local_t2p_l375_d66d67585e_603 = value_603
                                                                                                                                    _roots.scopes[-1].append(local_t2p_l375_d66d67585e_603)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_605 = local_t2p_l375_d66d67585e_603
                                                                                                                                    value_606 = _Cell(value_605)
                                                                                                                                    _stmt_stack[-1].append(value_606)
                                                                                                                                    value_607 = _Cell("value")
                                                                                                                                    _stmt_stack[-1].append(value_607)
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_608 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                                                            _stmt_stack[-1].append(value_608)
                                                                                                                                            local_t2p_l376_fb16f85676_608 = value_608
                                                                                                                                            _roots.scopes[-1].append(local_t2p_l376_fb16f85676_608)
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_610 = local_t2p_l376_fb16f85676_608
                                                                                                                                            value_611 = _Cell(value_610)
                                                                                                                                            _stmt_stack[-1].append(value_611)
                                                                                                                                            value_612 = _Cell("_errors")
                                                                                                                                            _stmt_stack[-1].append(value_612)
                                                                                                                                            def value_613():
                                                                                                                                                nonlocal local_t2p_l335_a902c26e78_34, local_t2p_l337_e2a8cb9c5b_47
                                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                                    try:
                                                                                                                                                        value_614 = _Vector([], 0)
                                                                                                                                                        local_t2p_l377_3c3776ac74_614 = _roots.bind(_Cell(value_614))
                                                                                                                                                    finally:
                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                    value_616 = _roots.keep(local_t2p_l377_3c3776ac74_614)
                                                                                                                                                    value_617 = value_616
                                                                                                                                                return value_617
                                                                                                                                            value_618 = _roots.keep(value_613())
                                                                                                                                            value_619 = _Cell(value_618)
                                                                                                                                            _stmt_stack[-1].append(value_619)
                                                                                                                                            value_620 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_619)
                                                                                                                                            _stmt_stack[-1].append(value_620)
                                                                                                                                            value_621 = _Cell(value_620)
                                                                                                                                            _stmt_stack[-1].append(value_621)
                                                                                                                                            value_622 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_611, value_612, value_621)
                                                                                                                                        value_623 = local_t2p_l376_fb16f85676_608
                                                                                                                                        value_624 = value_623
                                                                                                                                    value_625 = _Cell(value_624)
                                                                                                                                    _stmt_stack[-1].append(value_625)
                                                                                                                                    value_626 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_606, value_607, value_625)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_627 = local_t2p_l375_d66d67585e_603
                                                                                                                                    value_628 = _Cell(value_627)
                                                                                                                                    _stmt_stack[-1].append(value_628)
                                                                                                                                    value_629 = _Cell("enumerable")
                                                                                                                                    _stmt_stack[-1].append(value_629)
                                                                                                                                    value_630 = True
                                                                                                                                    value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_630,))
                                                                                                                                    _stmt_stack[-1].append(value_631)
                                                                                                                                    value_632 = _Cell(value_631)
                                                                                                                                    _stmt_stack[-1].append(value_632)
                                                                                                                                    value_633 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_628, value_629, value_632)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_634 = local_t2p_l375_d66d67585e_603
                                                                                                                                    value_635 = _Cell(value_634)
                                                                                                                                    _stmt_stack[-1].append(value_635)
                                                                                                                                    value_636 = _Cell("writable")
                                                                                                                                    _stmt_stack[-1].append(value_636)
                                                                                                                                    value_637 = True
                                                                                                                                    value_638 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_637,))
                                                                                                                                    _stmt_stack[-1].append(value_638)
                                                                                                                                    value_639 = _Cell(value_638)
                                                                                                                                    _stmt_stack[-1].append(value_639)
                                                                                                                                    value_640 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_635, value_636, value_639)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_641 = local_t2p_l375_d66d67585e_603
                                                                                                                                    value_642 = _Cell(value_641)
                                                                                                                                    _stmt_stack[-1].append(value_642)
                                                                                                                                    value_643 = _Cell("configurable")
                                                                                                                                    _stmt_stack[-1].append(value_643)
                                                                                                                                    value_644 = True
                                                                                                                                    value_645 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_644,))
                                                                                                                                    _stmt_stack[-1].append(value_645)
                                                                                                                                    value_646 = _Cell(value_645)
                                                                                                                                    _stmt_stack[-1].append(value_646)
                                                                                                                                    value_647 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_642, value_643, value_646)
                                                                                                                                value_648 = local_t2p_l375_d66d67585e_603
                                                                                                                                value_649 = value_648
                                                                                                                            value_650 = _Cell(value_649)
                                                                                                                            _stmt_stack[-1].append(value_650)
                                                                                                                            value_651 = _roots.keep(_Vector([value_598, value_602, value_650], 3))
                                                                                                                            local_t2p_l378_4cbf8bf8ea_651 = _roots.bind(_Cell(value_651))
                                                                                                                        value_653 = _roots.keep(local_t2p_l378_4cbf8bf8ea_651)
                                                                                                                        value_654 = value_653
                                                                                                                    value_655 = _Cell(value_654)
                                                                                                                    _stmt_stack[-1].append(value_655)
                                                                                                                    value_656 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_590, value_592, value_594, value_655)
                                                                                                                    _stmt_stack[-1].append(value_656)
                                                                                                                    value_657 = value_656
                                                                                                        else:
                                                                                                            pass
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_658 = local_t2p_l360_0fb3d2e78f_399
                                                                                                        value_659 = _Cell(value_658)
                                                                                                        _stmt_stack[-1].append(value_659)
                                                                                                        value_660 = local_t2p_l356_bd67c8ae33_351.get()
                                                                                                        _stmt_stack[-1].append(value_660)
                                                                                                        value_661 = _Cell(value_660)
                                                                                                        _stmt_stack[-1].append(value_661)
                                                                                                        value_662 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_661)
                                                                                                        _stmt_stack[-1].append(value_662)
                                                                                                        value_663 = _Cell(value_662)
                                                                                                        _stmt_stack[-1].append(value_663)
                                                                                                        value_664 = local_t2p_l358_0a0b7adb78_391
                                                                                                        value_665 = _Cell(value_664)
                                                                                                        _stmt_stack[-1].append(value_665)
                                                                                                        value_666 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_665)
                                                                                                        _stmt_stack[-1].append(value_666)
                                                                                                        value_667 = _Cell(value_666)
                                                                                                        _stmt_stack[-1].append(value_667)
                                                                                                        value_668 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_663, value_667)
                                                                                                        _stmt_stack[-1].append(value_668)
                                                                                                        value_669 = _Cell(value_668)
                                                                                                        _stmt_stack[-1].append(value_669)
                                                                                                        value_670 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_659, value_669)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_671 = local_t2p_l359_4d42653e51_395
                                                                                                        value_672 = _Cell(value_671)
                                                                                                        _stmt_stack[-1].append(value_672)
                                                                                                        value_673 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_672)
                                                                                                        _stmt_stack[-1].append(value_673)
                                                                                                        value_674 = _Cell(value_673)
                                                                                                        _stmt_stack[-1].append(value_674)
                                                                                                        value_675 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_674)
                                                                                                        if value_675:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_676 = local_t2p_l360_0fb3d2e78f_399
                                                                                                                        value_677 = _Cell(value_676)
                                                                                                                        _stmt_stack[-1].append(value_677)
                                                                                                                        value_678 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_677)
                                                                                                                        _stmt_stack[-1].append(value_678)
                                                                                                                        value_679 = _Cell(value_678)
                                                                                                                        _stmt_stack[-1].append(value_679)
                                                                                                                        value_680 = _Cell("_errors")
                                                                                                                        _stmt_stack[-1].append(value_680)
                                                                                                                        value_681 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_679, value_680)
                                                                                                                        _stmt_stack[-1].append(value_681)
                                                                                                                        local_t2p_l379_bc5cb47596_681 = value_681
                                                                                                                        _roots.scopes[-1].append(local_t2p_l379_bc5cb47596_681)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_683 = local_t2p_l379_bc5cb47596_681
                                                                                                                        value_684 = _Cell(value_683)
                                                                                                                        _stmt_stack[-1].append(value_684)
                                                                                                                        value_685 = "push"
                                                                                                                        value_686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_685,))
                                                                                                                        _stmt_stack[-1].append(value_686)
                                                                                                                        value_687 = _Cell(value_686)
                                                                                                                        _stmt_stack[-1].append(value_687)
                                                                                                                        value_688 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_684, value_687)
                                                                                                                        _stmt_stack[-1].append(value_688)
                                                                                                                        local_t2p_l380_2a14d53fa9_688 = value_688
                                                                                                                        _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_688)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_690 = local_t2p_l379_bc5cb47596_681
                                                                                                                        value_691 = _Cell(value_690)
                                                                                                                        _stmt_stack[-1].append(value_691)
                                                                                                                        value_692 = local_t2p_l380_2a14d53fa9_688
                                                                                                                        value_693 = _Cell(value_692)
                                                                                                                        _stmt_stack[-1].append(value_693)
                                                                                                                        value_694 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_691, value_693)
                                                                                                                        _stmt_stack[-1].append(value_694)
                                                                                                                        local_t2p_l381_1f63369ed3_694 = value_694
                                                                                                                        _roots.scopes[-1].append(local_t2p_l381_1f63369ed3_694)
                                                                                                                    value_696 = local_t2p_l381_1f63369ed3_694
                                                                                                                    value_697 = _Cell(value_696)
                                                                                                                    _stmt_stack[-1].append(value_697)
                                                                                                                    value_698 = local_t2p_l379_bc5cb47596_681
                                                                                                                    value_699 = _Cell(value_698)
                                                                                                                    _stmt_stack[-1].append(value_699)
                                                                                                                    value_700 = local_t2p_l380_2a14d53fa9_688
                                                                                                                    value_701 = _Cell(value_700)
                                                                                                                    _stmt_stack[-1].append(value_701)
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_702 = local_t2p_l323_ed570822ba_0.get()
                                                                                                                            _stmt_stack[-1].append(value_702)
                                                                                                                            value_703 = _Cell(value_702)
                                                                                                                            _stmt_stack[-1].append(value_703)
                                                                                                                            value_704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                            _stmt_stack[-1].append(value_704)
                                                                                                                            value_705 = _Cell(value_704)
                                                                                                                            _stmt_stack[-1].append(value_705)
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                try:
                                                                                                                                    value_706 = local_t2p_l336_38fbb941ca_46.get()
                                                                                                                                    value_707 = _Cell(value_706)
                                                                                                                                    value_708 = _Vector([value_707], 1)
                                                                                                                                    local_t2p_l382_eec980ca0d_708 = _roots.bind(_Cell(value_708))
                                                                                                                                finally:
                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                            _stmt_heap.collect()
                                                                                                                                value_710 = _roots.keep(local_t2p_l382_eec980ca0d_708)
                                                                                                                                value_711 = value_710
                                                                                                                            value_712 = _Cell(value_711)
                                                                                                                            _stmt_stack[-1].append(value_712)
                                                                                                                            value_713 = _Cell("mapper")
                                                                                                                            _stmt_stack[-1].append(value_713)
                                                                                                                            value_714 = _Cell(True)
                                                                                                                            _stmt_stack[-1].append(value_714)
                                                                                                                            value_715 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_703, value_705, value_712, value_713, value_714)
                                                                                                                            _stmt_stack[-1].append(value_715)
                                                                                                                            value_716 = _Cell(value_715)
                                                                                                                            _stmt_stack[-1].append(value_716)
                                                                                                                            value_717 = _roots.keep(_Vector([value_716], 1))
                                                                                                                            local_t2p_l383_c3ad26a57c_717 = _roots.bind(_Cell(value_717))
                                                                                                                        value_719 = _roots.keep(local_t2p_l383_c3ad26a57c_717)
                                                                                                                        value_720 = value_719
                                                                                                                    value_721 = _Cell(value_720)
                                                                                                                    _stmt_stack[-1].append(value_721)
                                                                                                                    value_722 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_697, value_699, value_701, value_721)
                                                                                                                    _stmt_stack[-1].append(value_722)
                                                                                                                    value_723 = value_722
                                                                                                        else:
                                                                                                            pass
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_724 = local_t2p_l360_0fb3d2e78f_399
                                                                                                                    value_725 = _Cell(value_724)
                                                                                                                    _stmt_stack[-1].append(value_725)
                                                                                                                    value_726 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_725)
                                                                                                                    _stmt_stack[-1].append(value_726)
                                                                                                                    local_t2p_l384_0b8bfe78f7_726 = value_726
                                                                                                                    _roots.scopes[-1].append(local_t2p_l384_0b8bfe78f7_726)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_728 = local_t2p_l356_bd67c8ae33_351.get()
                                                                                                                    _stmt_stack[-1].append(value_728)
                                                                                                                    value_729 = _Cell(value_728)
                                                                                                                    _stmt_stack[-1].append(value_729)
                                                                                                                    value_730 = local_t2p_l384_0b8bfe78f7_726
                                                                                                                    value_731 = _Cell(value_730)
                                                                                                                    _stmt_stack[-1].append(value_731)
                                                                                                                    value_732 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_729, value_731)
                                                                                                                value_733 = local_t2p_l384_0b8bfe78f7_726
                                                                                                                value_734 = value_733
                                                                                                            value_735 = _roots.keep(value_734)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_736 = local_t2p_l357_942e417ea2_355.get()
                                                                                                                _stmt_stack[-1].append(value_736)
                                                                                                                value_737 = _Cell(value_736)
                                                                                                                _stmt_stack[-1].append(value_737)
                                                                                                                value_738 = _Cell("i")
                                                                                                                _stmt_stack[-1].append(value_738)
                                                                                                                value_739 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_737, value_738)
                                                                                                                _stmt_stack[-1].append(value_739)
                                                                                                                value_740 = _Cell(value_739)
                                                                                                                _stmt_stack[-1].append(value_740)
                                                                                                                value_741 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_740)
                                                                                                                _stmt_stack[-1].append(value_741)
                                                                                                                local_t2p_l385_56d5c46ce1_741 = value_741
                                                                                                                _roots.scopes[-1].append(local_t2p_l385_56d5c46ce1_741)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_743 = local_t2p_l385_56d5c46ce1_741
                                                                                                                value_744 = _Cell(value_743)
                                                                                                                _stmt_stack[-1].append(value_744)
                                                                                                                value_745 = _Cell(1.0)
                                                                                                                _stmt_stack[-1].append(value_745)
                                                                                                                value_746 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_744, value_745)
                                                                                                                _stmt_stack[-1].append(value_746)
                                                                                                                local_t2p_l386_24bcf44e94_746 = value_746
                                                                                                                _roots.scopes[-1].append(local_t2p_l386_24bcf44e94_746)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_748 = local_t2p_l357_942e417ea2_355.get()
                                                                                                                _stmt_stack[-1].append(value_748)
                                                                                                                value_749 = _Cell(value_748)
                                                                                                                _stmt_stack[-1].append(value_749)
                                                                                                                value_750 = local_t2p_l386_24bcf44e94_746
                                                                                                                value_751 = _Cell(value_750)
                                                                                                                _stmt_stack[-1].append(value_751)
                                                                                                                value_752 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_749, value_751)
                                                                                                            value_753 = local_t2p_l385_56d5c46ce1_741
                                                                                                            value_754 = value_753
                                                                                            value_388()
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
                                                            else:
                                                                pass
                                            value_41()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_755():
                                                nonlocal local_t2p_l335_a902c26e78_34
                                                _stmt_stack.append([])
                                                try:
                                                    value_756 = local_t2p_l334_b526001ead_29.get()
                                                    _stmt_stack[-1].append(value_756)
                                                    value_757 = _Cell(value_756)
                                                    _stmt_stack[-1].append(value_757)
                                                    value_758 = local_t2p_l335_a902c26e78_34
                                                    value_759 = value_758 + 1.0
                                                    value_760 = _Cell(value_759)
                                                    _stmt_stack[-1].append(value_760)
                                                    value_761 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_757, value_760)
                                                    local_t2p_l335_a902c26e78_34 = value_761
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_755()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_37:
                                if value_37.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l387_4172b1a838_761 = _roots.bind(_Cell(value_37.value))
                                        with _roots.heap.statement_context:
                                            value_763 = None
                                            try:
                                                try:
                                                    def value_765():
                                                        nonlocal local_t2p_l335_a902c26e78_34
                                                        with _roots.heap.statement_context:
                                                            value_766 = local_t2p_l334_b526001ead_29.get()
                                                            _stmt_stack[-1].append(value_766)
                                                            value_767 = _Cell(value_766)
                                                            _stmt_stack[-1].append(value_767)
                                                            value_768 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_767)
                                                    value_765()
                                                except _Thrown as value_764:
                                                    if value_764.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l388_6f31287587_768 = _roots.bind(_Cell(value_764.value))
                                                    else:
                                                        raise
                                            except BaseException as value_764:
                                                value_763 = value_764
                                            if not isinstance(value_763, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_763):
                                                        pass
                                                except BaseException as value_764:
                                                    value_763 = value_764
                                            if value_763 is not None:
                                                raise value_763
                                        _stmt_stack.append([])
                                        try:
                                            value_770 = local_t2p_l387_4172b1a838_761.get()
                                            _stmt_stack[-1].append(value_770)
                                            raise _Thrown("_exception_e18b50ad06c684", value_770, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_37:
                            value_36 = value_37
                        if not isinstance(value_36, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_36):
                                    _stmt_stack.append([])
                                    try:
                                        value_771 = local_t2p_l334_b526001ead_29.get()
                                        _stmt_stack[-1].append(value_771)
                                        value_772 = _Cell(value_771)
                                        _stmt_stack[-1].append(value_772)
                                        value_773 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_772)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_37:
                                value_36 = value_37
                        if value_36 is not None:
                            raise value_36
            _stmt_stack.append([])
            try:
                value_774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_774)
                raise _Return(value_774)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4(state, local_t2p_l400_502dc902b0_0, local_t2p_l401_708029a851_1, local_t2p_l402_f15f260e94_2, local_t2p_l403_6b35d8057f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4, unit_c5fed1039dd5, unit_c646e13438bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_2 as unit_c646e13438bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4 = True
    with state._heap.frame(state, (local_t2p_l400_502dc902b0_0, local_t2p_l401_708029a851_1, local_t2p_l402_f15f260e94_2, local_t2p_l403_6b35d8057f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l403_6b35d8057f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l400_502dc902b0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l401_708029a851_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l403_6b35d8057f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c646e13438bd.fn____npm_cache_packages_e149b34141797f1bdf_07304b708b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69 = True
    with state._heap.frame(state, (local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l508_c00033ee7a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "object"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    value_20 = local_t2p_l508_c00033ee7a_3.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell("key")
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                else:
                    value_24 = local_t2p_l508_c00033ee7a_3.get()
                    _stmt_stack[-1].append(value_24)
                    value_19 = value_24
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b = False
def fn____npm_cache_packages_e149b34141797f1bdf_575352279b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_575352279b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b:
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6d1b329ded.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335 = False
def fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335, unit_12834f974dd7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_6 as unit_12834f974dd7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335 = True
    with state._heap.frame(state, (local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l535_ce7ac7303c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l537_b6bbef3564_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l534_4bfc2a95c8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l537_b6bbef3564_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l537_b6bbef3564_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450(state, local_t2p_l538_5b7157ca52_0, local_t2p_l539_8d81df9e6d_1, local_t2p_l540_bee0969299_2, local_t2p_l541_21c83f85b0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450, unit_3ba0cc875d5f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450 = True
    with state._heap.frame(state, (local_t2p_l538_5b7157ca52_0, local_t2p_l539_8d81df9e6d_1, local_t2p_l540_bee0969299_2, local_t2p_l541_21c83f85b0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l539_8d81df9e6d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l541_21c83f85b0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l538_5b7157ca52_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l541_21c83f85b0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l541_21c83f85b0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_073be4117d(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:6505")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("treeifyError")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function treeifyError(error, mapper = (issue) => issue.message) {\n    const result = { errors: [] };\n    const processError = (error, path = []) => {\n        var _a;\n        for (const issue of error.issues) {\n            if (issue.code === \"invalid_union\" && issue.errors.length) {\n                // regular union error\n                issue.errors.map((issues) => processError({ issues }, [...path, ...issue.path]));\n            }\n            else if (issue.code === \"invalid_key\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else if (issue.code === \"invalid_element\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else {\n                const fullpath = [...path, ...issue.path];\n                if (fullpath.length === 0) {\n                    result.errors.push(mapper(issue));\n                    continue;\n                }\n                let curr = result;\n                let i = 0;\n                while (i < fullpath.length) {\n                    const el = fullpath[i];\n                    const terminal = i === fullpath.length - 1;\n                    if (typeof el === \"string\") {\n                        curr.properties ?? (curr.properties = {});\n                        // el may collide with an inherited property name (\"__proto__\",\n                        // \"constructor\", ...); ??= reads the prototype so the node is never\n                        // created and curr.errors.push throws. Guard with hasOwnProperty and\n                        // create the node with defineProperty so \"__proto__\" becomes a real\n                        // own key rather than invoking the prototype setter.\n                        if (!Object.prototype.hasOwnProperty.call(curr.properties, el)) {\n                            Object.defineProperty(curr.properties, el, {\n                                value: { errors: [] },\n                                enumerable: true,\n                                writable: true,\n                                configurable: true,\n                            });\n                        }\n                        curr = curr.properties[el];\n                    }\n                    else {\n                        curr.items ?? (curr.items = []);\n                        (_a = curr.items)[el] ?? (_a[el] = { errors: [] });\n                        curr = curr.items[el];\n                    }\n                    if (terminal) {\n                        curr.errors.push(mapper(issue));\n                    }\n                    i++;\n                }\n            }\n        }\n    };\n    processError(error);\n    return result;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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
