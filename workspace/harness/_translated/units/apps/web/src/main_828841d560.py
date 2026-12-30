# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683 = False
def fn_apps_web_src_main_ts_t2p_top_646____18efeda683(state) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_top_646____18efeda683"
    global _linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_6848f9fdaa5d, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_1 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_3 = _Cell("el")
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
                                value_7 = _Cell("entry")
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(False)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l2_2f5406a576_9 = _roots.bind(_Cell(value_9))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l1_135d58562b_5
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_13 = _Cell("document")
                                        _stmt_stack[-1].append(value_13)
                                        value_14 = _Cell(True)
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                                        _stmt_stack[-1].append(value_15)
                                        local_t2p_l3_4724bf89c3_15 = value_15
                                        _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_15)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_17 = local_t2p_l3_4724bf89c3_15
                                        value_18 = _Cell(value_17)
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = "getElementById"
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l4_683efe3e44_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l4_683efe3e44_22)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = local_t2p_l3_4724bf89c3_15
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = local_t2p_l4_683efe3e44_22
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                                        _stmt_stack[-1].append(value_28)
                                        local_t2p_l5_b0cb50bf84_28 = value_28
                                        _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_28)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_30 = local_t2p_l5_b0cb50bf84_28
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l3_4724bf89c3_15
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l4_683efe3e44_22
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_36 = "root"
                                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                            value_38 = _Cell(value_37)
                                            value_39 = _Vector([value_38], 1)
                                            local_t2p_l6_67104717c4_39 = _roots.bind(_Cell(value_39))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_41 = _roots.keep(local_t2p_l6_67104717c4_39)
                                        value_42 = value_41
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = value_44
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_46)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l1_135d58562b_5
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_51, value_53)
                                value_55 = value_54
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                                if value_58:
                                    _stmt_stack.append([])
                                    try:
                                        value_59 = _Cell("Error")
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(True)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_59, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        def value_63():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_64 = "web app: missing #root"
                                                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                    value_66 = _Cell(value_65)
                                                    value_67 = _Vector([value_66], 1)
                                                    local_t2p_l7_cf2c831fd4_67 = _roots.bind(_Cell(value_67))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_69 = _roots.keep(local_t2p_l7_cf2c831fd4_67)
                                                value_70 = value_69
                                            return value_70
                                        value_71 = _roots.keep(value_63())
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_62, value_72)
                                        _stmt_stack[-1].append(value_73)
                                        raise _Thrown("_exception_e18b50ad06c684", value_73, True)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_74 = local_t2p_l2_2f5406a576_9.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell("AppWebEntry")
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("AppWebEntry")
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_77, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_82 = local_t2p_l1_135d58562b_5
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _roots.keep(_Vector([value_85], 1))
                                        local_t2p_l8_73d7c64049_86 = _roots.bind(_Cell(value_86))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_88 = _roots.keep(local_t2p_l8_73d7c64049_86)
                                    value_89 = value_88
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_81, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_92)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_94 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell("desktop")
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_95, value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("undefined")
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(True)
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_99, value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_98, value_102)
                                value_104 = not (value_103)
                                value_105 = value_104
                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_107)
                                if value_108:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_109 = _Cell("gate")
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = _Cell(False)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_109, value_110)
                                            _stmt_stack[-1].append(value_111)
                                            local_t2p_l9_48b1474cb7_111 = _roots.bind(_Cell(value_111))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_113 = local_t2p_l9_48b1474cb7_111.get()
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell("globalThis")
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(True)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_115, value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _Cell("__DSH_BOOT_READY__")
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = _Cell(value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_121)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_123 = local_t2p_l9_48b1474cb7_111.get()
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _Cell(value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell("undefined")
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = _Cell(True)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_127, value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = _Cell(value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_126, value_130)
                                            value_132 = value_131
                                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell(value_133)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                                            if value_135:
                                                def value_136():
                                                    with _roots.heap.statement_context:
                                                        value_137 = _Cell("Error")
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(True)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_137, value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_141 = "desktop web: boot readiness is missing"
                                                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                                                value_143 = _Cell(value_142)
                                                                value_144 = _Vector([value_143], 1)
                                                                local_t2p_l10_bfb1783f2d_144 = _roots.bind(_Cell(value_144))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_146 = _roots.keep(local_t2p_l10_bfb1783f2d_144)
                                                            value_147 = value_146
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_140, value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_149, True)
                                                value_136()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            def value_150():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_151 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983.get()
                                                                                _stmt_stack[-1].append(value_151)
                                                                                value_152 = _Cell(value_151)
                                                                                _stmt_stack[-1].append(value_152)
                                                                                value_153 = _Cell("desktop")
                                                                                _stmt_stack[-1].append(value_153)
                                                                                value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_152, value_153)
                                                                                _stmt_stack[-1].append(value_154)
                                                                                local_t2p_l11_3de17e38ad_154 = value_154
                                                                                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_154)
                                                                            with _roots.heap.statement_context:
                                                                                value_156 = local_t2p_l11_3de17e38ad_154
                                                                                value_157 = _Cell(value_156)
                                                                                _stmt_stack[-1].append(value_157)
                                                                                value_158 = "ready"
                                                                                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                                                                _stmt_stack[-1].append(value_159)
                                                                                value_160 = _Cell(value_159)
                                                                                _stmt_stack[-1].append(value_160)
                                                                                value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                                                                                _stmt_stack[-1].append(value_161)
                                                                                local_t2p_l12_ce5cecb714_161 = value_161
                                                                                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_161)
                                                                            with _roots.heap.statement_context:
                                                                                value_163 = local_t2p_l11_3de17e38ad_154
                                                                                value_164 = _Cell(value_163)
                                                                                _stmt_stack[-1].append(value_164)
                                                                                value_165 = local_t2p_l12_ce5cecb714_161
                                                                                value_166 = _Cell(value_165)
                                                                                _stmt_stack[-1].append(value_166)
                                                                                value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                                                                                _stmt_stack[-1].append(value_167)
                                                                                local_t2p_l13_7c5e0b83ce_167 = value_167
                                                                                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_167)
                                                                            value_169 = local_t2p_l13_7c5e0b83ce_167
                                                                            value_170 = _Cell(value_169)
                                                                            _stmt_stack[-1].append(value_170)
                                                                            value_171 = local_t2p_l11_3de17e38ad_154
                                                                            value_172 = _Cell(value_171)
                                                                            _stmt_stack[-1].append(value_172)
                                                                            value_173 = local_t2p_l12_ce5cecb714_161
                                                                            value_174 = _Cell(value_173)
                                                                            _stmt_stack[-1].append(value_174)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_175 = _Vector([], 0)
                                                                                    local_t2p_l14_1e0578a88a_175 = _roots.bind(_Cell(value_175))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_177 = _roots.keep(local_t2p_l14_1e0578a88a_175)
                                                                                value_178 = value_177
                                                                            value_179 = _Cell(value_178)
                                                                            _stmt_stack[-1].append(value_179)
                                                                            value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_179)
                                                                            _stmt_stack[-1].append(value_180)
                                                                            value_181 = value_180
                                                                        local_t2p_l15_c11a0aeb31_181 = value_181
                                                                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_181)
                                                                    with _roots.heap.statement_context:
                                                                        value_183 = local_t2p_l15_c11a0aeb31_181
                                                                        value_184 = _Cell(value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = "then"
                                                                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = _Cell(value_186)
                                                                        _stmt_stack[-1].append(value_187)
                                                                        value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_184, value_187)
                                                                        _stmt_stack[-1].append(value_188)
                                                                        local_t2p_l16_0ee134e0ea_188 = value_188
                                                                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_188)
                                                                    with _roots.heap.statement_context:
                                                                        value_190 = local_t2p_l15_c11a0aeb31_181
                                                                        value_191 = _Cell(value_190)
                                                                        _stmt_stack[-1].append(value_191)
                                                                        value_192 = local_t2p_l16_0ee134e0ea_188
                                                                        value_193 = _Cell(value_192)
                                                                        _stmt_stack[-1].append(value_193)
                                                                        value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_191, value_193)
                                                                        _stmt_stack[-1].append(value_194)
                                                                        local_t2p_l17_abcbcd630c_194 = value_194
                                                                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_194)
                                                                    value_196 = local_t2p_l17_abcbcd630c_194
                                                                    value_197 = _Cell(value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = local_t2p_l15_c11a0aeb31_181
                                                                    value_199 = _Cell(value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = local_t2p_l16_0ee134e0ea_188
                                                                    value_201 = _Cell(value_200)
                                                                    _stmt_stack[-1].append(value_201)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_202 = _Cell("")
                                                                            _stmt_stack[-1].append(value_202)
                                                                            value_203 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_203)
                                                                            value_204 = local_t2p_l9_48b1474cb7_111.get()
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = _Cell(value_204)
                                                                            _stmt_stack[-1].append(value_205)
                                                                            def value_206(capture0):
                                                                                def invoke(argument1, argument2):
                                                                                    return fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c(state, capture0, _Cell(argument1), _Cell(argument2))
                                                                                def clone():
                                                                                    value_207 = capture0.get()
                                                                                    value_208 = _Cell(value_207)
                                                                                    return value_206(value_208)
                                                                                return _Function(fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c), (state, capture0,))
                                                                            value_209 = _roots.keep(value_206(value_205))
                                                                            value_210 = _Cell(value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_202, value_203, value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell(value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = _roots.keep(_Vector([value_212], 1))
                                                                            local_t2p_l18_8601e4b9fd_213 = _roots.bind(_Cell(value_213))
                                                                        value_215 = _roots.keep(local_t2p_l18_8601e4b9fd_213)
                                                                        value_216 = value_215
                                                                    value_217 = _Cell(value_216)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_197, value_199, value_201, value_217)
                                                                    _stmt_stack[-1].append(value_218)
                                                                    value_219 = value_218
                                                                local_t2p_l19_4c1a73dcb3_219 = value_219
                                                                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_219)
                                                            with _roots.heap.statement_context:
                                                                value_221 = local_t2p_l19_4c1a73dcb3_219
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = "catch"
                                                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                                                _stmt_stack[-1].append(value_224)
                                                                value_225 = _Cell(value_224)
                                                                _stmt_stack[-1].append(value_225)
                                                                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_222, value_225)
                                                                _stmt_stack[-1].append(value_226)
                                                                local_t2p_l20_414de710bd_226 = value_226
                                                                _roots.scopes[-1].append(local_t2p_l20_414de710bd_226)
                                                            with _roots.heap.statement_context:
                                                                value_228 = local_t2p_l19_4c1a73dcb3_219
                                                                value_229 = _Cell(value_228)
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = local_t2p_l20_414de710bd_226
                                                                value_231 = _Cell(value_230)
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_229, value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                local_t2p_l21_5df930dc86_232 = value_232
                                                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_232)
                                                            value_234 = local_t2p_l21_5df930dc86_232
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = local_t2p_l19_4c1a73dcb3_219
                                                            value_237 = _Cell(value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = local_t2p_l20_414de710bd_226
                                                            value_239 = _Cell(value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_240 = _Cell("")
                                                                    _stmt_stack[-1].append(value_240)
                                                                    value_241 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_241)
                                                                    value_242 = _Cell("")
                                                                    _stmt_stack[-1].append(value_242)
                                                                    value_243 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_243)
                                                                    value_244 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_244)
                                                                    value_245 = local_t2p_l9_48b1474cb7_111.get()
                                                                    _stmt_stack[-1].append(value_245)
                                                                    value_246 = _Cell(value_245)
                                                                    _stmt_stack[-1].append(value_246)
                                                                    def value_247(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_248 = capture0.get()
                                                                            value_249 = _Cell(value_248)
                                                                            return value_247(value_249)
                                                                        return _Function(fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb), (state, capture0,))
                                                                    value_250 = _roots.keep(value_247(value_246))
                                                                    value_251 = _Cell(value_250)
                                                                    _stmt_stack[-1].append(value_251)
                                                                    value_252 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_240, value_241, value_242, value_243, value_244, value_251)
                                                                    _stmt_stack[-1].append(value_252)
                                                                    value_253 = _Cell(value_252)
                                                                    _stmt_stack[-1].append(value_253)
                                                                    value_254 = _roots.keep(_Vector([value_253], 1))
                                                                    local_t2p_l22_ac72df1520_254 = _roots.bind(_Cell(value_254))
                                                                value_256 = _roots.keep(local_t2p_l22_ac72df1520_254)
                                                                value_257 = value_256
                                                            value_258 = _Cell(value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_235, value_237, value_239, value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = value_259
                                                    value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = value_261
                                                return value_262
                                            value_263 = _roots.keep(value_150())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_264():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_265 = local_t2p_l2_2f5406a576_9.get()
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = _Cell(value_265)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266)
                                                    _stmt_stack[-1].append(value_267)
                                                    local_t2p_l23_70c7383ef8_267 = value_267
                                                    _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_267)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_269 = local_t2p_l23_70c7383ef8_267
                                                    value_270 = _Cell(value_269)
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = "run"
                                                    value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = _Cell(value_272)
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_270, value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    local_t2p_l24_80c640f929_274 = value_274
                                                    _roots.scopes[-1].append(local_t2p_l24_80c640f929_274)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_276 = local_t2p_l23_70c7383ef8_267
                                                    value_277 = _Cell(value_276)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = local_t2p_l24_80c640f929_274
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_277, value_279)
                                                    _stmt_stack[-1].append(value_280)
                                                    local_t2p_l25_e68f9c066f_280 = value_280
                                                    _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_280)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_282 = local_t2p_l25_e68f9c066f_280
                                                value_283 = _Cell(value_282)
                                                _stmt_stack[-1].append(value_283)
                                                value_284 = local_t2p_l23_70c7383ef8_267
                                                value_285 = _Cell(value_284)
                                                _stmt_stack[-1].append(value_285)
                                                value_286 = local_t2p_l24_80c640f929_274
                                                value_287 = _Cell(value_286)
                                                _stmt_stack[-1].append(value_287)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_288 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983.get()
                                                        _stmt_stack[-1].append(value_288)
                                                        value_289 = _Cell(value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = _Cell("desktop")
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_289, value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = _Cell("undefined")
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = _Cell(True)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_293, value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_292, value_296)
                                                        value_298 = value_297
                                                        value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_298,))
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_300)
                                                        if value_301:
                                                            value_303 = _Cell("undefined")
                                                            _stmt_stack[-1].append(value_303)
                                                            value_304 = _Cell(True)
                                                            _stmt_stack[-1].append(value_304)
                                                            value_305 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_303, value_304)
                                                            _stmt_stack[-1].append(value_305)
                                                            value_302 = value_305
                                                        else:
                                                            value_306 = state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f.get()
                                                            _stmt_stack[-1].append(value_306)
                                                            value_307 = _Cell(value_306)
                                                            _stmt_stack[-1].append(value_307)
                                                            value_308 = _Cell("reportFailure")
                                                            _stmt_stack[-1].append(value_308)
                                                            value_309 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_307, value_308)
                                                            _stmt_stack[-1].append(value_309)
                                                            value_302 = value_309
                                                        value_310 = _Cell(value_302)
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = _roots.keep(_Vector([value_310], 1))
                                                        local_t2p_l26_3953cfda15_311 = _roots.bind(_Cell(value_311))
                                                    value_313 = _roots.keep(local_t2p_l26_3953cfda15_311)
                                                    value_314 = value_313
                                                value_315 = _Cell(value_314)
                                                _stmt_stack[-1].append(value_315)
                                                value_316 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_283, value_285, value_287, value_315)
                                                _stmt_stack[-1].append(value_316)
                                                value_317 = value_316
                                            return value_317
                                        value_318 = _roots.keep(value_264())
                                    value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = value_319
                    except _Thrown as value_2:
                        if value_2.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l27_bbe1d21ecf_320 = _roots.bind(_Cell(value_2.value))
                                _stmt_stack.append([])
                                try:
                                    value_322 = state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f.get()
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell("reportFailure")
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_323, value_324)
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell(value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_329 = local_t2p_l27_bbe1d21ecf_320.get()
                                            value_330 = _Cell(value_329)
                                            value_331 = _Vector([value_330], 1)
                                            local_t2p_l28_fa5f01525c_331 = _roots.bind(_Cell(value_331))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_333 = _roots.keep(local_t2p_l28_fa5f01525c_331)
                                        value_334 = value_333
                                    value_335 = _Cell(value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell("reportFailure")
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(True)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_326, value_328, value_335, value_336, value_337)
                                    _stmt_stack[-1].append(value_338)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_2:
                    value_1 = value_2
                if not isinstance(value_1, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_1):
                            pass
                    except BaseException as value_2:
                        value_1 = value_2
                if value_1 is not None:
                    raise value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13 = False
def fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13(state) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13"
    global _linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("globalThis")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("dshDesktopBoot")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("reportFailure")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(1.0)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_18()
                    return _Function(fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_13, value_14, value_15, value_16, value_17, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = fn_apps_web_src_main_ts_t2p_top_646____18efeda683(state)
                local_t2p_l29_4c5d1997b2_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94 = False
def fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94"
    global _linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94, unit_11a5fa985004, unit_6848f9fdaa5d
    if not _linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94:
        from harness._translated.units.packages.client.ui_theme.lib.styles import brand_font_cc0a964bfb as unit_11a5fa985004
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        _linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_t2p_css_0a157d463ab334e01fbae8f4d59c3cad_ac4d111339.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l30_f4b3324412_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l30_f4b3324412_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8 = False
def fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8(state) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8"
    global _linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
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
                value_4 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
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
                value_7 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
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

def fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l31_c45a39a612_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l31_c45a39a612_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7 = False
def fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7"
    global _linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7, unit_5f1acd6a945c
    if not _linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("AppWebEntry")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/dsh-client-web")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f(state)
                    def clone():
                        return value_3()
                    return _Function(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("applyIndexInjections")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/dsh-client-web")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f(state)
                    def clone():
                        return value_10()
                    return _Function(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l32_adacdc6612_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l32_adacdc6612_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f = False
def fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f"
    global _linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f, unit_6848f9fdaa5d
    if not _linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f:
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        _linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc = False
def fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc"
    global _linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("desktop")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("undefined")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_9, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l36_817f2a98e4_3.get()
                        _stmt_stack[-1].append(value_19)
                        raise _Thrown("_exception_e18b50ad06c684", value_19, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_20 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983.get()
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _Cell("desktop")
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_21, value_22)
                                        _stmt_stack[-1].append(value_23)
                                        local_t2p_l37_91a9f6584d_23 = value_23
                                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_23)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_25 = local_t2p_l37_91a9f6584d_23
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = "failed"
                                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                                        _stmt_stack[-1].append(value_30)
                                        local_t2p_l38_1ba6fabe56_30 = value_30
                                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_30)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_32 = local_t2p_l37_91a9f6584d_23
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l38_1ba6fabe56_30
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        local_t2p_l39_f5e4bdac94_36 = value_36
                                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_36)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_38 = local_t2p_l39_f5e4bdac94_36
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l37_91a9f6584d_23
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l38_1ba6fabe56_30
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_44 = local_t2p_l36_817f2a98e4_3.get()
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell("Error")
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(True)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_45, value_49)
                                            value_51 = value_50
                                            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _Cell(value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                                            if value_54:
                                                value_56 = local_t2p_l36_817f2a98e4_3.get()
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = _Cell(value_56)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell("message")
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_55 = value_59
                                            else:
                                                value_60 = _Cell("String")
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(True)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_60, value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                def value_66():
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_67 = local_t2p_l36_817f2a98e4_3.get()
                                                            value_68 = _Cell(value_67)
                                                            value_69 = _Vector([value_68], 1)
                                                            local_t2p_l40_8779ef86a9_69 = _roots.bind(_Cell(value_69))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_71 = _roots.keep(local_t2p_l40_8779ef86a9_69)
                                                        value_72 = value_71
                                                    return value_72
                                                value_73 = _roots.keep(value_66())
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell("String")
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell(True)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_63, value_65, value_74, value_75, value_76)
                                                _stmt_stack[-1].append(value_77)
                                                value_55 = value_77
                                            value_78 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _roots.keep(_Vector([value_78], 1))
                                            local_t2p_l41_2e65edf862_79 = _roots.bind(_Cell(value_79))
                                        value_81 = _roots.keep(local_t2p_l41_2e65edf862_79)
                                        value_82 = value_81
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = value_84
                                local_t2p_l42_cf6373f4d7_85 = value_85
                                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_85)
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l42_cf6373f4d7_85
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = "catch"
                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                                _stmt_stack[-1].append(value_92)
                                local_t2p_l43_afdf41e8b9_92 = value_92
                                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_92)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l42_cf6373f4d7_85
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l43_afdf41e8b9_92
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                                _stmt_stack[-1].append(value_98)
                                local_t2p_l44_98e87f3811_98 = value_98
                                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_98)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_100 = local_t2p_l44_98e87f3811_98
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l42_cf6373f4d7_85
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l43_afdf41e8b9_92
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_106 = _Cell("console")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(True)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_106, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell("error")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _roots.keep(_Vector([value_112], 1))
                                    local_t2p_l45_43479e4ff3_113 = _roots.bind(_Cell(value_113))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_115 = _roots.keep(local_t2p_l45_43479e4ff3_113)
                                value_116 = value_115
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = value_118
                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_120)
                    value_121 = value_120
            _stmt_stack.append([])
            try:
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_122)
                raise _Return(value_122)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c = False
def fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c"
    global _linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c, unit_c5fed1039dd5
    if not _linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l49_dfa465f779_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l47_e24738c294_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l49_dfa465f779_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc(state, value_6, value_8, value_10, value_15)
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600 = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l51_495981ac44_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038 = True
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l52_4223434bf1_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l54_0591951947_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l54_0591951947_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "resolve"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l55_88de113ff7_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l54_0591951947_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l55_88de113ff7_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l56_3eec12e389_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l56_3eec12e389_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l54_0591951947_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l55_88de113ff7_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = _Vector([], 0)
                            local_t2p_l57_b6d032597d_26 = _roots.bind(_Cell(value_26))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = _roots.keep(local_t2p_l57_b6d032597d_26)
                        value_29 = value_28
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600(state, capture0, _Cell(argument1))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        return value_37(value_39)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600), (state, capture0,))
                value_40 = _roots.keep(value_37(value_36))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_41)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3 = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l59_1390630493_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l59_1390630493_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l58_6c79e4146d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655 = False
def fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655"
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655 = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l64_adcd6ff785_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l64_adcd6ff785_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("resolve")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_6, value_8, value_13, value_14, value_15)
                _stmt_stack[-1].append(value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a"
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l65_f9c133897b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69_b7c6e616fa_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l66_5e235f308e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l67_c324e1f797_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa = False
def fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, local_t2p_l74_dfd2936577_4):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa"
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, local_t2p_l74_dfd2936577_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Error")
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(True)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = "desktop web: failed to load "
                                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l70_df915044d4_0.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = ""
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_20, value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_16, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _roots.keep(_Vector([value_27], 1))
                                local_t2p_l75_8904cfc5f1_28 = _roots.bind(_Cell(value_28))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l75_8904cfc5f1_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_13, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _roots.keep(_Vector([value_34], 1))
                        local_t2p_l76_7abea40ec6_35 = _roots.bind(_Cell(value_35))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l76_7abea40ec6_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("reject")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_7, value_9, value_39, value_40, value_41)
                _stmt_stack[-1].append(value_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4"
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l78_74f2c69a00_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l82_620cd159b2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l79_e582939d8a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l80_57d75c6e32_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256 = False
def fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256"
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("script")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l89_8ab40717a2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l89_8ab40717a2_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("document")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l90_7eadb0def4_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l90_7eadb0def4_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "createElement"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l91_73f9084c56_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l91_73f9084c56_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l90_7eadb0def4_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l91_73f9084c56_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l92_887e886a3b_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l92_887e886a3b_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l90_7eadb0def4_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l91_73f9084c56_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = "script"
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_38], 1)
                            local_t2p_l93_bae8f70828_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l93_bae8f70828_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_48 = local_t2p_l89_8ab40717a2_9
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l94_457d2acd90_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_50)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = "src"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        local_t2p_l95_83189293b8_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_53)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_55 = local_t2p_l83_8862fa430a_0.get()
                            local_t2p_l96_15cb31a92e_55 = value_55
                            _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_55)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l94_457d2acd90_50
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l95_83189293b8_53
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l96_15cb31a92e_55
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_58, value_60, value_62, value_63)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = local_t2p_l96_15cb31a92e_55
                        value_66 = value_65
                    value_67 = _roots.keep(value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_68 = local_t2p_l89_8ab40717a2_9
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l97_710aa6b62f_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_70)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = "onload"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        local_t2p_l98_fb80d8a83a_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_73)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_75 = _Cell("")
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(0.0)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l87_b8501ed3b0_4.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            def value_82(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_83 = capture0.get()
                                    value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                                    value_85 = _Cell(value_84)
                                    return value_82(value_85)
                                return _Function(fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a), (state, capture0,))
                            value_86 = _roots.keep(value_82(value_81))
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_75, value_76, value_77, value_78, value_79, value_87)
                            _stmt_stack[-1].append(value_88)
                            local_t2p_l99_92f082e013_88 = value_88
                            _roots.scopes[-1].append(local_t2p_l99_92f082e013_88)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_90 = local_t2p_l97_710aa6b62f_70
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l98_fb80d8a83a_73
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l99_92f082e013_88
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(True)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_91, value_93, value_95, value_96)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_98 = local_t2p_l99_92f082e013_88
                        value_99 = value_98
                    value_100 = _roots.keep(value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_101 = local_t2p_l89_8ab40717a2_9
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l100_b145b592de_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_103)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_105 = "onerror"
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                        local_t2p_l101_11840e347f_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_106)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_108 = _Cell("")
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(0.0)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell("")
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(False)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(True)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l83_8862fa430a_0.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l88_53a4f681e3_5.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            def value_117(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_118 = capture0.get()
                                    value_119 = _storage._copy_e18b50ad06c684(value_118, True)
                                    value_120 = _Cell(value_119)
                                    value_121 = capture1.get()
                                    value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                                    value_123 = _Cell(value_122)
                                    return value_117(value_120, value_123)
                                return _Function(fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4), (state, capture0, capture1,))
                            value_124 = _roots.keep(value_117(value_114, value_116))
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_108, value_109, value_110, value_111, value_112, value_125)
                            _stmt_stack[-1].append(value_126)
                            local_t2p_l102_cfdbf1cea5_126 = value_126
                            _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_126)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_128 = local_t2p_l100_b145b592de_103
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l101_11840e347f_106
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l102_cfdbf1cea5_126
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(True)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_129, value_131, value_133, value_134)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_136 = local_t2p_l102_cfdbf1cea5_126
                        value_137 = value_136
                    value_138 = _roots.keep(value_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_139 = _Cell("document")
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(True)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_139, value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell("head")
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_142, value_143)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l103_c6600a5705_144 = value_144
                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_144)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l103_c6600a5705_144
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = "append"
                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_147, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l104_7e36effbcb_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l103_c6600a5705_144
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l104_7e36effbcb_151
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_154, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l105_94afa48e74_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_157)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_159 = local_t2p_l105_94afa48e74_157
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = local_t2p_l103_c6600a5705_144
                    value_162 = _Cell(value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = local_t2p_l104_7e36effbcb_151
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_165 = local_t2p_l89_8ab40717a2_9
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _roots.keep(_Vector([value_168], 1))
                            local_t2p_l106_ce297db04e_169 = _roots.bind(_Cell(value_169))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_171 = _roots.keep(local_t2p_l106_ce297db04e_169)
                        value_172 = value_171
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_160, value_162, value_164, value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = value_174
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85 = False
def fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85"
    global _linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85, unit_c5fed1039dd5
    if not _linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85 = True
    with state._heap.frame(state, (local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l111_90fcc95819_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l108_d9cd7b3475_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l109_9cb708f1bd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l111_90fcc95819_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l111_90fcc95819_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf = False
def fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf"
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_f3e69b8f1871
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("Promise")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(2.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l115_7d3eede67d_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_16(value_19)
                            return _Function(fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85), (state, capture0,))
                        value_20 = _roots.keep(value_16(value_15))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_9, value_10, value_11, value_12, value_13, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_23], 1))
                        local_t2p_l116_1b5eaeac14_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l116_1b5eaeac14_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_8, value_28)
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

_linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826 = False
def fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826"
    global _linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826, unit_c5fed1039dd5
    if not _linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l120_83e9545801_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l118_0f6ac37989_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l120_83e9545801_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf(state, value_6, value_8, value_10, value_15)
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6848f9fdaa5d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874 = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("applyIndexInjections")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("applyIndexInjections")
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
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l122_6062ad4e09_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("injections_1054")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(1.0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        def value_23():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_23()
                            return _Function(fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826), (state, ))
                        value_24 = _roots.keep(value_23())
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_18, value_19, value_20, value_21, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _roots.keep(_Vector([value_17, value_27], 2))
                        local_t2p_l123_b768544202_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l123_b768544202_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("applyIndexInjections")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3(state, capture0, _Cell(argument1))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _Cell(value_43)
                        return value_42(value_44)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3), (state, capture0,))
                value_45 = _roots.keep(value_42(value_41))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4 = True
    with state._heap.frame(state, (local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l125_dfc203f750_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("transport_1100")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l126_a538c967b7_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = "__DSH_TRANSPORT__"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l127_ca7e0756c7_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_9)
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
                                    value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_11)
                                    local_t2p_l128_3a025aedb1_11 = value_11
                                    _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_11)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l128_3a025aedb1_11
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell("ownsHost")
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = True
                                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_14, value_15, value_18)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_20 = local_t2p_l128_3a025aedb1_11
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell("streamBaseUrl")
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = local_t2p_l125_dfc203f750_1.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell("streamBaseUrl_1066")
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_21, value_22, value_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = local_t2p_l128_3a025aedb1_11
                                value_30 = value_29
                            local_t2p_l129_56603719a4_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l129_56603719a4_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l126_a538c967b7_6
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l127_ca7e0756c7_9
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l129_56603719a4_30
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_33, value_35, value_37, value_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = local_t2p_l129_56603719a4_30
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l125_dfc203f750_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l124_90f030d837_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874(state, capture0, _Cell(argument1))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        return value_47(value_49)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874), (state, capture0,))
                value_50 = _roots.keep(value_47(value_46))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_51)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10 = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("transport_1100")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l131_8161343142_1.get()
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
                value_11 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l130_57da4bd172_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4), (state, capture0,))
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333, unit_9cf40e83cb9a, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333 = True
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l133_93c8fd8dd5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("globalThis")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l133_93c8fd8dd5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10(state, capture0, _Cell(argument1))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d = False
def fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d = True
    with state._heap.frame(state, (local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l135_096085a258_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("transport_1100")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("transport")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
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
                value_9 = local_t2p_l135_096085a258_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l134_a802cd0be7_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333), (state, capture0,))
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50 = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l137_81d478ef98_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("streamBaseUrl_1066")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l137_81d478ef98_1.get()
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
                value_11 = local_t2p_l137_81d478ef98_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l136_ae846fa7aa_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d), (state, capture0,))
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73, unit_232313f05355, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73 = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l139_5521bc3a57_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l140_e536a2cffc_7 = value_7
                _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l139_5521bc3a57_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("@t2:async:1052:1081:excludedKeys")
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l140_e536a2cffc_7
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l139_5521bc3a57_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l139_5521bc3a57_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("@t2:async:1052:1081:objectPattern")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l140_e536a2cffc_7
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_16, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l139_5521bc3a57_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_35)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e = False
def fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e = True
    with state._heap.frame(state, (local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l142_7614050236_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = "streamBaseUrl"
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l142_7614050236_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l141_870182163f_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73), (state, capture0,))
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f = False
def fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l144_afba9a0f90_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("injections_1054")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l144_afba9a0f90_1.get()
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
                value_11 = local_t2p_l144_afba9a0f90_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l143_6d81c35155_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e), (state, capture0,))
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12, unit_232313f05355, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12 = True
    with state._heap.frame(state, (local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l146_e0c98ecf34_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l147_f90dc91665_7 = value_7
                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l146_e0c98ecf34_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("@t2:async:1052:1081:excludedKeys")
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l147_f90dc91665_7
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l146_e0c98ecf34_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l146_e0c98ecf34_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("@t2:async:1052:1081:objectPattern")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l147_f90dc91665_7
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_16, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l146_e0c98ecf34_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_35)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625 = True
    with state._heap.frame(state, (local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l149_a3697c3e83_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = "injections"
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l149_a3697c3e83_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l148_6d4368a803_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12), (state, capture0,))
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e = False
def fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e = True
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("@t2:async:1052:1081:objectPattern")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_4, value_5, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("@t2:async:1052:1081:excludedKeys")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l150_e87f8ce08f_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625(state, capture0, _Cell(argument1))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        return value_21(value_23)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625), (state, capture0,))
                value_24 = _roots.keep(value_21(value_20))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f = False
def fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f"
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f = True
    with state._heap.frame(state, (local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l153_32630c5be0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l153_32630c5be0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:1052:1081:parameterInput")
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
                value_11 = local_t2p_l153_32630c5be0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l152_3241db987f_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e), (state, capture0,))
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

_linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c = False
def fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2):
    "Generated function: fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c"
    global _linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c = True
    with state._heap.frame(state, (local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l155_a896252f35_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l156_cfe87aebb9_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l157_50fb04dc1b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_12 = local_t2p_l157_50fb04dc1b_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("@t2:async:1052:1081:parameterInput")
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l156_cfe87aebb9_2.get()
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
                            value_21 = local_t2p_l157_50fb04dc1b_8
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("injections_1054")
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("injections")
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
                            value_27 = local_t2p_l157_50fb04dc1b_8
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("streamBaseUrl_1066")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("streamBaseUrl")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(True)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_28, value_29, value_30, value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l157_50fb04dc1b_8
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l154_d6377fcd0c_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0):
                                def invoke(argument1):
                                    return fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f(state, capture0, _Cell(argument1))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _Cell(value_38)
                                    return value_37(value_39)
                                return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f), (state, capture0,))
                            value_40 = _roots.keep(value_37(value_36))
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_34, value_41)
                            _stmt_stack[-1].append(value_42)
                            raise _Return(value_42)
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l158_d72a5b5a82_42 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l157_50fb04dc1b_8
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l158_d72a5b5a82_42.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_45, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l157_50fb04dc1b_8
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    raise _Return(value_51)
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d = False
def fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, local_t2p_l163_2b47db7f96_4):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d"
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d = True
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, local_t2p_l163_2b47db7f96_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l159_6525af1b89_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l164_eedf7b2887_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l164_eedf7b2887_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "reject"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l165_e9f40e69ab_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l164_eedf7b2887_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l165_e9f40e69ab_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l166_17780fbaaa_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l166_17780fbaaa_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l164_eedf7b2887_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l165_e9f40e69ab_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l163_2b47db7f96_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l167_539316a31d_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l167_539316a31d_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb = False
def fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb(state, local_t2p_l168_b0cb593167_0, local_t2p_l169_cfb1510321_1, local_t2p_l170_ee05324780_2, local_t2p_l171_a234491217_3, local_t2p_l172_329f1406cf_4):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb"
    global _linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb, unit_c5fed1039dd5
    if not _linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb = True
    with state._heap.frame(state, (local_t2p_l168_b0cb593167_0, local_t2p_l169_cfb1510321_1, local_t2p_l170_ee05324780_2, local_t2p_l171_a234491217_3, local_t2p_l172_329f1406cf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l168_b0cb593167_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l172_329f1406cf_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l169_cfb1510321_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l170_ee05324780_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l172_329f1406cf_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d(state, value_7, value_9, value_11, value_13, value_18)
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

def fn_apps_web_src_main_ts_t2p_module_referenc_e08ab2a848(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_referenc_e08ab2a848"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5 = False
def fn_apps_web_src_main_ts__initialization_____1a51b694f5(state) -> None:
    "Generated function: fn_apps_web_src_main_ts__initialization_____1a51b694f5"
    global _linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5, unit_0657afd1c2b2, unit_2224c8218ad9, unit_5874ec16c5f1, unit_5f1acd6a945c, unit_7632f6a8b5c5, unit_8dcae54a4582, unit_91049fe1db08, unit_93f291315193, unit_9d44f8c88401, unit_a129759e5133, unit_a3318a38934e, unit_a33bea6812e1, unit_a5a199899fda, unit_b534c5afe96c, unit_d8d0bbb06088, unit_fa6768f26563, unit_fb9171952b47, unit_ff6c52e2c129
    if not _linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5:
        from harness._translated.units.apps.web.bootstrap import boot_3_theme_6afbff5f4e as unit_0657afd1c2b2
        from harness._translated.units.apps.web.bootstrap import chunk_react_54f301d2cb as unit_2224c8218ad9
        from harness._translated.units.apps.web.assets import author_sheet as unit_5874ec16c5f1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap import boot_1_script_src_3ee88ba89b as unit_7632f6a8b5c5
        from harness._translated.units.apps.web.bootstrap import chunk_rolldown_runtime_0d2841b8bd as unit_8dcae54a4582
        from harness._translated.units.apps.web.bootstrap import boot_0_script_4a730e9bb1 as unit_91049fe1db08
        from harness._translated.units.apps.web.bootstrap import chunk_react_dom_client_9b75e67564 as unit_93f291315193
        from harness._translated.units.apps.web.bootstrap import chunk_react_jsx_runtime_7b4a276978 as unit_9d44f8c88401
        from harness._translated.units.apps.web.bootstrap import resource_0_db51a99638 as unit_a129759e5133
        from harness._translated.units.apps.web.bootstrap import chunk_react_dom_dc2549af8c as unit_a3318a38934e
        from harness._translated.units.apps.web.bootstrap import boot_4_ready_94dfbc5bf6 as unit_a33bea6812e1
        from harness._translated.units.apps.web.assets import index_theme as unit_a5a199899fda
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap import boot_2_global_5cd367c43e as unit_fb9171952b47
        from harness._translated.units.apps.web.bootstrap import chunk_react_virtual_5c519111aa as unit_ff6c52e2c129
        _linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94(state)
                    def clone():
                        return value_3()
                    return _Function(fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13(state)
                    def clone():
                        return value_6()
                    return _Function(fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13), (state, ))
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
                value_10 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0(state)
                    def clone():
                        return value_12()
                    return _Function(fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7(state)
                    def clone():
                        return value_15()
                    return _Function(fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7), (state, ))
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
                value_19 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("apps/web/src/main.ts")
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
            _stmt_stack.append([])
            try:
                value_23 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_4bd7316af2(state, value_24, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = state.global_boot_1_script_src_mjs_t2p_module_record__9ead9488b2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_4bd7316af2(state, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_4bd7316af2(state, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_4bd7316af2(state, value_39, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_4bd7316af2(state, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("plugins/??@deepseek-ai/dsh-typert-registry/client.js,@deepseek-ai/dsh-api-gateway/client.js,@deepseek-ai/dsh-api-remote-access/client.js,@deepseek-ai/dsh-client-ui-context-menu/client.js,@deepseek-ai/dsh-api-session-controller/client.js,@deepseek-ai/dsh-api-workspace-controller/client.js,@deepseek-ai/dsh-client-script-realm/client.js,@deepseek-ai/dsh-client-script-realm-iframe/client.js,@deepseek-ai/dsh-client-connection/client.js,@deepseek-ai/dsh-client-file-upload/client.js,@deepseek-ai/dsh-api-remotes/client.js,@deepseek-ai/dsh-client-ui-theme/client.js,@deepseek-ai/dsh-client-locale/client.js,@deepseek-ai/dsh-client-shortcuts/client.js,@deepseek-ai/dsh-client-ui-layout/client.js,@deepseek-ai/dsh-client-ui-responsive/client.js,@deepseek-ai/dsh-client-ui-react/client.js,@deepseek-ai/dsh-client-ui-slots/client.js,@deepseek-ai/dsh-client-ui-primitives/client.js,@deepseek-ai/dsh-client-ui-dockkit/client.js,@deepseek-ai/dsh-client-ui-renderer/client.js,@deepseek-ai/dsh-client-ui-session/client.js,@deepseek-ai/dsh-client-ui-session-status/client.js,@deepseek-ai/dsh-client-resources/client.js,@deepseek-ai/dsh-client-ui-sidebar-right/client.js,@deepseek-ai/dsh-client-ui-settings/client.js,@deepseek-ai/dsh-client-ui-settings-models/client.js,@deepseek-ai/dsh-client-ui-conversation/client.js,@deepseek-ai/dsh-client-ui-chat/client.js,@deepseek-ai/dsh-client-ui-file-drag/client.js,@deepseek-ai/dsh-client-ui-workspace/client.js&rev=b6dc63052689")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, value_49, value_51, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = state.global_chunk_react_dom_client_mjs_t2p_module_re_9500d5cf32.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("plugins/@deepseek-ai/dsh-client-ui-react/client.react-dom-client.js?rev=0e8660aa553f")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, value_55, value_57, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = state.global_chunk_react_dom_mjs_t2p_module_record____3258dc0eec.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("plugins/@deepseek-ai/dsh-client-ui-react/client.react-dom.js?rev=0e8660aa553f")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, value_61, value_63, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = state.global_chunk_react_jsx_runtime_mjs_t2p_module_r_fc30033395.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("plugins/@deepseek-ai/dsh-client-ui-react/client.react-jsx-runtime.js?rev=0e8660aa553f")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, value_67, value_69, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("plugins/@deepseek-ai/dsh-client-ui-react/client.react-virtual.js?rev=0e8660aa553f")
                _stmt_stack[-1].append(value_76)
                value_77 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, value_73, value_75, value_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("plugins/@deepseek-ai/dsh-client-ui-react/client.react.js?rev=0e8660aa553f")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, value_79, value_81, value_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("plugins/@deepseek-ai/dsh-client-ui-react/client.rolldown-runtime.js?rev=0e8660aa553f")
                _stmt_stack[-1].append(value_88)
                value_89 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, value_85, value_87, value_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a5a199899fda.fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9(state)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddAu_49cb7f0ab9(state, value_91, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_5874ec16c5f1.fn_t2p_css_data_3f79458da7c85d8b80517db247f_60d8f44222(state)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddAu_49cb7f0ab9(state, value_96, value_98)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be = False
def fn_apps_web_src_main_ts_desktop_389___initi_045c2640be(state):
    "Generated function: fn_apps_web_src_main_ts_desktop_389___initi_045c2640be"
    global _linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("desktop")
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

_linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b = False
def fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b(state):
    "Generated function: fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b"
    global _linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("reportFailure")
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

_linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a = False
def fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a"
    global _linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a = True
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

def fn_apps_web_src_main_ts__initialization_cel_8f56683f8b(state) -> None:
    "Generated function: fn_apps_web_src_main_ts__initialization_cel_8f56683f8b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_apps_web_src_main_ts__initialization_____1a51b694f5(state)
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
