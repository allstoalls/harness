# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75 = True
    with state._heap.frame(state, (local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = _Cell("Object")
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(True)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                                _stmt_stack[-1].append(value_7)
                                local_t2p_l97_710aa6b62f_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_7)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l97_710aa6b62f_7
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = "entries"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l98_fb80d8a83a_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l97_710aa6b62f_7
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l98_fb80d8a83a_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l99_92f082e013_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l99_92f082e013_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l99_92f082e013_20
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l97_710aa6b62f_7
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l98_fb80d8a83a_14
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l96_15cb31a92e_3.get()
                                    value_29 = _Cell(value_28)
                                    value_30 = _Vector([value_29], 1)
                                    local_t2p_l100_b145b592de_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l100_b145b592de_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l101_11840e347f_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l101_11840e347f_38.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(0.0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_41, value_42)
                        local_t2p_l102_cfdbf1cea5_43 = value_43
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_47 = local_t2p_l102_cfdbf1cea5_43
                                            value_48 = value_47 >= 0.0
                                            value_49 = value_48
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_49:
                                            break
                                        try:
                                            def value_50():
                                                nonlocal local_t2p_l102_cfdbf1cea5_43
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l101_11840e347f_38.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = local_t2p_l102_cfdbf1cea5_43
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_52, value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _Cell(value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        local_t2p_l103_c6600a5705_57 = _roots.bind(_Cell(value_57))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l104_7e36effbcb_58 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_60 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_62 = local_t2p_l103_c6600a5705_57.get()
                                                                            _stmt_stack[-1].append(value_62)
                                                                            value_63 = _Cell(value_62)
                                                                            _stmt_stack[-1].append(value_63)
                                                                            value_64 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_64)
                                                                            value_65 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_63, value_64)
                                                                            _stmt_stack[-1].append(value_65)
                                                                            value_66 = _Cell(value_65)
                                                                            _stmt_stack[-1].append(value_66)
                                                                            value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_66)
                                                                            local_t2p_l104_7e36effbcb_58.value = value_67
                                                                    except _Thrown as value_61:
                                                                        if value_61.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l105_94afa48e74_67 = _roots.bind(_Cell(value_61.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_69 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_71():
                                                                                                nonlocal local_t2p_l102_cfdbf1cea5_43
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_72 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_74 = local_t2p_l103_c6600a5705_57.get()
                                                                                                                _stmt_stack[-1].append(value_74)
                                                                                                                value_75 = _Cell(value_74)
                                                                                                                _stmt_stack[-1].append(value_75)
                                                                                                                value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_75)
                                                                                                        except _Thrown as value_73:
                                                                                                            if value_73.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l106_ce297db04e_76 = _roots.bind(_Cell(value_73.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_73:
                                                                                                        value_72 = value_73
                                                                                                    if not isinstance(value_72, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_72):
                                                                                                                pass
                                                                                                        except BaseException as value_73:
                                                                                                            value_72 = value_73
                                                                                                    if value_72 is not None:
                                                                                                        raise value_72
                                                                                            value_71()
                                                                                        except _Thrown as value_70:
                                                                                            if value_70.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l107_4e12ac27c8_77 = _roots.bind(_Cell(value_70.value))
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
                                                                                with _roots.heap.statement_context:
                                                                                    value_79 = local_t2p_l105_94afa48e74_67.get()
                                                                                    _stmt_stack[-1].append(value_79)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_79, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_61:
                                                                    value_60 = value_61
                                                                if not isinstance(value_60, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_60):
                                                                            pass
                                                                    except BaseException as value_61:
                                                                        value_60 = value_61
                                                                if value_60 is not None:
                                                                    raise value_60
                                                            value_80 = local_t2p_l104_7e36effbcb_58.get()
                                                            value_81 = _roots.keep(value_80)
                                                        local_t2p_l108_d9cd7b3475_81 = value_81
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l109_9cb708f1bd_82 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_84 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_86 = local_t2p_l103_c6600a5705_57.get()
                                                                            _stmt_stack[-1].append(value_86)
                                                                            value_87 = _Cell(value_86)
                                                                            _stmt_stack[-1].append(value_87)
                                                                            value_88 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_88)
                                                                            value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_87, value_88)
                                                                            _stmt_stack[-1].append(value_89)
                                                                            local_t2p_l109_9cb708f1bd_82.value = value_89
                                                                    except _Thrown as value_85:
                                                                        if value_85.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l110_ea352cdc7a_89 = _roots.bind(_Cell(value_85.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_91 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_93():
                                                                                                nonlocal local_t2p_l102_cfdbf1cea5_43, local_t2p_l108_d9cd7b3475_81
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_94 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_96 = local_t2p_l103_c6600a5705_57.get()
                                                                                                                _stmt_stack[-1].append(value_96)
                                                                                                                value_97 = _Cell(value_96)
                                                                                                                _stmt_stack[-1].append(value_97)
                                                                                                                value_98 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_97)
                                                                                                        except _Thrown as value_95:
                                                                                                            if value_95.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l111_90fcc95819_98 = _roots.bind(_Cell(value_95.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_95:
                                                                                                        value_94 = value_95
                                                                                                    if not isinstance(value_94, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_94):
                                                                                                                pass
                                                                                                        except BaseException as value_95:
                                                                                                            value_94 = value_95
                                                                                                    if value_94 is not None:
                                                                                                        raise value_94
                                                                                            value_93()
                                                                                        except _Thrown as value_92:
                                                                                            if value_92.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l112_d2555c70f0_99 = _roots.bind(_Cell(value_92.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_92:
                                                                                        value_91 = value_92
                                                                                    if not isinstance(value_91, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_91):
                                                                                                pass
                                                                                        except BaseException as value_92:
                                                                                            value_91 = value_92
                                                                                    if value_91 is not None:
                                                                                        raise value_91
                                                                                with _roots.heap.statement_context:
                                                                                    value_101 = local_t2p_l110_ea352cdc7a_89.get()
                                                                                    _stmt_stack[-1].append(value_101)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_101, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_85:
                                                                    value_84 = value_85
                                                                if not isinstance(value_84, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_84):
                                                                            pass
                                                                    except BaseException as value_85:
                                                                        value_84 = value_85
                                                                if value_84 is not None:
                                                                    raise value_84
                                                            value_102 = local_t2p_l109_9cb708f1bd_82.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = value_102
                                                        local_t2p_l113_2af19f2002_103 = value_103
                                                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_103)
                                                    with _roots.heap.statement_context:
                                                        value_105 = local_t2p_l103_c6600a5705_57.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_106, value_107)
                                                    with _roots.heap.statement_context:
                                                        value_109 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell("isNullable")
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell("isNullable")
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_110, value_111, value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_117 = local_t2p_l113_2af19f2002_103
                                                                value_118 = _Cell(value_117)
                                                                value_119 = _Vector([value_118], 1)
                                                                local_t2p_l114_c1b047f1d0_119 = _roots.bind(_Cell(value_119))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_121 = _roots.keep(local_t2p_l114_c1b047f1d0_119)
                                                            value_122 = value_121
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _Cell("isNullable")
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = _Cell(True)
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_114, value_116, value_123, value_124, value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_127)
                                                        if value_128:
                                                            with _roots.heap.statement_context:
                                                                value_129 = local_t2p_l95_83189293b8_2.get()
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = local_t2p_l108_d9cd7b3475_81
                                                                value_132 = value_131
                                                                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = _Cell(value_133)
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = _Cell(True)
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDeleteKeyMode_350814____3123093f2e(state, value_130, value_134, value_135)
                                                                value_137 = value_136
                                                                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_137,))
                                                                _stmt_stack[-1].append(value_138)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_139 = local_t2p_l95_83189293b8_2.get()
                                                                        local_t2p_l115_7d3eede67d_139 = value_139
                                                                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_139)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    try:
                                                                        value_141 = local_t2p_l108_d9cd7b3475_81
                                                                        value_142 = value_141
                                                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                                                                        local_t2p_l116_1b5eaeac14_143 = value_143
                                                                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_143)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_145 = local_t2p_l113_2af19f2002_103
                                                                            local_t2p_l117_eddef7ff3e_145 = value_145
                                                                            _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_145)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_147 = local_t2p_l115_7d3eede67d_139
                                                                            value_148 = _Cell(value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = local_t2p_l116_1b5eaeac14_143
                                                                            value_150 = _Cell(value_149)
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = local_t2p_l117_eddef7ff3e_145
                                                                            value_152 = _Cell(value_151)
                                                                            _stmt_stack[-1].append(value_152)
                                                                            value_153 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_148, value_150, value_152, value_153)
                                                                        value_155 = local_t2p_l117_eddef7ff3e_145
                                                                        value_156 = value_155
                                                                    value_157 = _roots.keep(value_156)
                                            value_50()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_158():
                                                nonlocal local_t2p_l102_cfdbf1cea5_43
                                                _stmt_stack.append([])
                                                try:
                                                    value_159 = local_t2p_l101_11840e347f_38.get()
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = _Cell(value_159)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = local_t2p_l102_cfdbf1cea5_43
                                                    value_162 = value_161 + 1.0
                                                    value_163 = _Cell(value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_160, value_163)
                                                    local_t2p_l102_cfdbf1cea5_43 = value_164
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_158()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_46:
                                if value_46.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l118_0f6ac37989_164 = _roots.bind(_Cell(value_46.value))
                                        with _roots.heap.statement_context:
                                            value_166 = None
                                            try:
                                                try:
                                                    def value_168():
                                                        nonlocal local_t2p_l102_cfdbf1cea5_43
                                                        with _roots.heap.statement_context:
                                                            value_169 = local_t2p_l101_11840e347f_38.get()
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = _Cell(value_169)
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_170)
                                                    value_168()
                                                except _Thrown as value_167:
                                                    if value_167.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l119_ee62bc8e3f_171 = _roots.bind(_Cell(value_167.value))
                                                    else:
                                                        raise
                                            except BaseException as value_167:
                                                value_166 = value_167
                                            if not isinstance(value_166, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_166):
                                                        pass
                                                except BaseException as value_167:
                                                    value_166 = value_167
                                            if value_166 is not None:
                                                raise value_166
                                        _stmt_stack.append([])
                                        try:
                                            value_173 = local_t2p_l118_0f6ac37989_164.get()
                                            _stmt_stack[-1].append(value_173)
                                            raise _Thrown("_exception_e18b50ad06c684", value_173, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_46:
                            value_45 = value_46
                        if not isinstance(value_45, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_45):
                                    _stmt_stack.append([])
                                    try:
                                        value_174 = local_t2p_l101_11840e347f_38.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_175)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_46:
                                value_45 = value_46
                        if value_45 is not None:
                            raise value_45
            _stmt_stack.append([])
            try:
                value_177 = local_t2p_l95_83189293b8_2.get()
                _stmt_stack[-1].append(value_177)
                raise _Return(value_177)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_178)
                raise _Return(value_178)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5 = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l121_e79894b9e9_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l122_6062ad4e09_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l122_6062ad4e09_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b = True
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l144_afba9a0f90_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l145_0cd52f4c23_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18, unit_c5fed1039dd5, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18 = True
    with state._heap.frame(state, (local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l164_eedf7b2887_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l165_e9f40e69ab_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l166_17780fbaaa_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e, unit_a28d0c353178, unit_c5fed1039dd5, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e = True
    with state._heap.frame(state, (local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l282_eccd916f33_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l283_a60f7df81f_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l284_dfa7d30a39_8 = value_8
                _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l284_dfa7d30a39_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("@t2:async:3827:3841:parameterInput")
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l283_a60f7df81f_2.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_13, value_14, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l284_dfa7d30a39_8
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("diff_3827")
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("diff")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, value_23, value_24, value_25)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l284_dfa7d30a39_8
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l281_864fd093f5_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            def value_31(capture0):
                                def invoke(argument1):
                                    return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18(state, capture0, _Cell(argument1))
                                def clone():
                                    value_32 = capture0.get()
                                    value_33 = _Cell(value_32)
                                    return value_31(value_33)
                                return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18), (state, capture0,))
                            value_34 = _roots.keep(value_31(value_30))
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_28, value_35)
                            _stmt_stack[-1].append(value_36)
                            raise _Return(value_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l285_2425caa580_36 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l284_dfa7d30a39_8
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l285_2425caa580_36.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_39, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l284_dfa7d30a39_8
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    raise _Return(value_45)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9b3aff06d4 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_9b3aff06d4(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_9b3aff06d4"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9b3aff06d4, unit_4510969f2f81, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9b3aff06d4:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9b3aff06d4 = True
    with state._heap.frame(state, (local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l455_0676711305_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l455_0676711305_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("create_4576")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l455_0676711305_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l454_5c168e2a85_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_5834146f39(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_5834146f39, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_5834146f39), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52(state, local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bce5850a52 = True
    with state._heap.frame(state, (local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l464_06b95a23fa_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("force_4592")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l464_06b95a23fa_1.get()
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
                value_11 = local_t2p_l464_06b95a23fa_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l463_04970c883d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3ce39af187 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3ce39af187(state, local_t2p_l841_64d3f155f0_0, local_t2p_l842_6642327029_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3ce39af187"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3ce39af187, unit_a28d0c353178, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3ce39af187:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3ce39af187 = True
    with state._heap.frame(state, (local_t2p_l841_64d3f155f0_0, local_t2p_l842_6642327029_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l842_6642327029_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l841_64d3f155f0_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_cbb78d729c(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_cbb78d729c, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_cbb78d729c), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_4, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5(state, local_t2p_l855_9448e4b991_0, local_t2p_l856_5b0935ece8_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5ba3d3f1c5 = True
    with state._heap.frame(state, (local_t2p_l855_9448e4b991_0, local_t2p_l856_5b0935ece8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l856_5b0935ece8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("error_9732")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("error")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l856_5b0935ece8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l855_9448e4b991_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
