# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de = False
def fn_packages_client_web_src_seed_ts_compiled_d067baf6de(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn_packages_client_web_src_seed_ts_compiled_d067baf6de"
    global _linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f0d83459cae0, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("manifest")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l6_67104717c4_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l6_67104717c4_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l7_cf2c831fd4_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l7_cf2c831fd4_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "get"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l8_73d7c64049_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l8_73d7c64049_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l7_cf2c831fd4_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l8_73d7c64049_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l9_48b1474cb7_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l9_48b1474cb7_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l7_cf2c831fd4_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l8_73d7c64049_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l5_b0cb50bf84_4.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("STATIC_MODULE_MANIFEST_EXPORT")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("STATIC_MODULE_MANIFEST_EXPORT")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_36, value_42], 2))
                            local_t2p_l10_bfb1783f2d_43 = _roots.bind(_Cell(value_43))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l10_bfb1783f2d_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = local_t2p_l6_67104717c4_8.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_55)
                        value_57 = value_56
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = "object"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_59, value_62)
                        value_64 = not (value_63)
                        value_65 = value_64
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l11_3de17e38ad_66 = _roots.bind(_Cell(value_66))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_68 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_68:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l11_3de17e38ad_66.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                                    value_72 = not (value_71)
                                    if value_72:
                                        def value_73():
                                            _stmt_stack.append([])
                                            try:
                                                value_74 = local_t2p_l6_67104717c4_8.get()
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _Cell(value_76)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_77, value_79)
                                                value_81 = value_80
                                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                                                _stmt_stack[-1].append(value_82)
                                                local_t2p_l11_3de17e38ad_66.value = value_82
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_73()
                                    else:
                                        def value_83():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_83()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l11_3de17e38ad_66.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                                    value_87 = not (value_86)
                                    if value_87:
                                        def value_88():
                                            _stmt_stack.append([])
                                            try:
                                                value_89 = local_t2p_l6_67104717c4_8.get()
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = "id"
                                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = _Cell(value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_92, value_95)
                                                value_97 = value_96
                                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell(value_98)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_99)
                                                value_101 = not (value_100)
                                                value_102 = value_101
                                                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                                                _stmt_stack[-1].append(value_103)
                                                local_t2p_l11_3de17e38ad_66.value = value_103
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_88()
                                    else:
                                        def value_104():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_104()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l11_3de17e38ad_66.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                                    value_108 = not (value_107)
                                    if value_108:
                                        def value_109():
                                            _stmt_stack.append([])
                                            try:
                                                value_110 = local_t2p_l6_67104717c4_8.get()
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = _Cell(value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell("id")
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_113, value_114)
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _Cell(value_115)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = _Cell(value_117)
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_116, value_118)
                                                value_120 = not (value_119)
                                                value_121 = value_120
                                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                                                _stmt_stack[-1].append(value_122)
                                                local_t2p_l11_3de17e38ad_66.value = value_122
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_109()
                                    else:
                                        def value_123():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_123()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l11_3de17e38ad_66.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_125)
                                    value_127 = not (value_126)
                                    if value_127:
                                        def value_128():
                                            _stmt_stack.append([])
                                            try:
                                                value_129 = local_t2p_l6_67104717c4_8.get()
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = "factory"
                                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = _Cell(value_134)
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_132, value_135)
                                                value_137 = value_136
                                                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_137,))
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = _Cell(value_138)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_139)
                                                value_141 = not (value_140)
                                                value_142 = value_141
                                                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                                                _stmt_stack[-1].append(value_143)
                                                local_t2p_l11_3de17e38ad_66.value = value_143
                                            except (_Return, _Thrown) as _stmt_error:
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
                                    else:
                                        def value_144():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_144()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l11_3de17e38ad_66.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                    value_148 = not (value_147)
                                    if value_148:
                                        def value_149():
                                            _stmt_stack.append([])
                                            try:
                                                value_150 = local_t2p_l6_67104717c4_8.get()
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = _Cell(value_152)
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = _Cell("factory")
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_153, value_154)
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_156)
                                                value_158 = value_157
                                                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = "function"
                                                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = _Cell(value_162)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_160, value_163)
                                                value_165 = not (value_164)
                                                value_166 = value_165
                                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_166,))
                                                _stmt_stack[-1].append(value_167)
                                                local_t2p_l11_3de17e38ad_66.value = value_167
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_149()
                                    else:
                                        def value_168():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_168()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_169 = local_t2p_l11_3de17e38ad_66.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_170)
                                    value_172 = not (value_171)
                                    if value_172:
                                        def value_173():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_174 = local_t2p_l6_67104717c4_8.get()
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = "meta"
                                                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_177, value_180)
                                                        value_182 = value_181
                                                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                                                        _stmt_stack[-1].append(value_183)
                                                        local_t2p_l12_ce5cecb714_183 = _roots.bind(_Cell(value_183))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_185 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_185:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_186 = local_t2p_l12_ce5cecb714_183.get()
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_187)
                                                                    if value_188:
                                                                        with _roots.heap.statement_context:
                                                                            value_189 = local_t2p_l6_67104717c4_8.get()
                                                                            _stmt_stack[-1].append(value_189)
                                                                            value_190 = _Cell(value_189)
                                                                            _stmt_stack[-1].append(value_190)
                                                                            value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                                                                            _stmt_stack[-1].append(value_191)
                                                                            value_192 = _Cell(value_191)
                                                                            _stmt_stack[-1].append(value_192)
                                                                            value_193 = _Cell("meta")
                                                                            _stmt_stack[-1].append(value_193)
                                                                            value_194 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_192, value_193)
                                                                            _stmt_stack[-1].append(value_194)
                                                                            value_195 = _Cell(value_194)
                                                                            _stmt_stack[-1].append(value_195)
                                                                            value_196 = _Cell("undefined")
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_197 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_197)
                                                                            value_198 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_196, value_197)
                                                                            _stmt_stack[-1].append(value_198)
                                                                            value_199 = _Cell(value_198)
                                                                            _stmt_stack[-1].append(value_199)
                                                                            value_200 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_195, value_199)
                                                                            value_201 = not (value_200)
                                                                            value_202 = value_201
                                                                            value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_202,))
                                                                            _stmt_stack[-1].append(value_203)
                                                                            local_t2p_l12_ce5cecb714_183.value = value_203
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_204 = local_t2p_l12_ce5cecb714_183.get()
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = _Cell(value_204)
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                                                                    if value_206:
                                                                        with _roots.heap.statement_context:
                                                                            value_207 = local_t2p_l6_67104717c4_8.get()
                                                                            _stmt_stack[-1].append(value_207)
                                                                            value_208 = _Cell(value_207)
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = _Cell(value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell("meta")
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_210, value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = _Cell(value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_213)
                                                                            value_215 = value_214
                                                                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                                                            _stmt_stack[-1].append(value_216)
                                                                            value_217 = _Cell(value_216)
                                                                            _stmt_stack[-1].append(value_217)
                                                                            value_218 = "function"
                                                                            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                                                            _stmt_stack[-1].append(value_219)
                                                                            value_220 = _Cell(value_219)
                                                                            _stmt_stack[-1].append(value_220)
                                                                            value_221 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_217, value_220)
                                                                            value_222 = not (value_221)
                                                                            value_223 = value_222
                                                                            value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_223,))
                                                                            _stmt_stack[-1].append(value_224)
                                                                            local_t2p_l12_ce5cecb714_183.value = value_224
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
                                                    value_225 = local_t2p_l12_ce5cecb714_183.get()
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = value_225
                                                local_t2p_l11_3de17e38ad_66.value = value_226
                                        value_173()
                                    else:
                                        def value_227():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_227()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_228 = local_t2p_l11_3de17e38ad_66.get()
                    _stmt_stack[-1].append(value_228)
                    value_229 = value_228
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_230)
                if value_231:
                    _stmt_stack.append([])
                    try:
                        value_232 = _Cell("Error")
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(True)
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_232, value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_236 = "web boot: "
                                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                value_239 = local_t2p_l4_683efe3e44_3.get()
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                value_243 = " must be built with staticLinked before shell assembly"
                                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_242, value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_238, value_247)
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = _roots.keep(_Vector([value_249], 1))
                                local_t2p_l13_7c5e0b83ce_250 = _roots.bind(_Cell(value_250))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_252 = _roots.keep(local_t2p_l13_7c5e0b83ce_250)
                            value_253 = value_252
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_235, value_254)
                        _stmt_stack[-1].append(value_255)
                        raise _Thrown("_exception_e18b50ad06c684", value_255, True)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_256 = local_t2p_l6_67104717c4_8.get()
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                _stmt_stack[-1].append(value_258)
                raise _Return(value_258)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_259)
                raise _Return(value_259)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55 = False
def fn_packages_client_web_src_seed_ts_platform_5339db6f55(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4):
    "Generated function: fn_packages_client_web_src_seed_ts_platform_5339db6f55"
    global _linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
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
                        value_10 = _Cell("id")
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l17_abcbcd630c_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_9, value_10, value_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l19_4c1a73dcb3_6
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("factory")
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("factory")
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(0.0)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(True)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l18_8601e4b9fd_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        def value_24(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_25 = capture0.get()
                                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                                value_27 = _Cell(value_26)
                                return value_24(value_27)
                            return _Function(fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c), (state, capture0,))
                        value_28 = _roots.keep(value_24(value_23))
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_17, value_18, value_19, value_20, value_21, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_15, value_16, value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l19_4c1a73dcb3_6
                    value_34 = value_33
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23 = False
def fn_packages_client_web_src_seed_ts_getStati_c45166fe23(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2):
    "Generated function: fn_packages_client_web_src_seed_ts_getStati_c45166fe23"
    global _linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23, unit_150b0a3505e0, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8897c54e0b55, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_npm_zod.units import index_a07515f547 as unit_8897c54e0b55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23 = True
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("Object")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(True)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l23_70c7383ef8_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l23_70c7383ef8_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "values"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l24_80c640f929_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l24_80c640f929_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l23_70c7383ef8_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l24_80c640f929_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l25_e68f9c066f_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l25_e68f9c066f_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l23_70c7383ef8_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l24_80c640f929_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l26_3953cfda15_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l26_3953cfda15_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l26_3953cfda15_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("@deepseek-ai/cordis")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("packages_client_web_src_seed_ts:1076")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("platform")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(True)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    def value_38():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_38()
                                        return _Function(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13), (state, ))
                                    value_39 = _roots.keep(value_38())
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_32, value_33, value_34, value_35, value_36, value_37, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_45 = "@deepseek-ai/cordis"
                                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = _roots.keep(_Vector([value_47, value_51], 2))
                                            local_t2p_l27_bbe1d21ecf_52 = _roots.bind(_Cell(value_52))
                                        value_54 = _roots.keep(local_t2p_l27_bbe1d21ecf_52)
                                        value_55 = value_54
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("platform")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(True)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_42, value_44, value_56, value_57, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_30, value_31, value_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l26_3953cfda15_27
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("cordis")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("packages_client_web_src_seed_ts:1076")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("platform")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(True)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_71()
                                        return _Function(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_65, value_66, value_67, value_68, value_69, value_70, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_78 = "cordis"
                                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _roots.keep(_Vector([value_80, value_84], 2))
                                            local_t2p_l28_fa5f01525c_85 = _roots.bind(_Cell(value_85))
                                        value_87 = _roots.keep(local_t2p_l28_fa5f01525c_85)
                                        value_88 = value_87
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell("platform")
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(True)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_75, value_77, value_89, value_90, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l26_3953cfda15_27
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("zod")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("packages_client_web_src_seed_ts:1076")
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell("platform")
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(True)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(True)
                                    _stmt_stack[-1].append(value_103)
                                    def value_104():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_104()
                                        return _Function(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13), (state, ))
                                    value_105 = _roots.keep(value_104())
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_98, value_99, value_100, value_101, value_102, value_103, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_111 = "zod"
                                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4.get()
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_115)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _roots.keep(_Vector([value_113, value_117], 2))
                                            local_t2p_l29_4c5d1997b2_118 = _roots.bind(_Cell(value_118))
                                        value_120 = _roots.keep(local_t2p_l29_4c5d1997b2_118)
                                        value_121 = value_120
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("platform")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(True)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_108, value_110, value_122, value_123, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l26_3953cfda15_27
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell("@deepseek-ai/dsh-client-store")
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell("packages_client_web_src_seed_ts:487")
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("compiledModule")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(True)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(True)
                                    _stmt_stack[-1].append(value_136)
                                    def value_137():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_137()
                                        return _Function(fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d), (state, ))
                                    value_138 = _roots.keep(value_137())
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_131, value_132, value_133, value_134, value_135, value_136, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_144 = "@deepseek-ai/dsh-client-store"
                                            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab.get()
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = _Cell(value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = _roots.keep(_Vector([value_146, value_150], 2))
                                            local_t2p_l30_f4b3324412_151 = _roots.bind(_Cell(value_151))
                                        value_153 = _roots.keep(local_t2p_l30_f4b3324412_151)
                                        value_154 = value_153
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell("compiledModule")
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(True)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_141, value_143, value_155, value_156, value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_129, value_130, value_159)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_161 = local_t2p_l26_3953cfda15_27
                                value_162 = value_161
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _roots.keep(_Vector([value_163], 1))
                            local_t2p_l31_c45a39a612_164 = _roots.bind(_Cell(value_164))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_166 = _roots.keep(local_t2p_l31_c45a39a612_164)
                        value_167 = value_166
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = value_169
                _roots.operands[0].append(value_170)
                return value_170
            except (_Return, _Thrown) as _stmt_error:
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
                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_171)
                return value_171
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba = False
def fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba, unit_150b0a3505e0, unit_8708833b1cd3, unit_8897c54e0b55, unit_f0d83459cae0
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_npm_zod.units import index_a07515f547 as unit_8897c54e0b55
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                value_8 = _Cell(value_7)
                value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
                local_t2p_l32_adacdc6612_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l32_adacdc6612_9
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b = False
def fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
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
                value_4 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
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
                value_7 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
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

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_047a527543(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_047a527543"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("getStaticModules")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("getStaticModules_1741")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l33_2273933e52_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l33_2273933e52_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_7998706260(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_7998706260"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("STATIC_MODULE_MANIFEST_EXPORT")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./platform.ts")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l34_ff37ecc8ca_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l34_ff37ecc8ca_8
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c = False
def fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c, unit_8708833b1cd3
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_3935366076(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_3935366076"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076, unit_8897c54e0b55
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076:
        from pcc_npm_zod.units import index_a07515f547 as unit_8897c54e0b55
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09, unit_150b0a3505e0
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d = False
def fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d, unit_f0d83459cae0
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d:
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_seed_ts_t2p_fn_1_a149f28955(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_fn_1_a149f28955"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l35_b2aa569bbd_0.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _leaf_result))

def fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c"
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l43_afdf41e8b9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l41_2e65edf862_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_packages_client_web_src_seed_ts_t2p_fn_1_a149f28955(state, value_7, value_9, value_11, value_13)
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

_linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13 = False
def fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, unit_c5fed1039dd5
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13 = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l45_43479e4ff3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l47_e24738c294_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l47_e24738c294_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l47_e24738c294_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_packages_client_web_src_seed_ts_platform_5339db6f55(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d = False
def fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d, unit_c5fed1039dd5
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d = True
    with state._heap.frame(state, (local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l49_dfa465f779_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l51_495981ac44_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l51_495981ac44_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l51_495981ac44_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_packages_client_web_src_seed_ts_compiled_d067baf6de(state, value_6, value_8, value_10, value_15, value_20)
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

def fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e"
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l55_88de113ff7_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_packages_client_web_src_seed_ts_getStati_c45166fe23(state, value_6, value_8, value_10)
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

def fn_packages_client_web_src_seed_ts_t2p_modu_7b9b31eefa(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_7b9b31eefa"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a = False
def fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_web_src_seed_ts:1741")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("getStaticModules")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e), (state, ))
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

_linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77 = False
def fn_packages_client_web_src_seed_ts__initial_e176bfee77(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts__initial_e176bfee77"
    global _linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97), (state, ))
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
                value_10 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_web_src_seed_ts_t2p_modu_047a527543(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_047a527543, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_047a527543), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_web_src_seed_ts_t2p_modu_7998706260(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_7998706260, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_7998706260), (state, ))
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
                value_19 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/web/src/seed.ts")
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

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6 = True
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

def fn_packages_client_web_src_seed_ts__initial_0990e5225c(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts__initial_0990e5225c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_web_src_seed_ts__initial_e176bfee77(state)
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
